#!/usr/bin/env python3
"""Checks for the marketing pipeline. Python 3 standard library only; `video` also needs ffmpeg.

  pipeline.py outliers posts.csv [--min 2]   posts that beat their own account's median views
  pipeline.py check POSTS_DIR                 length and leftovers, one <platform>.md per platform
  pipeline.py video final.mp4 [--len 30] [--at 1,4.5,9] [--sheet sheet.jpg]
                                             length, sound, black and still parts, plus one sheet of frames
  pipeline.py selftest
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from collections import defaultdict
from collections.abc import Iterable
from pathlib import Path
from statistics import median

# Bare domains: anything followed by "/", or one of these common endings without it.
URL = re.compile(r"https?://[!-~]+|(?<![A-Za-z0-9@.-])(?:[A-Za-z0-9-]+\.)+"
                 r"(?:[A-Za-z]{2,}/[!-~]*|(?:com|org|net|io|ai|app|dev|co|me|tv|hk|tw|cn|jp|uk|us)(?![A-Za-z0-9-]))")
LEFTOVER = re.compile(r"\bTODO\b|\bTBC\b|\{\{.*?\}\}|\[(?:insert|your|link|name)\b[^\]]*\]|lorem ipsum", re.IGNORECASE)
HASHTAG = re.compile(r"(?<!\w)#\w+")


def x_len(text: str) -> int:
    """X weighted length: links 23, Latin 1, everything else (CJK, emoji) 2."""
    # ponytail: joined emoji (families, flags, skin tones) are over-counted, so this errs strict;
    # use the twitter-text library if exact counts matter.
    text = unicodedata.normalize("NFC", text)
    links = len(URL.findall(text))
    light = ((0, 0x10FF), (0x2000, 0x200D), (0x2010, 0x201F), (0x2032, 0x2037))
    return links * 23 + sum(
        1 if any(a <= ord(c) <= b for a, b in light) else 2 for c in URL.sub("", text))


def threads_len(text: str) -> int:
    """Threads counts characters, but emoji by their UTF-8 bytes."""
    def emoji(c: str) -> bool:
        n = ord(c)
        return n >= 0x1F000 and n < 0x20000 or 0x2600 <= n <= 0x27BF or n in (0x200D, 0xFE0F)
    return sum(len(c.encode()) if emoji(c) else 1 for c in text)


LIMITS = {"threads": (500, threads_len), "x": (280, x_len), "instagram": (2200, len),
          "tiktok": (2200, len), "linkedin": (3000, len), "facebook": (63206, len)}


def check_text(platform: str, text: str) -> tuple[list[str], list[str], list[int]]:
    """Return (errors, warnings, lengths) for one platform file."""
    errors, warnings = [], []
    text = text.replace("\r\n", "\n").strip()
    if not text:
        return ["empty"], [], []
    if platform == "youtube":
        title, _, body = text.partition("\n")
        body = body.strip()
        parts = [title]
        sizes = [len(title), len(body.encode())]
        if sizes[0] > 100:
            errors.append(f"title is {sizes[0]} of 100 characters")
        if sizes[1] > 5000:
            errors.append(f"description is {sizes[1]} of 5000 bytes")
        if re.search("[<>]", text):
            errors.append("YouTube rejects < and >")
    else:
        limit, count = LIMITS[platform]
        parts = [p.strip() for p in re.split(r"(?m)^---[ \t]*$", text)]
        sizes = [count(p) for p in parts]
        for i, (part, size) in enumerate(zip(parts, sizes), 1):
            if not part:
                errors.append(f"post {i} is empty")
            if size > limit:
                errors.append(f"post {i} is {size} of {limit}")
        if len(parts) > 1 and platform not in ("threads", "x"):
            errors.append("only threads.md and x.md can hold several posts")
    for hit in LEFTOVER.findall(text):
        errors.append(f"leftover text: {hit}")
    if platform == "instagram" and len(HASHTAG.findall(text)) > 30:
        errors.append("more than 30 hashtags")
    if platform == "threads":
        for i, part in enumerate(parts, 1):
            if len(set(URL.findall(part))) > 5:
                errors.append(f"post {i} has more than 5 links")
            if len(HASHTAG.findall(part)) > 1:
                warnings.append(f"post {i}: Threads uses only the first topic tag")
    if platform in ("threads", "x") and len(parts) > 1 and URL.search(parts[0]):
        warnings.append("link in the first post; consider moving it to a reply")
    return errors, warnings, sizes


def cmd_check(folder: str) -> int:
    files = [f for f in sorted(Path(folder).glob("*.md")) if f.stem != "notes"]
    if not files:
        print(f"No post files in {folder}")
        return 1
    failed = False
    for f in files:
        if f.stem not in LIMITS and f.stem != "youtube":
            print(f"FAIL {f.name}: unknown platform (use {', '.join([*LIMITS, 'youtube'])})")
            failed = True
            continue
        errors, warnings, sizes = check_text(f.stem, f.read_text(encoding="utf-8"))
        failed |= bool(errors)
        print(f"{'FAIL' if errors else 'ok  '} {f.name} {sizes}")
        for e in errors:
            print(f"     error: {e}")
        for w in warnings:
            print(f"     note: {w}")
    return int(failed)


def find_outliers(rows: Iterable[dict], minimum: float) -> tuple[list[dict], int]:
    """Compare each post with the median of its account (and format, when given)."""
    groups, skipped = defaultdict(list), 0
    for r in rows:
        raw = re.sub(r"[,\s]", "", r.get("views") or "")
        if not raw.isdigit() or not (r.get("account") or "").strip():
            skipped += 1  # never guess "1.2K" or a blank
            continue
        key = (r["account"].strip(), (r.get("format") or "").strip())
        groups[key].append((int(raw), r))
    found = []
    for (account, fmt), posts in groups.items():
        usual = median(v for v, _ in posts)
        for views, r in posts:
            if usual and views / usual >= minimum:
                found.append({"x": views / usual, "views": views, "usual": usual, "n": len(posts),
                              "account": account, "format": fmt, "url": r.get("url") or ""})
    return sorted(found, key=lambda p: -p["x"]), skipped


def cmd_outliers(path: str, minimum: float) -> int:
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = {"account", "views"} - set(reader.fieldnames or [])
        if missing:
            print(f"Missing column: {', '.join(sorted(missing))}")
            return 1
        found, skipped = find_outliers(reader, minimum)
    for p in found:
        weak = f"  (weak: only {p['n']} posts)" if p["n"] < 10 else ""
        print(f"{p['x']:5.1f}x  {p['views']:>10,} vs usual {p['usual']:,.0f}  "
              f"{p['account']} {p['format']} {p['url']}{weak}")
    if not found:
        print(f"Nothing at {minimum}x or more.")
    if skipped:
        print(f"Skipped {skipped} rows without an account or a plain whole-number view count.")
    return 0


def judge_video(video: float, audio: float | None, want: float | None, log: str) -> tuple[list[str], list[str]]:
    """Turn stream lengths and ffmpeg's log into (errors, notes)."""
    errors, notes = [], []
    if want is not None and abs(video - want) > 0.1:
        errors.append(f"picture lasts {video:.2f}s, planned {want:.2f}s")
    if audio is None:
        notes.append("no sound track")
    else:
        if abs(video - audio) > 0.1:
            errors.append(f"picture {video:.2f}s and sound {audio:.2f}s differ")
        # ebur128 prints a running log, so the summary is the last match
        loud = re.findall(r"I:\s+(-?[\d.]+|-inf) LUFS", log)
        peak = re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", log)
        if not loud or not peak:
            errors.append("could not measure the sound")
        elif float(loud[-1]) <= -50:
            errors.append(f"sound is silent or nearly so ({loud[-1]} LUFS)")
        else:
            if float(peak[-1]) > 0:
                errors.append(f"sound clips (true peak {peak[-1]} dB)")
            elif float(peak[-1]) > -1:
                notes.append(f"true peak {peak[-1]} dB; keep it under -1")
            if not -17 <= float(loud[-1]) <= -11:
                notes.append(f"loudness {loud[-1]} LUFS; about -14 is usual")
    for start, end in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", log):
        notes.append(f"black from {float(start):.1f}s to {float(end):.1f}s")
    for start in re.findall(r"freeze_start: ([\d.]+)", log):
        notes.append(f"picture stands still for 4s or more from {float(start):.1f}s")
    return errors, notes


