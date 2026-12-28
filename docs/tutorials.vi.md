# Hướng dẫn

[English](tutorials.md) · [繁體中文](tutorials.zh-TW.md) · [简体中文](tutorials.zh-CN.md) · [日本語](tutorials.ja.md) · [한국어](tutorials.ko.md) · [Español](tutorials.es.md) · [Français](tutorials.fr.md) · [Deutsch](tutorials.de.md) · [Português (Brasil)](tutorials.pt-BR.md) · **Tiếng Việt**

[Quay lại README](README.vi.md)

Sáu bài hướng dẫn ngắn. Hãy làm bài đầu tiên trước, sau đó theo thứ tự nào cũng được. "Kettle & Fog" là tiệm trà hư cấu và các con số chỉ là ví dụ.

1. [Thiết lập thương hiệu](#brand)
2. [Biến một bài thành công thành kịch bản của bạn](#research)
3. [Biến một bản ghi dài thành một tuần bài đăng](#week)
4. [Làm một video ngắn và kiểm tra](#video)
5. [Đăng bài, rồi rút kinh nghiệm](#publish)
6. [Dùng trong Meta Muse](#muse)

<a id="brand"></a>
## 1. Thiết lập thương hiệu

**Bạn cần:** trang web của bạn, hoặc năm đến mười bài cũ mà bạn ưng ý.

1. Nói: "Đọc trang web của tôi và viết design.md. Trang web là ..."
2. Trợ lý lấy màu sắc và phông chữ từ mã của trang web, và giọng văn từ chính câu chữ của bạn.
3. Nó chỉ hỏi những gì không tìm thấy: viết cho ai, điều duy nhất cần nhớ, những điều nào được phép nói và điều gì bạn không bao giờ muốn nói.
4. Đọc kết quả. Sửa chỗ nào chưa đúng, rồi đồng ý. Mọi bước sau đều làm theo file này.

Quy tắc hữu ích là quy tắc có thể bị vi phạm. "Không bao giờ nói detox" dùng được. "Hãy thân thiện" thì không.

**Bạn nhận được:** `marketing/<brand>/design.md`.

<a id="research"></a>
## 2. Biến một bài thành công thành kịch bản của bạn

Một triệu lượt xem của tài khoản lớn có thể chỉ là ngày bình thường. Hãy tìm bài vượt mức thường ngày **của chính tài khoản đó**.

1. Thu thập khoảng mười bài gần đây cho mỗi tài khoản, kể cả bài bình thường, vào một file tên `posts.csv`:

   ```csv
   account,url,views
   teashop,p5,980
   teashop,p6,4700
   teashop,p7,1000
   ```

2. Nói: "Tìm các bài vượt trội trong posts.csv và cho tôi ba kịch bản." Với mười bài của tiệm trà ví dụ, kết quả kiểm tra là:

   ```text
     4.5x       4,700 vs usual 1,035  teashop  p6
   ```

3. Trợ lý giải thích vì sao bài đó có lẽ đã hiệu quả: câu đầu tiên, lời hứa, thứ tự trình bày.
4. Nó đề xuất tối đa ba kịch bản mượn công thức, không mượn câu chữ. Hãy chọn một.

| Thời gian | Lời nói | Bắt đầu ở từ | Chữ trên màn hình |
|---|---|---|---|
| 0-2 giây | Bạn đang làm cháy trà xanh. | Bạn | Trà bị cháy? |
| 2-9 giây | Nước sôi làm trà bị đắng. | Nước | Quá nóng = đắng |
| 9-16 giây | Tắt bếp. Chờ ba phút rồi rót. | Tắt | Chờ 3 phút |
| cuối | Thử tối nay nhé. | Thử | Tối nay |

**Bạn nhận được:** `content/<name>/script.md`. Thời gian chỉ được ghi trong bảng này, nên hình ảnh, phụ đề và âm thanh luôn khớp nhau.

<a id="week"></a>
## 3. Biến một bản ghi dài thành một tuần bài đăng

**Bạn cần:** một podcast, bài nói, buổi livestream hoặc video dài, hoặc bản chép lời của nó.

1. Nói: "Biến cái này thành một tuần bài đăng."
2. Trợ lý liệt kê những đoạn tự nó đã có nghĩa, kèm thời điểm.
3. Mỗi đoạn chỉ có **một** định dạng phù hợp nhất: video ngắn, carousel, chuỗi bài hoặc bài blog. Nếu chỉ có ba đoạn hay, bạn nhận ba nội dung, không phải mười lăm.
4. Mỗi nội dung được viết lại theo cách người ta đọc ở nơi đó, rồi được kiểm tra độ dài:

   ```text
   ok   threads.md [58]
   ok   x.md [58]
   ```

5. Cả tuần được ghi vào `calendar.md`, bài mạnh nhất đứng đầu.

Đếm bằng mắt dễ sai: trên X, một chữ Hán tính là hai ký tự và một liên kết tính là 23.

<a id="video"></a>
## 4. Làm một video ngắn và kiểm tra

Có ba cách:

- **Bạn tự quay.** Trợ lý đưa danh sách cảnh quay, đề xuất cách dựng rồi chờ bạn đồng ý.
- **Trợ lý làm bằng mã,** tốt nhất là với [HyperFrames](https://github.com/heygen-com/hyperframes).
- **Chỉ có chữ và ảnh.** Skill có sẵn một công cụ dự phòng nhỏ. Công cụ này cần `ffmpeg` và gói Python Pillow.

[Xem video ví dụ](https://ketherchau.github.io/marketing-pipeline-skill/watch/vi.html#backup) (11 giây, không có tiếng). Video được làm bằng công cụ dự phòng với bốn dòng này:

```python
SHOTS = [                         # số giây, tiêu đề, dòng nhỏ, ảnh hoặc None
    (2.5, "You're burning your green tea", "", None),
    (3.0, "Boiling water turns it bitter", "", None),
    (3.0, "Kettle off. Wait 3 minutes.", "Then pour", None),
    (2.5, "Try it tonight", "Kettle & Fog", None),
]
```

Sau đó, mọi video đều qua cùng một bước kiểm tra:

```text
ok   final.mp4 1080x1920 30/1 fps 11.00s
     note: no sound track
     look at sheet.jpg, left to right: 0.5s, 1.9s, 3.4s, 4.8s, 6.2s, 7.6s, 9.1s, 10.5s
```

<img src="images/video-check.jpg" alt="Tám khung hình của video ví dụ trong một ảnh" width="620">

Video không đạt nếu sai thời lượng, âm thanh không dài bằng hình, hoặc tiếng bị câm hay bị vỡ. Tấm ảnh gộp giúp đánh giá điều mà con số không cho biết: câu mở đầu có đọc được không, phụ đề có rõ không, trông có giống thương hiệu của bạn không? Trợ lý không nghe được, nên bạn hãy tự nghe một lần.

<a id="publish"></a>
## 5. Đăng bài, rồi rút kinh nghiệm

<img src="images/approval.png" alt="Cuộc trò chuyện trong đó trợ lý cho xem bài đã xong và chờ đồng ý" width="620">

1. Nói: "Chuẩn bị bài về trà." Bạn sẽ thấy chính xác nội dung, hình ảnh, tài khoản, giờ đăng và nhãn AI.
2. Đồng ý, hoặc yêu cầu sửa. Nếu có gì thay đổi, trợ lý sẽ hỏi lại.
3. Tự đăng, hoặc đăng qua kết nối chính thức mà bạn đã thiết lập. Skill không bao giờ nhấp chuột thay bạn trên Facebook, Instagram hay Threads, vì tài khoản có thể bị hạn chế do việc đó.
4. Khoảng hai ngày sau, và một lần nữa sau một tuần, hãy nói: "Đây là số liệu."
5. Trợ lý so từng bài với mức thường ngày **của chính bạn**, viết một dòng vào `playbook.md` và đề xuất một điều nên thay đổi lần tới.

Nếu những bài làm tốt về một chủ đề vẫn không ai xem, hãy đổi chủ đề trước khi đổi cách dựng.

<a id="muse"></a>
## 6. Dùng trong Meta Muse

> Hướng dẫn cho Muse còn mới và chưa được thử trong Muse. Nếu có gì không hoạt động, hãy [mở một issue](https://github.com/ketherchau/marketing-pipeline-skill/issues).

Muse không có nút cài skill, nên bạn đưa skill cho nó qua cuộc trò chuyện.

1. Gửi đoạn này cho Muse, điền thương hiệu của bạn:

   ```text
   Đọc https://github.com/ketherchau/marketing-pipeline-skill, gồm cả skills/marketing-pipeline/SKILL.md và references/muse.md. Lưu thư mục skills/marketing-pipeline thành một skill trong workspace tên là marketing-pipeline. Sau đó thiết lập cho thương hiệu của tôi, [tên và trang web], và tạo Space marketing mà nó mô tả. Không đăng bất cứ thứ gì.
   ```

   Nếu Muse không mở được liên kết, hãy [tải file zip](https://github.com/ketherchau/marketing-pipeline-skill/archive/refs/heads/main.zip) và đính kèm.

2. Mở Space. Thêm một ý tưởng, đóng lại rồi mở ra để xem đã lưu chưa.
3. Từ đó, chỉ cần nói "dùng skill marketing-pipeline của tôi" trong bất kỳ cuộc trò chuyện nào.

<img src="images/space.png" alt="Hai màn hình điện thoại: danh sách hôm nay và một bài đăng với nội dung, độ dài và các nút" width="620">

Hình này là bản phác thảo của kế hoạch mà skill đưa cho Muse. Của bạn sẽ khác.

- "Mark ready" nghĩa là bản nháp đã ổn. Nó không đăng gì cả.
- Muốn cho ai xem Space, hãy mời riêng họ. Liên kết công khai cũng sẽ sao chép cả những bài chưa đăng.

Hướng dẫn đầy đủ nằm trong [muse.md](../skills/marketing-pipeline/references/muse.md) (tiếng Anh).
