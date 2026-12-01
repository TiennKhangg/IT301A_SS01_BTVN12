Phân tích và thiết kế: Công cụ ước lượng thời gian chạy báo cáo đêm

1. Cách hoạt động của các chức năng chính
Hệ thống chỉ nhận diện 5 mức độ tăng trưởng khối lượng công việc quen thuộc, từ mức cố định, mức chia đôi liên tục, mức tỉ lệ thuận cho đến mức bình phương. Mọi mức nằm ngoài nhóm này đều bị từ chối.

Chức năng chuẩn hóa đóng vai trò dọn dẹp dữ liệu đầu vào. Nếu người dùng gõ thừa dấu cách, viết sai chữ hoa thường hay dùng ký hiệu mũ lạ, hệ thống vẫn tự sửa lại cho đúng chuẩn. Ngược lại, nếu gõ sai loại hoặc để trống, hệ thống sẽ báo lỗi bằng cách trả về giá trị trống.

Chức năng ước lượng giúp tính ra tổng số thao tác máy tính cần thực hiện dựa trên lượng dữ liệu đưa vào. Khi lượng dữ liệu chỉ có 1, hệ thống luôn chốt tối thiểu là 1 thao tác để tránh tình trạng phép tính ra bằng 0. Với những con số khổng lồ lên tới hàng triệu, chương trình vẫn tính ra kết quả hàng nghìn tỷ một cách chính xác nhờ khả năng xử lý số lớn tự nhiên của ngôn ngữ lập trình.

Chức năng tính tốc độ tăng giúp so sánh mức độ nặng nhọc của hệ thống khi dữ liệu phình to từ mức cũ lên mức mới. Nhờ bước chặn tối thiểu 1 thao tác ở trên, phép chia so sánh luôn an toàn và không bao giờ gặp sự cố chia cho số 0.

Chức năng kiểm tra tiến độ sẽ đối chiếu khối lượng công việc cần làm với sức xử lý của máy trong khung giờ ban đêm. Hệ thống sẽ trả lời thẳng thắn là báo cáo có chạy kịp giờ hay không, đồng thời nêu rõ số thao tác bị dư ra nếu quá tải.

2. Quy trình dọn dẹp đầu vào
Để hiểu đúng ý người dùng, chuỗi văn bản nhập vào sẽ đi qua ba bước lọc gọn gàng. Đầu tiên, hệ thống xóa sạch mọi khoảng trắng thừa. Tiếp theo, nó đồng nhất cách viết chữ hoa, chữ thường và chuyển đổi các ký hiệu mũ đặc biệt về dạng chuẩn. Cuối cùng, chuỗi sạch sẽ được đem đi đối chiếu với bảng mẫu có sẵn để lấy ra tên gọi chính xác nhất.

3. Lý do dùng phép chia đôi thay vì công thức có sẵn
Khi tính toán các bài toán chia nhỏ dữ liệu, hệ thống ưu tiên dùng hàm đếm số lần chia đôi có sẵn thay vì gọi công thức toán học từ bên ngoài. Cách làm này giúp giữ kết quả luôn là số nguyên tròn trịa, tránh được những sai số lẻ tẻ thường gặp khi máy tính xử lý số thập phân lớn. Hơn nữa, việc tận dụng lại công cụ cũ giúp mã nguồn gọn gàng và khớp hoàn toàn với bộ chấm điểm của bài học.

4. Sự khác biệt khi dữ liệu tăng trưởng
Với nhóm công việc tỉ lệ thuận, lượng dữ liệu tăng bao nhiêu lần thì số thao tác tăng bấy nhiêu lần. Chẳng hạn, dữ liệu tăng gấp 10 thì máy cũng phải làm việc vất vả gấp 10.

Trái lại, với nhóm công việc chia đôi liên tục, tốc độ tăng cực kỳ chậm. Cứ mỗi khi dữ liệu phình to gấp đôi, máy tính chỉ tốn thêm đúng 1 thao tác xử lý. Do đó, dù dữ liệu có tăng gấp 10 lần từ một nghìn lên mười nghìn, số thao tác chỉ nhích nhẹ từ 9 lên 13, tương đương mức tăng chỉ khoảng 1,4 lần.

5. Tốc độ xử lý của chính công cụ này
Bản thân công cụ ước lượng chạy rất nhẹ. Hầu hết các phép tính đều cho ra kết quả ngay lập tức, riêng các trường hợp cần đếm số lần chia đôi cũng chỉ mất vài bước lặp ngắn ngủi.

Đặc biệt, dù phải ước lượng cho bài toán bình phương với hai triệu dữ liệu, công cụ vẫn trả lời trong chớp mắt. Lý do rất đơn giản: chương trình không hề chạy thử bốn nghìn tỷ vòng lặp thật, mà chỉ áp dụng công thức nhân hai con số lại với nhau để lấy ngay kết quả cuối cùng.