def cmd_video(path: str, want: float | None, at: str | None, sheet: str) -> int:
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        print("ffmpeg and ffprobe are needed for this check")
        return 1
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                            "stream=codec_type,width,height,avg_frame_rate,duration:format=duration",
                            "-of", "json", path], check=False, capture_output=True, text=True)
    if probe.returncode:
        print(probe.stderr.strip())
        return 1
    info = json.loads(probe.stdout)
    whole = info["format"].get("duration", 0)
    streams = {s["codec_type"]: s for s in reversed(info["streams"]) if "codec_type" in s}
    if "video" not in streams:
        print("no picture in this file")
        return 1
    v, a = streams["video"], streams.get("audio")
    length = float(v.get("duration", whole))
    sound = float(a.get("duration", whole)) if a else None
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-map", "0:v:0",
           "-vf", "blackdetect=d=0.3:pic_th=0.995:pix_th=0.03,freezedetect=n=-60dB:d=4"]
    if a:
        cmd += ["-map", "0:a:0", "-af", "ebur128=peak=true"]
    scan = subprocess.run([*cmd, "-f", "null", "-"], check=False, capture_output=True, text=True)
    if scan.returncode:
        print(scan.stderr[-800:])
        return 1
    errors, notes = judge_video(length, sound, want, scan.stderr)

    times = ([float(x) for x in at.split(",")] if at else
             [min(0.5, length / 2) + i * max(length - 1, 0) / 7 for i in range(8)])
    if any(not 0 <= x < length for x in times):
        print(f"--at times must be from 0 to {length:.2f}")
        return 1
    inputs = [arg for x in times for arg in ("-ss", f"{x:.3f}", "-i", path)]
    each = "".join(f"[{i}:v:0]trim=end_frame=1,setpts=PTS-STARTPTS,scale=360:-2,setsar=1[f{i}];" for i in range(len(times)))
    columns = min(4, len(times))
    graph = (each + "".join(f"[f{i}]" for i in range(len(times))) +
             f"concat=n={len(times)}:v=1,tile={columns}x{-(-len(times) // columns)}:padding=8[out]")
    made = subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", graph, "-map", "[out]",
                           "-frames:v", "1", "-q:v", "2", sheet], check=False, capture_output=True, text=True)
    if made.returncode:
        errors.append(f"no frame sheet: {made.stderr.strip()[-300:]}")
    print(f"{'FAIL' if errors else 'ok  '} {path} {v['width']}x{v['height']} {v['avg_frame_rate']} fps {length:.2f}s")
    for e in errors:
        print(f"     error: {e}")
    for n in notes:
        print(f"     note: {n}")
    if not made.returncode:
        print(f"     look at {sheet}, left to right: {', '.join(f'{x:.1f}s' for x in times)}")
    return int(bool(errors))


