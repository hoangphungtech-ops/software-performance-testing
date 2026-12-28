# JPetStore — Software Performance Testing

Portfolio tóm tắt đồ án môn Kiểm chứng phần mềm (11/2026): xây dựng kịch bản kiểm thử tải, thực nghiệm và so sánh Grafana k6 với Apache JMeter trên ứng dụng MyBatis JPetStore.

## Đóng góp cá nhân

- Phụ trách xây dựng kịch bản demo kiểm thử hiệu năng trong đồ án nhóm.
- Cùng nhóm đối chiếu kết quả tải giữa hai công cụ và đánh giá theo tiêu chí của kịch bản.

## Phạm vi và môi trường

- JPetStore 6.4.1-SNAPSHOT, Apache Tomcat, HSQLDB nhúng, Windows 11 (môi trường local).
- Endpoint: `GET http://127.0.0.1:8080/jpetstore/catalog`.
- Tăng dần đến 10 VU trong 30 giây, giữ 90 giây; thời gian nghỉ 1 giây.
- Kiểm tra HTTP 200; tiêu chí p95 < 2.000 ms, tỷ lệ lỗi < 1%.
- Hai lượt thực nghiệm sử dụng phiên bản Java khác nhau (k6: Java 25, JMeter: Java 21).

## Kết quả ghi nhận trong báo cáo (19/11/2026)

| Chỉ số | k6 (tổng hợp JSON được dẫn trong báo cáo) | JMeter (Aggregate Report) |
|---|---:|---:|
| Số request | 1.050 | 1.049 |
| Trung bình | 3,69 ms | 2 ms |
| p95 | 12,87 ms | 7 ms |
| Thông lượng | 8,69 req/s | 8,8 req/s |
| Tỷ lệ lỗi | 0% | 0% |
| HTTP 200 | 1.050/1.050 | 1.049/1.049 |
| Tiêu chí tải | Đạt | Đạt |

Đây là số liệu được trích từ bảng so sánh trong báo cáo học phần, không phải kết quả chạy lại hiện tại. Không kết luận công cụ nào nhanh hơn: mức tải nhỏ, một endpoint đọc dữ liệu, ứng dụng và công cụ chạy chung máy; mỗi công cụ có một lượt chính thức và điều kiện chạy chưa hoàn toàn đồng nhất. Gatling chỉ được nghiên cứu lý thuyết.

## Cấu trúc portfolio

- `jpetstore-load.js`: mã k6 trích từ báo cáo, chuẩn hóa thụt lề.
- `jpetstore-load.jmx`: Test Plan tái tạo từ mô tả cấu hình trong báo cáo (không phải tệp JMX gốc).
- `report-summary.csv`: số liệu tổng hợp chép từ báo cáo, không phải log thô.

## Tái hiện trên máy cá nhân

1. Chuẩn bị ứng dụng [MyBatis JPetStore 6](https://github.com/mybatis/jpetstore-6), chạy local và xác nhận endpoint trên trả HTTP 200.
2. Cài đặt k6 hoặc JMeter (báo cáo sử dụng JMeter 5.6.3).
3. Với k6, chạy từ thư mục gốc:
   ```sh
   k6 run --summary-export=k6-summary.json jpetstore-load.js
   ```
4. Với JMeter, mở Test Plan trong GUI hoặc chạy CLI:
   ```sh
   jmeter -n -t jpetstore-load.jmx -l jmeter-results.jtl
   ```
   Sau khi chạy, xem Aggregate Report để đối chiếu ngưỡng p95 và tỷ lệ lỗi. Constant Timer đặt trước request, trong khi k6 sleep sau request; hai cách gần tương đương nhưng không tuyệt đối đồng nhất.

Chỉ chạy đối với ứng dụng local được phép kiểm thử. Kịch bản JMX tái tạo và mã trích xuất chưa được chạy lại với JPetStore trong quá trình chuẩn bị portfolio.

## Phạm vi công khai

Portfolio chỉ chứa phần tóm tắt kỹ thuật và kịch bản tái tạo từ báo cáo. Không bao gồm báo cáo nhóm đầy đủ, bảng phân công, thông tin định danh thành viên, ảnh chụp gốc hay mã nguồn ứng dụng JPetStore.

## Lưu minh chứng khi chạy lại

Chạy hai công cụ trên **cùng môi trường local**, cùng phiên bản JDK và cùng dữ liệu ứng dụng. Lưu file JSON từ k6, file JTL và Aggregate Report của JMeter; ghi ngày giờ, phiên bản tool, cấu hình VU và kết quả. Trước khi chia sẻ, rà soát để loại bỏ token, thông tin định danh, URL nội bộ không cần công khai và dữ liệu nhạy cảm.

`python verify-report.py` kiểm tra tính nhất quán của bảng số liệu đã chép từ báo cáo (ngưỡng p95, tỷ lệ lỗi, HTTP 200); **không thay thế chạy performance test**. Kết quả lịch sử trong CSV không bị sửa hoặc gắn nhãn là lượt chạy mới.
