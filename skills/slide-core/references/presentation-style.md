# Quy ước phong cách slide chung

Tài liệu này cụ thể hóa các nguyên tắc trong [../SKILL.md](../SKILL.md) để dùng cho **mọi** profile (company, masters, lab…). Đây là tiêu chí đánh giá bản đề xuất và review bằng mắt, **không phải** tính năng tự động đã có trong renderer.

## Triết lý

Một bài thuyết trình có ba phần: **câu chuyện**, **một số slide**, và **cách người nói kể câu chuyện bằng slide**. Slide tốt không nên là bản chép nguyên văn để người nói đọc. Nội dung đầy đủ nằm trong Markdown đã được duyệt; slide chỉ là tín hiệu giúp người nghe theo kịp luận điểm.

## Mặc định về nội dung và bố cục

- **Một slide — một ý chính.** Tiêu đề là kết luận hoặc thông điệp quan trọng, không chỉ là nhãn chủ đề. Nếu có hai ý liên quan, chỉ đưa vào cùng slide khi trình tự xuất hiện thật sự giúp giải thích.
- **Chỉ đưa lên slide thứ sẽ được nói đến.** Ưu tiên headline, từ khóa, nhãn trực tiếp trên hình thay vì câu văn dài. Không để slide thay thế lời thuyết trình.
- **Giảm chữ và chi tiết kỹ thuật.** Với bài nói ngắn, hướng người nghe đến vấn đề, cách giải quyết, kết quả, ý nghĩa. Công thức/phương trình chỉ xuất hiện khi cần để hiểu lập luận; không được tự tiện làm sai, xóa hoặc đổi công thức, chứng cứ của nguồn Markdown. Chi tiết quan trọng có thể nằm trong phần chuẩn bị, slide phụ hoặc tài liệu nguồn.
- **Không tối ưu theo định mức số slide/phút.** Số slide do câu chuyện và việc tập nói quyết định; có thể dùng nhiều slide rất ngắn hoặc có lúc không trình chiếu gì.
- **Có thể dùng slide trống có chủ đích** để khán giả tập trung nghe người nói, không phải để che đi nội dung bị lỗi.

## Chữ, màu và khoảng trống

- Sans-serif: Arial, Helvetica, Calibri hoặc font tương đương có đủ glyph tiếng Việt/ký hiệu.
- Cỡ chữ chính nên khoảng **20–36 pt** trong bối cảnh trình chiếu; tiêu đề ngắn có thể lớn hơn. Với biểu đồ, kiểm tra cả trục, chú giải, đơn vị và nhãn.
- Ưu tiên **chữ tối trên nền sáng** hoặc **chữ sáng trên nền tối**; đủ tương phản, tránh nền/hình làm mất chữ.
- Đừng lấp đầy mọi khoảng trống. Một ảnh đẹp hoặc vài từ lớn có thể hiệu quả hơn một trang đầy nội dung.
- Tránh viết toàn bộ tiêu đề bằng **CHỮ HOA**.

## Hình, danh sách và sự tập trung

- Chọn ảnh, sơ đồ, đồ thị sắc nét, đúng câu chuyện. Mọi chữ bên trong phải đọc được khi chiếu.
- Trên slide, bỏ cách đánh số hình/bảng/phương trình kiểu bài báo trừ khi cần tham chiếu; vẫn giữ dấu vết nguồn trong slide plan.
- Hạn chế bullet points. Không dùng một bullet đứng lẻ. Nếu buộc phải liệt kê, chỉ chọn vài mục và công bố lần lượt theo nhịp nói.
- Tránh hiệu ứng chuyển cảnh trang trí. Chỉ dùng hiệu ứng xuất hiện theo bước nếu nó giúp người xem theo dõi lời giải thích. Với hai hình cần phân tích tuần tự, có thể hiện từng hình một.
- Video/ảnh động có thể tốt hơn hình tĩnh khi phải mô tả quá trình hoặc chuyển động. Chỉ thêm nếu có tệp hợp lệ, hỗ trợ phát và phương án dự phòng; không thêm chỉ vì đẹp mắt.
- Logo đơn vị, ngày trình bày: **chỉ ở slide đầu** theo mặc định. Tránh lặp footer không có ích trên mọi slide.

## Quy trình thực thi trong tool_slide

1. Đọc câu chuyện Markdown, hiểu logic của tác giả và xác nhận hình/công thức/chứng cứ.
2. Đề xuất slide plan: một thông điệp mỗi slide, headline ngắn, lựa chọn hình phù hợp, provenance rõ ràng.
3. Xác định phần sẽ **nói** nhưng không cần **chiếu**. Không xóa dữ liệu nguồn hoặc đánh mất luận cứ trọng yếu.
4. Với nội dung cần hiện tuần tự, ghi ý định trong review; **hiện tại** có thể tách thành nhiều slide kế tiếp nhau, không giả định renderer hỗ trợ animation.
5. Kiểm tra độ dễ đọc và nhịp kể chuyện trên thiết bị trình chiếu thực tế. Người dùng review PPTX trong ONLYOFFICE.

**Ranh giới hiện tại:** CLI đang tạo bản nháp từ heading Markdown; chưa tự động tóm tắt bằng AI, áp profile vào layout, tạo animation, chèn video, speaker notes, hay kiểm tra tràn chữ. Những nguyên tắc ở trên định hướng thiết kế và lộ trình chứ không phải cam kết tính năng.

## Câu hỏi kiểm tra nhanh

1. Người nghe nhớ được **một thông điệp** gì sau slide này?
2. Họ có thể đọc mọi chữ quan trọng từ xa không?
3. Có chữ, hình, công thức, logo hay footer nào **không được nhắc đến** khi thuyết trình không?
4. Slide đang hỗ trợ người nói hay đang buộc người nói phải đọc?
5. Phần lược bỏ có làm mất bằng chứng, làm sai ý hoặc đứt mạch câu chuyện không?

## Ghi chú về công cụ

Các ví dụ thuyết trình của Steve Jobs gợi ý việc dùng hình ảnh mạnh, headline ngắn và nhịp xuất hiện có chủ đích; đây không phải khuôn mẫu duy nhất. Keynote là sở thích của một số tác giả, còn LaTeX/PowerPoint có các đánh đổi riêng về tự do bố cục. Không xem sở thích phần mềm là quy tắc bắt buộc: dự án này vẫn dùng **PPTX có thể chỉnh sửa** làm đầu ra.