def selftest() -> int:
    assert x_len("hello") == 5 and x_len("你好") == 4 and x_len("🍵") == 2
    assert x_len("see https://example.com/a/very/long/path") == 4 + 23
    assert x_len("去github.com/a/b睇") == 2 + 23 + 2
    assert x_len("example.com") == 23 and x_len("Node.js") == 7 and x_len("a.com.") == 24
    assert threads_len("你好") == 2 and threads_len("🍵") == 4
    assert check_text("x", "字" * 140)[0] == [] and check_text("x", "字" * 141)[0]
    assert check_text("threads", "a" * 500 + "\n---\n" + "b" * 500)[0] == []
    assert check_text("threads", "a" * 501)[0] and check_text("threads", "a\n---\n")[0]
    assert check_text("instagram", "Buy {{product}}")[0] and check_text("facebook", "")[0]
    assert check_text("youtube", "t" * 101 + "\nbody")[0]
    rows = [{"account": "a", "views": "100"}] * 9 + [{"account": "a", "views": "1,000"}]
    rows += [{"account": "big", "views": "1000000"}] * 3 + [{"account": "a", "views": "1.2K"}]
    found, skipped = find_outliers(rows, 2)
    assert [p["x"] for p in found] == [10] and skipped == 1
    good = "I: -70.0 LUFS\n I:  -14.2 LUFS\n Peak: -1.5 dBFS"
    assert judge_video(30, 30.02, 30, good) == ([], [])
    assert len(judge_video(30, 28, 25, good)[0]) == 2
    assert judge_video(9, 9, None, "I: -70.0 LUFS\nPeak: -inf dBFS")[0]
    assert judge_video(9, 9, None, "I: -9.0 LUFS\nPeak: 0.4 dBFS")[0]
    assert len(judge_video(9, None, None, "black_start:0 black_end:0.5\nfreeze_start: 2.1")[1]) == 3
    print("selftest ok")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    o = sub.add_parser("outliers")
    o.add_argument("csv")
    o.add_argument("--min", type=float, default=2)
    c = sub.add_parser("check")
    c.add_argument("folder")
    w = sub.add_parser("video")
    w.add_argument("file")
    w.add_argument("--len", type=float, help="planned length in seconds")
    w.add_argument("--at", help="seconds to show on the sheet, e.g. 0.3,4.1,9")
    w.add_argument("--sheet", default="sheet.jpg")
    sub.add_parser("selftest")
    a = ap.parse_args()
    sys.exit(cmd_outliers(a.csv, a.min) if a.cmd == "outliers"
             else cmd_check(a.folder) if a.cmd == "check"
             else cmd_video(a.file, a.len, a.at, a.sheet) if a.cmd == "video" else selftest())
