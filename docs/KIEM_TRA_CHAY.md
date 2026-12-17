# Kiểm tra thực thi notebook

Ngày kiểm tra: **17/12/2026** (giờ Việt Nam).

**Kết quả: 6/6 notebook PASS, đủ 40 bài, thực thi 52 cell code trong 6 kernel độc lập.**

Nguồn đã kiểm tra: [commit 9f4b3a2](https://github.com/nvhlovewho-bit/ThucHanh_HocMay_HUIT/commit/9f4b3a2b942779f50b97e40b101e00d8de31b487). Bản ghi kiểm tra: [GitHub Actions](https://github.com/nvhlovewho-bit/ThucHanh_HocMay_HUIT/actions/runs/49966078843). Tài liệu này được thêm sau khi kiểm tra; không sửa code notebook.

## Thời gian và số đầu ra

| Tuần | Bài | Cell code | Bảng CSV | Giây chạy notebook | Kết quả |
|---|---:|---:|---:|---:|---|
| 1 | 6 | 8 | 18 | 8.25 | PASS |
| 2 | 7 | 9 | 47 | 14.44 | PASS |
| 3 | 6 | 8 | 46 | 11.84 | PASS |
| 4 | 9 | 11 | 29 | 7.60 | PASS |
| 5 | 5 | 7 | 17 | 9.10 | PASS |
| 6 | 7 | 9 | 44 | 9.83 | PASS |
| Tổng | 40 | 52 | 201 | 61.06 | PASS |

Thời gian lấy từ runner Ubuntu, Python 3.11, CPU, mỗi tuần chạy từ kernel mới. Bao gồm thực thi notebook và tải dữ liệu trong notebook, **không** bao gồm khởi tạo runner hoặc cài thư viện. Colab, mạng, cache và phiên bản thư viện khác có thể cho thời gian khác; đây không phải cam kết thời gian.

## Phạm vi đã xác nhận

Kiểm tra nbformat hợp lệ, cú pháp Python, đủ số bài theo từng tuần và chạy toàn bộ cell theo thứ tự với allow_errors=False. Mỗi tuần phải xuất bảng CSV. Không dùng output điền tay để vượt kiểm tra.

Trong code có thêm kiểm tra hình dạng Boston, kiểu nhãn Pima, dự đoán sau khi tải lại joblib, số chiều LDA, ngưỡng phương sai PCA, tổng xác suất MDP, hành động hợp lệ, Bellman residual và so nghiệm tồn kho VI/PI, sản xuất PI/backward induction.

## Một số kết quả quan sát từ lần chạy

- Tuần 1: hồi quy giá nhà đa biến có RMSE 188.3650 triệu VND trên dữ liệu giả lập của bài; hồi quy Diabetes có RMSE 53.8534 theo đơn vị mục tiêu của bộ dữ liệu.
- Tuần 2: KNN Iris chọn K=3, p=2 bằng CV; KNN Boston chọn K=3. SVR RBF Boston có RMSE test 3.5693 nghìn USD. SVC RBF Digits đạt Accuracy 0.9750 trên phép chia cố định.
- Tuần 3: baseline dự đoán lớp đa số ở Bank đạt Accuracy 0.8851 và cao hơn hai cấu hình NB/Tree trong phép chia này. Vì vậy phải xem thêm Recall/F1 lớp đăng ký; không tuyên bố mô hình phân loại tốt chỉ dựa Accuracy.
- Tuần 4: số cụm được suy ra từ dendrogram/Elbow, không ép trùng nhóm giả định lúc sinh dữ liệu. Vector văn bản dùng average linkage + cosine, Ward dùng Euclidean.
- Tuần 5: Wine cần 10 PC để giữ ít nhất 95% phương sai; giữ 96.17%. Hai PC của Digits chỉ giữ khoảng 21.59%, nên giảm 2D có thể làm mất thông tin phân lớp. Logistic trên dữ liệu gốc Digits đạt Accuracy 0.9722 và tốt hơn phương án LDA9 trong phép chia này.
- Tuần 6: kế hoạch sản xuất ba tháng có lợi nhuận kỳ vọng 9.705 đơn vị từ tồn kho 0 theo giả định mô phỏng. Q-Learning được báo qua value gap; không khẳng định luôn bằng nghiệm VI/PI sau số episode hữu hạn.

Các con số chỉ áp dụng dữ liệu, seed, cấu hình và phép chia trong notebook. Những kết quả có vẻ “không cải thiện” vẫn được giữ và giải thích, không thay số để làm đẹp.

## Tải kết quả đã thực thi

Mở [lần chạy thành công](https://github.com/nvhlovewho-bit/ThucHanh_HocMay_HUIT/actions/runs/49966078843), kéo đến **Artifacts**, chọn `Colab-week-N-executed`.

Mỗi gói gồm `executed/` (notebook đã chạy và JSON kiểm tra), `outputs/tuanN/` (CSV, PNG, mô hình/Q-table nếu có) và ZIP kết quả của tuần. Artifact được giữ 30 ngày. Khi hết hạn, mở notebook nguồn bằng Colab và Run all để tạo lại.

Notebook nguồn trong `notebooks/` được giữ gọn, chưa nhúng các output nặng. Toàn bộ biểu đồ và số liệu sinh lại khi chạy. Các notebook đã kiểm tra trên Python/Jupyter qua GitHub Actions; chưa điều khiển một phiên Colab của người dùng để xác nhận giao diện trình duyệt.
