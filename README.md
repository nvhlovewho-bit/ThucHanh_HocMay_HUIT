# Thực hành Học máy - HUIT

Lời giải **40 bài trên lớp và về nhà** theo 6 PDF người học cung cấp. Mỗi tuần là một notebook Colab độc lập: yêu cầu → cách làm → code → bảng/biểu đồ → hướng dẫn nhận xét. File `TH_HocMay_Buoi_1.ipynb` trước đây được giữ nguyên; bộ bài giải mới nằm trong `notebooks/`.

## Mở và chạy trên Colab

Chọn tuần trong bảng, bấm liên kết Colab, chọn **Runtime → Run all**. CPU là đủ; không cần GPU, đăng nhập Kaggle hoặc clone repo. Chạy theo thứ tự cell trong một tuần; không cần chạy các tuần theo thứ tự.

| Tuần | Nội dung | Số bài | Colab |
|---|---|---:|---|
| 1 | Hồi quy | 6 | [Mở tuần 1](https://colab.research.google.com/github/nvhlovewho-bit/ThucHanh_HocMay_HUIT/blob/main/notebooks/Tuan1_Regression.ipynb) |
| 2 | KNN và SVM | 7 | [Mở tuần 2](https://colab.research.google.com/github/nvhlovewho-bit/ThucHanh_HocMay_HUIT/blob/main/notebooks/Tuan2_KNN_SVM.ipynb) |
| 3 | Naive Bayes và Decision Tree | 6 | [Mở tuần 3](https://colab.research.google.com/github/nvhlovewho-bit/ThucHanh_HocMay_HUIT/blob/main/notebooks/Tuan3_NaiveBayes_DecisionTree.ipynb) |
| 4 | Phân cụm | 9 | [Mở tuần 4](https://colab.research.google.com/github/nvhlovewho-bit/ThucHanh_HocMay_HUIT/blob/main/notebooks/Tuan4_Clustering.ipynb) |
| 5 | PCA và LDA | 5 | [Mở tuần 5](https://colab.research.google.com/github/nvhlovewho-bit/ThucHanh_HocMay_HUIT/blob/main/notebooks/Tuan5_PCA_LDA.ipynb) |
| 6 | MDP và Q-Learning | 7 | [Mở tuần 6](https://colab.research.google.com/github/nvhlovewho-bit/ThucHanh_HocMay_HUIT/blob/main/notebooks/Tuan6_ReinforcementLearning.ipynb) |

Notebook dùng các thư viện sẵn trong Colab. Với Jupyter trên máy:
```bash
python -m pip install -r requirements.txt
jupyter notebook
```
Nếu chưa có lệnh jupyter, cài thêm `notebook` hoặc mở bằng VS Code.

## Nội dung từng tuần

1. Tuần 1: giá nhà giả lập đơn/đa biến; thay cỡ mẫu và nhiễu; Logistic BMI; hồi quy Diabetes; đổi ngưỡng; Linear Regression Boston.
2. Tuần 2: KNN Iris với K và khoảng cách; KNN Boston; SVC Iris các tỷ lệ chia; SVR linear/RBF Boston; các kernel trên Breast Cancer; GridSearchCV; KNN và SVC poly/RBF Digits.
3. Tuần 3: Gaussian/Multinomial/Bernoulli NB Iris; spam; Pima Diabetes; Decision Tree các tỷ lệ chia; so NB/Tree Bank Marketing; so NB/Tree Digits; ví dụ lưu/tải mô hình.
4. Tuần 4: phân cấp khách hàng, sinh viên, thành phố; K-Means tuổi–chi tiêu và phản hồi sản phẩm; phân cấp tiếp thị, văn bản, hình ảnh; K-Means Iris.
5. Tuần 5: PCA Wine giữ 95%; PCA Iris 2D/3D; LDA Wine; PCA 2D + K-Means Digits; Logistic trước/sau LDA 9 chiều.
6. Tuần 6: giao hàng và tồn kho bằng VI; quảng cáo bằng Q-Learning; giao hàng/tồn kho bằng Q-Learning; mê cung trượt 0.1 bằng VI; sản xuất 3 tháng bằng PI; làm lại hai bài về nhà bằng Q-Learning.

[Đối chiếu nguyên văn phần bài tập với từng mục lời giải](docs/DOI_CHIEU_DE_BAI.md).

## Dữ liệu và những điểm cần hiểu đúng

- **Boston Housing:** giữ đúng dataset đề, tải OpenML ID 531 (parser liac-arff để tương thích pandas mới) thay `load_boston` đã bị gỡ. 506 mẫu, 13 biến, MEDV nghìn USD. Dữ liệu lịch sử chỉ dùng tái hiện bài tập; cần đọc giới hạn và biến nhạy cảm trong tài liệu scikit-learn.
- **Diabetes hồi quy:** dùng `load_diabetes` ở tuần 1. Đích liên tục đo tiến triển bệnh.
- **Diabetes phân lớp:** tuần 3 dùng Pima OpenML ID 37 theo quyền chọn nguồn khác của đề. Không biến nhãn tiến triển thành nhãn có/không mắc bệnh. Một số chỉ số sinh lý 0 được xem là thiếu và impute trong train.
- **Spam:** UCI SMS Spam Collection là SMS tiếng Anh, được dùng như bộ Spam Collection đề cho phép; không gọi là email tiếng Việt. Bỏ tin trùng và nhãn mâu thuẫn trước chia.
- **Bank:** UCI `bank.csv` 4.521 mẫu (bản mẫu chính thức); đổi `BANK_MEMBER` sang `bank-full.csv` để dùng 45.211 mẫu. Bỏ `duration` khi dự đoán trước cuộc gọi; không tự thêm cột thu nhập.
- **Giả lập:** giá nhà, BMI, các ví dụ phân cụm khi đề không cấp dữ liệu và toàn bộ môi trường RL được ghi rõ giả định. Dữ liệu và ảnh tự tạo chỉ phục vụ thực hành.
- **LDA:** tối đa số lớp trừ 1 chiều. Tỷ lệ LDA là khả năng phân biệt giữa các hướng, khác tổng phương sai của PCA.
- **Phân cụm:** Accuracy phải ghép nhãn Hungarian; báo thêm ARI/NMI. Đây là độ khớp trên dữ liệu đã phân cụm, không phải kiểm tra ngoài mẫu.
- **RL:** có hành động hợp lệ, terminal không bootstrap, seed đánh giá riêng, trần số bước, kiểm tra tổng xác suất, Bellman residual và so nghiệm động. Sản xuất có trạng thái (tháng,tồn kho), đúng chân trời 3 tháng. Q-Learning được đánh giá qua value gap, không mặc định tối ưu.

## Tốc độ và tính tái lập

Không dùng GPU, mạng sâu hoặc grid lớn. GridSearchCV dùng 2 worker và 3–5 fold trên dữ liệu nhỏ. Dendrogram chỉ áp dụng bộ nhỏ. Tải dữ liệu lần đầu cần Internet, các lần sau dùng `data_cache/`. Nếu tải lỗi, notebook báo rõ nguồn và tên file cần đặt vào cache, không tự thay dữ liệu giả.

Random seed cố định. Scale, impute, vector hóa văn bản và giảm chiều có giám sát được fit bên trong train/pipeline. Bài so tỷ lệ chia/nhiều cấu hình trên test được ghi là minh họa; chọn cấu hình chính thức dùng CV trong train.

Mỗi bài tự hiển thị kết quả thật khi chạy, không viết sẵn số Accuracy chưa thực nghiệm. Cột `seconds` phụ thuộc máy và phiên bản. Chạy toàn bộ từ kernel mới để tái tạo.

## Kết quả và kiểm tra

**Đã kiểm tra: 6/6 notebook, 40 bài, 52 cell code chạy thành công.** [Bảng kiểm tra và thời gian thực tế](docs/KIEM_TRA_CHAY.md) · [Lần chạy thành công](https://github.com/nvhlovewho-bit/ThucHanh_HocMay_HUIT/actions/runs/49966078843).

Mỗi tuần tạo `outputs/tuanN/` chứa bảng CSV, dự đoán, ảnh PNG và mô hình/Q-table nếu phù hợp. Cell cuối tạo `outputs/tuanN_ket_qua.zip`. Trên Colab, mở Files → tìm ZIP → chuột phải Download. Kết quả runtime Colab là tạm thời, tải trước khi ngắt.

GitHub Actions thực thi từng notebook trong **kernel sạch**, kiểm tra cấu trúc, cú pháp, đủ 40 mục và không có cell lỗi. Trạng thái thực tế xem [Actions](https://github.com/nvhlovewho-bit/ThucHanh_HocMay_HUIT/actions). Mỗi job lưu notebook đã chạy cùng các bảng/hình trong artifact `Colab-week-N-executed` (30 ngày). Notebook nguồn giữ gọn không có output; mở artifact nếu cần xem kết quả đã thực thi.

Chạy kiểm tra ở máy:
```bash
python scripts/validate_notebooks.py --static-only
python scripts/validate_notebooks.py
```

## Nguồn dữ liệu và tài liệu

- 6 PDF thực hành tuần 1–6 người học cung cấp; trích phần bài tập trong docs để đối chiếu, không tải lại toàn bộ PDF lên repo.
- [scikit-learn: bộ dữ liệu nhỏ](https://scikit-learn.org/stable/datasets/toy_dataset.html)
- [scikit-learn: fetch_openml](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_openml.html)
- [OpenML Boston, ID 531](https://www.openml.org/d/531)
- [OpenML Pima Diabetes, ID 37](https://www.openml.org/d/37)
- [UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)
- [UCI Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing), Moro, Rita & Cortez (2014), DOI: 10.24432/C5K306.
- [scikit-learn: PCA](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html)
- [scikit-learn: LDA](https://scikit-learn.org/stable/modules/generated/sklearn.discriminant_analysis.LinearDiscriminantAnalysis.html)
- [scikit-learn: tránh rò rỉ dữ liệu](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage)
