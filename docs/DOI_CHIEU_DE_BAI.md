# Đối chiếu bài tập và lời giải

Bộ lời giải gồm 40 bài: 6 + 7 + 6 + 9 + 5 + 7. Mỗi notebook có tiêu đề đúng số bài và tách Trên lớp / Về nhà. Khối code ngay dưới mỗi đề mục thực hiện các yêu cầu; phần “Giải thích kết quả” hướng dẫn đọc đầu ra.

## Tuần 1 — Tuan1_Regression.pdf

Lời giải: [Notebook](../notebooks/Tuan1_Regression.ipynb)

### Phần bài tập theo tài liệu cung cấp

III. Bài tập ở lớp
Bài 1. Giả sử có một tập dữ liệu giả định với các cột Diện tích nhà (m2) và Giá bán (triệu VND).
   1. Cần xây dựng một mô hình hồi quy tuyến tính đơn giản để dự đoán Giá bán dựa trên
        Diện tích nhà.

   2. Thêm nhiều (số lượng) dữ liệu và độ nhiễu để xem mô hình hoạt động như thế nào.
   3. Thêm các biến đầu vào khác để nâng cao tính phức tạp của mô hình.

Bài 2. Dự đoán khả năng mắc bệnh dựa trên chỉ số BMI

Giả sử có một tập dữ liệu với các thông tin sau:

  - BMI: Chỉ số khối cơ thể của bệnh nhân (Body Mass Index).

  - Mắc bệnh: Nhãn mục tiêu là 1 nếu bệnh nhân mắc bệnh và 0 nếu không mắc bệnh.

Yêu cầu:

  1. - Tạo dữ liệu mẫu giả lập với đặc trưng BMI và nhãn Mắc bệnh dựa trên mối liên hệ logic
  (BMI cao có thể dẫn đến khả năng mắc bệnh cao hơn).

  2. - Sử dụng thư viện phù hợp (HD: scikit-learn) để xây dựng một mô hình hồi quy logistic.

  3. - Huấn luyện mô hình trên tập dữ liệu mẫu.

  4. - Dự đoán xác suất và nhãn mắc bệnh cho một tập dữ liệu kiểm tra.

  5. - Đánh giá hiệu quả của mô hình thông qua độ chính xác và ma trận nhầm lẫn.

  6. - Trực quan hóa dữ liệu và đường hồi quy logistic.

  Bài 3. Hãy chọn 1 bộ dữ liệu tùy ý (HD: có thể tham khảo trên các trang mạng, ví dụ như
  Kaggle) và thực hiện các bước cần thiết để có được mô hình hồi qui ứng với bộ dữ liệu đã
  chọn.
IV. Bài tập về nhà
Bài 1. Thay đổi điều kiện sinh dữ liệu, ví dụ tăng độ nhiễu để kiểm tra độ chính xác của mô
hình.
Bài 2. Đổi ngưỡng dự đoán xác suất (ví dụ 0.6, 0.7,… thay vì 0.5) và quan sát sự thay đổi
trong kết quả dự đoán.
Bài 3. Hồi quy tuyến tính với tập dữ liệu giá nhà ở
Mô tả: Sử dụng thuật toán Linear Regression để dự đoán giá nhà dựa trên một số thuộc tính.
Yêu cầu:

-   Tải tập dữ liệu Boston Housing từ sklearn.datasets (có thể tải từ kaggle).
-   Phân chia dữ liệu thành tập huấn luyện và tập kiểm tra.
-   Huấn luyện mô hình hồi quy tuyến tính trên tập huấn luyện và dự đoán trên tập kiểm
    tra.
-   Tính toán các chỉ số đánh giá: MSE (Mean Squared Error) và R² score cho tập kiểm tra.


## Tuần 2 — Tuan2_Classification_KNN_SVM.pdf

Lời giải: [Notebook](../notebooks/Tuan2_KNN_SVM.ipynb)

### Phần bài tập theo tài liệu cung cấp

III. Bài tập ở lớp
Bài 1.Thực nghiệm lại code mẫu KNN với các yêu cầu:

   1. Thực nghiệm với các giá trị K khác nhau để tìm ra giá trị K tối ưu.

   2. Chuẩn hóa dữ liệu đầu vào để tránh ảnh hưởng của các đặc trưng có đơn vị hoặc phạm
      vi khác nhau.
   3. Thực nghiệm với các đơn vị tính khoảng cách khác nhau như khoảng cách Manhattan,
      Minkowski để xem sự thay đổi trong hiệu quả của mô hình.

Bài 2. Thuật toán KNN với tập dữ liệu giá nhà

Mô tả: Sử dụng KNN (dạng hồi quy) để dự đoán giá nhà trên tập dữ liệu Boston Housing.

Yêu cầu:

   1. Tải tập dữ liệu Boston Housing.

   2. Phân chia dữ liệu thành tập huấn luyện và tập kiểm tra.

   3. Chuẩn hóa dữ liệu để các đặc trưng ở cùng một khoảng giá trị.

   4. Áp dụng KNN Regressor với các giá trị k khác nhau (ví dụ: 3, 5, 7, 9).
   5. Tính toán các chỉ số MSE (Mean Squared Error) và R² score để đánh giá hiệu quả mô
      hình cho từng giá trị của k.

Bài 3. Sử dụng thuật toán SVM xây dựng mô hình phân lớp hoa với bộ dữ liệu hoa Iris. Chú
  ý thực nghiệm với nhiều cách chia dữ liệu khác nhau, so sánh đánh giá kết quả đạt được
  của mỗi cách chia dữ liệu trên bộ dữ liệu này.

Bài 4. Thực hiện lại bài 2 với thuật toán SVM dạng hồi quy (SVR trường hợp phân lớp là
  SVC) với kernel là linear và rbf.
IV. Bài tập về nhà
Bài 1. Thực nghiệm các giá trị khác nhau kernel đánh giá hiệu suất của mô hình với SVM.

Bài 2. Tìm hiểu sử dụng GridSearchCV để tìm siêu tham số tối ưu cho mô hình SVM.
Bài 3. Dùng KNN, SVM với tập dữ liệu chữ số
Mô tả: Sử dụng lần lượt KNN, SVM để phân loại chữ số trong tập dữ liệu Digits.
Yêu cầu:
   1. Tải tập dữ liệu Digits từ sklearn.datasets.
   2. Chuẩn hóa dữ liệu và phân chia thành tập huấn luyện và tập kiểm tra.
   3. Huấn luyện lần lượt mô hình KNN, SVM (với kernel là poly và rbf).
   4. So sánh độ chính xác của hai mô hình và hiển thị ma trận nhầm lẫn (confusion matrix)
      để đánh giá hiệu quả mô hình.


## Tuần 3 — Tuan3_Classification_Naive Bayes_Decision Tree.pdf

Lời giải: [Notebook](../notebooks/Tuan3_NaiveBayes_DecisionTree.ipynb)

### Phần bài tập theo tài liệu cung cấp

II. Bài tập ở lớp
Bài 1. Thực nghiệm lại code mẫu Naïve Bayes với các yêu cầu:

   1. Thực nghiệm với các thuật toán Multinomial Naïve Bayes, Bernoulli Naïve Bayes cho
      đánh giá?

   2. Thực nghiệm lại code mẫu với các cách chia dữ liệu khác nhau, so sánh các kết quả về

       độ chính xác (Accuracy) đạt được.

Bài 2. Phân loại email spam với Naïve Bayes

Mục tiêu: Sử dụng Naïve Bayes để phân loại email thành thư rác (spam) hoặc không phải thư
  rác (not spam) dựa trên nội dung của email.

Dữ liệu: sử dụng bộ dữ liệu Spam Collection (hoặc có thể tìm bộ dữ liệu tương tự trên Kaggle),
  trong đó: Mỗi email có nhãn "spam" hoặc "ham" (not spam). Email có các từ khóa hoặc
  câu chứa thông tin quyết định email đó có phải là spam không.

Bài 3. Phân loại dữ liệu về bệnh tiểu đường với Naive Bayes

Mô tả: Sử dụng Naive Bayes để dự đoán bệnh tiểu đường trên tập dữ liệu Diabetes.

Yêu cầu:

   1. Tải tập dữ liệu Diabetes từ sklearn.datasets (có thể chọn từ nguồn khác).

   2. Phân chia dữ liệu thành tập huấn luyện và tập kiểm tra.

   3. Áp dụng Gaussian Naive Bayes để huấn luyện mô hình và đánh giá trên tập kiểm tra.

   4. Tính toán các chỉ số Accuracy, Precision, Recall, và F1-score.
Bài 4. Thực nghiệm lại code mẫu Decision Tree với các cách chia dữ liệu khác nhau, so sánh
  các kết quả về độ chính xác (Accuracy) đạt được.
III. Bài tập về nhà
Bài 1. Phân loại dữ liệu người dùng ngân hàng
Mục tiêu: Xây dựng mô hình phân loại xem một khách hàng có khả năng mở tài khoản tiết
kiệm hay không.
Dữ liệu: sử dụng bộ dữ liệu có sẵn Bank Marketing (từ Kaggle hoặc UCI).
Mô tả dữ liệu:
       -   Mỗi hàng đại diện cho một khách hàng của ngân hàng, có các đặc trưng như tuổi,
           nghề nghiệp, thu nhập, tình trạng hôn nhân, v.v.
       -   Mục tiêu đầu ra (có hoặc không) để phân loại xem khách hàng có khả năng mở
           tài khoản tiết kiệm dài hạn hay không.
Yêu cầu: Lần lượt dùng thuật toán Naïve Bayes và Decision Tree để:
   1. Xây dựng mô hình phân loại thực hiện mục tiêu của bài.
   2. So sánh độ chính xác đạt được của 2 mô hình đã xây dựng.

Bài 2. Phân loại dữ liệu chữ số với Naive Bayes và Decision tree
Mô tả: Sử dụng lần lượt Naive Bayes và Decision tree để phân loại chữ số viết tay trong tập
dữ liệu Digits.
Yêu cầu:
   1. Tải tập dữ liệu Digits từ sklearn.datasets (có thể chọn từ nguồn khác).
   2. Chuẩn hóa dữ liệu và phân chia thành tập huấn luyện và tập kiểm tra.
   3. Huấn luyện mô hình Gaussian Naive Bayes, và mô hình Decision tree để phân loại
       các chữ số viết tay.
   4. Hiển thị ma trận nhầm lẫn (Confusion Matrix) để đánh giá mô hình.


## Tuần 4 — Tuan4_Clustering.pdf

Lời giải: [Notebook](../notebooks/Tuan4_Clustering.ipynb)

### Phần bài tập theo tài liệu cung cấp

II. Bài tập ở lớp
Bài 1. Phân cụm phân cấp với dữ liệu khách hàng
   •   Giả sử có dữ liệu về khách hàng bao gồm các thuộc tính như tuổi, thu nhập hàng năm
       và điểm tín dụng.
   •   Yêu cầu:
           1. Tải dữ liệu từ file CSV (hoặc tự tạo dữ liệu mẫu).
           2. Thực hiện phân cụm phân cấp trên tập dữ liệu dựa trên các thuộc tính này.
           3. Hiển thị dendrogram của quá trình phân cụm.
           4. Chọn số cụm thích hợp dựa trên dendrogram và trực quan hóa kết quả.
Bài 2. Phân cụm phân cấp sinh viên dựa trên điểm số môn học

Mô tả: Một trường học có dữ liệu điểm số của sinh viên trong các môn học như Toán, Vật lý,
  Hóa học, Sinh học.

Yêu cầu:

   1. Phân tích phân cụm để nhóm các sinh viên có kết quả học tập tương tự.

   2. Vẽ dendrogram để tìm số lượng nhóm sinh viên.

   3. Phân cụm sinh viên dựa trên dendrogram và hiển thị các nhóm.
Bài 3. Phân cụm phân cấp các thành phố dựa trên các chỉ số kinh tế - xã hội
Mô tả : Dữ liệu về các thành phố bao gồm các chỉ số như GDP bình quân đầu người, mức
sống, tỷ lệ thất nghiệp và mức độ phát triển giáo dục.
Yêu cầu:
   1. Phân cụm các thành phố để nhóm các thành phố có đặc điểm kinh tế - xã hội tương
      tự nhau.
   2. Vẽ dendrogram và xác định số cụm thích hợp.
   3. Hiển thị các thành phố thuộc cùng một cụm.
Bài 4. Phân cụm khách hàng dựa trên độ tuổi và chi tiêu với thuật toán K-Mean

Mô tả: giả sử có một tập dữ liệu khách hàng gồm các thông tin về độ tuổi và số tiền chi tiêu.

Yêu cầu:

   1. Thực hiện phân cụm K-Means để nhóm các khách hàng thành các cụm dựa trên độ

       tuổi và chi tiêu.

   2. Vẽ biểu đồ phân tán (scatter plot) để hiển thị các cụm.

   3. Thực hiện các giá trị k khác nhau để tìm ra số cụm phù hợp, và sử dụng phương pháp
       Elbow để chọn số cụm tối ưu.

Bài 5. Phân cụm các sản phẩm dựa trên phản hồi của khách hàng với thuật toán K-Mean

Mô tả bài tập: giả sử có dữ liệu về phản hồi của khách hàng đối với các sản phẩm, bao gồm
  điểm đánh giá (rating) về chất lượng, giá cả, mẫu mã, độ bền.

Yêu cầu:

   1. Phân cụm các sản phẩm dựa trên phản hồi của khách hàng.

   2. Đưa ra nhận xét về các cụm, ví dụ: nhóm sản phẩm nào có chất lượng tốt, nhóm nào
       có giá cao nhưng chất lượng kém.

   3. Đề xuất cải tiến cho từng cụm sản phẩm.
III. Bài tập về nhà
Bài 1. Phân cụm khách hàng cho chiến lược tiếp thị
Mô tả: Một doanh nghiệp có dữ liệu khách hàng với các thuộc tính như số lần mua hàng trong
tháng, số tiền chi tiêu trung bình mỗi giao dịch, và loại sản phẩm yêu thích.
Yêu cầu:
   1. Thực hiện phân cụm khách hàng dựa trên các thuộc tính này để hỗ trợ chiến lược tiếp
       thị.
   2. Xây dựng dendrogram và chọn số cụm phù hợp.
   3. Phân tích các cụm để tìm ra những nhóm khách hàng có hành vi mua sắm tương đồng.
Bài 2. Phân cụm văn bản với phân cụm phân cấp
Mô tả: giả sử có một tập dữ liệu gồm nhiều đoạn văn bản hoặc tài liệu (ví dụ: các bài báo).
Yêu cầu:
   1. Sử dụng kỹ thuật nhúng văn bản như TF-IDF hoặc Word2Vec để chuyển các đoạn
       văn bản thành vector số.
   2. Thực hiện phân cụm phân cấp trên các vector này.
   3. Hiển thị dendrogram của các cụm văn bản.
   4. Tạo ra các nhóm văn bản dựa trên dendrogram.
Bài 3. Phân cụm phân cấp trên dữ liệu hình ảnh

Mô tả: giả sử có một tập hợp hình ảnh và mỗi hình ảnh có thể được biểu diễn dưới dạng các
đặc trưng số (ví dụ: trung bình màu, độ sắc nét, v.v.).
Yêu cầu:
   1. Chuyển mỗi hình ảnh thành vector đặc trưng.
   2. Sử dụng phân cụm phân cấp để nhóm các hình ảnh có đặc trưng tương tự.
   3. Hiển thị dendrogram và chọn số cụm phù hợp để phân nhóm hình ảnh.
   4. Lưu lại kết quả phân cụm cho từng hình ảnh.
Bài 4. Phân cụm dữ liệu iris
Mô tả: Sử dụng tập dữ liệu Iris (trong thư viện sklearn hoặc trên kaggle) với các thuộc tính
như độ dài cánh hoa, độ rộng cánh hoa, độ dài đài hoa, độ rộng đài hoa.
Yêu cầu:
   1. Áp dụng K-Means để phân cụm các hoa thành các loại khác nhau.
   2. So sánh kết quả phân cụm với nhãn loài thực tế để đánh giá độ chính xác.
   3. Trực quan hóa kết quả phân cụm và nhãn thực tế.


## Tuần 5 — Tuan5_Reduce Dimension Data.pdf

Lời giải: [Notebook](../notebooks/Tuan5_PCA_LDA.ipynb)

### Phần bài tập theo tài liệu cung cấp

III. Bài tập ở lớp

Bài 1. Sử dụng PCA để xác định số lượng thành phần chính cần thiết

Mô tả: Thực hiện PCA trên tập dữ liệu Wine và xác định số lượng thành phần chính cần thiết

  để giữ lại ít nhất 95% phương sai của dữ liệu.

Yêu cầu:

   1. Tải tập dữ liệu Wine từ sklearn.datasets.

   2. Chuẩn hóa dữ liệu trước khi thực hiện PCA.

   3. Tính toán tỷ lệ phương sai giữ lại (explained variance ratio) cho từng thành phần chính.

   4. Vẽ biểu đồ Scree Plot và tích lũy phương sai để xác định số lượng thành phần chính
      cần thiết để giữ lại ít nhất 95% phương sai.

Bài 2. Giảm chiều dữ liệu với PCA

Mô tả: Sử dụng tập dữ liệu Iris để giảm số chiều từ 4 xuống còn 2 và 3, sau đó trực quan hóa
  dữ liệu trong không gian mới.

Yêu cầu:

   1. Sử dụng PCA để giảm số chiều xuống còn 2 và 3.

   2. Trực quan hóa dữ liệu sau khi giảm chiều trong không gian 2 chiều và 3 chiều.

   3. So sánh tỷ lệ phương sai giữ lại giữa PCA 2D và PCA 3D.

Bài 3. Xác định số thành phần chính cần thiết với thuật toán LDA trên tập dữ liệu Wine.

Mô tả: Sử dụng LDA để xác định số thành phần cần thiết để tối ưu hóa phân biệt các lớp trên
  tập dữ liệu Wine.

Yêu cầu:

   1. Tải tập dữ liệu Wine từ sklearn.datasets.

   2. Chuẩn hóa dữ liệu trước khi áp dụng LDA.

   3. Áp dụng LDA và giảm số chiều từ 13 xuống số chiều tối thiểu cần thiết để phân biệt
      tốt nhất các lớp.

   4. Tính toán và hiển thị tỷ lệ phương sai giữ lại của các thành phần chính trong không
      gian mới.
IV. Bài tập về nhà
Bài 1. Kết hợp PCA và K-means để phân cụm dữ liệu

Mô tả: Sử dụng PCA để giảm chiều dữ liệu trước khi áp dụng thuật toán phân cụm K-means
trên tập dữ liệu Digits.


Yêu cầu:
   1. Tải tập dữ liệu Digits từ sklearn.datasets.
   2. Sử dụng PCA để giảm chiều dữ liệu xuống còn 2 và trực quan hóa các cụm.
   3. Sử dụng K-means để phân cụm dữ liệu sau khi giảm chiều.
   4. So sánh kết quả phân cụm với nhãn thực tế của dữ liệu Digits và hiển thị độ chính xác.


Bài 2. Thuật toán LDA để cải thiện phân loại đa lớp với Logistic Regression
Mô tả: Sử dụng LDA để giảm số chiều của tập dữ liệu Digits và áp dụng Logistic Regression
để phân loại các chữ số.
Yêu cầu:
   1. Tải tập dữ liệu Digits từ sklearn.datasets.
   2. Áp dụng LDA để giảm chiều dữ liệu xuống còn 9 thành phần.
   3. Huấn luyện một mô hình Logistic Regression trên dữ liệu đã giảm chiều và kiểm tra
       độ chính xác của mô hình.
   4. So sánh độ chính xác của mô hình với dữ liệu gốc (trước khi giảm chiều) và với dữ
       liệu sau khi giảm chiều bằng LDA.


## Tuần 6 — Tuan6_Reinforcement Learning.pdf

Lời giải: [Notebook](../notebooks/Tuan6_ReinforcementLearning.ipynb)

### Phần bài tập theo tài liệu cung cấp

II. Bài tập ở lớp

Bài 1. Tối ưu lộ trình cho xe giao hàng

Một công ty giao hàng có một chiếc xe đi qua một tuyến đường với nhiều địa điểm khác nhau.
Công ty muốn tối ưu hóa lộ trình để giảm thời gian di chuyển và chi phí nhiên liệu. Trên
đường, xe có thể gặp các tình huống giao thông khác nhau (tắc đường, đường thông thoáng,
v.v.), ảnh hưởng đến tốc độ và chi phí nhiên liệu.

Thông tin bài toán:

       Trạng thái: Vị trí hiện tại của xe trên tuyến đường.

       Hành động: Lựa chọn lộ trình từ một điểm đến một điểm khác.

       Xác suất chuyển trạng thái: Xác suất tắc đường ảnh hưởng đến việc chuyển từ vị trí
  này sang vị trí khác.

       Phần thưởng: Số tiền tiết kiệm được khi tối ưu hóa lộ trình di chuyển.

Yêu cầu bài toán:

   1. Mô hình hóa bài toán dưới dạng MDP.

   2. Sử dụng Value Iteration để tìm lộ trình tối ưu.

   3. Mã Python mô phỏng các trạng thái và lộ trình của xe dựa trên chính sách tối ưu tìm
       được.

Bài 2. Quản Lý Hàng Tồn Kho

Một cửa hàng cần quyết định hàng tuần về số lượng hàng cần đặt để tối ưu hóa lợi nhuận và
giảm chi phí lưu kho. Nhu cầu mỗi tuần là ngẫu nhiên, và cửa hàng chỉ có sức chứa giới hạn

cho số lượng hàng tồn kho.

Thông tin bài toán:

      Các trạng thái: Số lượng hàng tồn kho vào đầu mỗi tuần.

      Các hành động: Số lượng hàng sẽ đặt hàng thêm.

      Xác suất chuyển trạng thái: Dựa trên lượng hàng bán ra trong tuần.

      Phần thưởng: Lợi nhuận từ hàng bán ra trừ chi phí đặt hàng và lưu kho.

Yêu cầu bài toán:

   1. Mô hình hóa bài toán này dưới dạng MDP với phần thưởng và xác suất chuyển trạng
      thái.

   2. Sử dụng thuật toán Value Iteration hoặc Policy Iteration để tìm ra chính sách tối ưu về
      số lượng hàng đặt mỗi tuần.

   3. Viết mã Python mô phỏng bài toán.

Bài 3. Tối Ưu Hóa Chiến Lược Quảng Cáo

Một công ty muốn tối ưu hóa chi phí quảng cáo để đạt doanh thu tối đa. Mỗi ngày, công ty
có thể chọn các chiến lược quảng cáo: Thấp, Trung bình, Cao. Số lượng khách hàng đạt được
phụ thuộc vào chiến lược quảng cáo và thay đổi ngẫu nhiên.

Yêu cầu:

   1. Xây dựng mô hình Q-Learning với các trạng thái là lượng khách hàng hiện tại và các
      hành động là các chiến lược quảng cáo (thấp, trung bình, cao).

   2. Sử dụng thuật toán Q-Learning để tối ưu hóa quyết định chọn chiến lược quảng cáo
      hàng ngày.

   3. Viết mã Python mô phỏng Q-Learning cho bài toán này.

Bài 4. Thực hiện lại bài 1 và 2 với Q_Learning.
III. Bài tập về nhà
Bài 1. Điều hướng Robot trong Mê Cung

Một robot đang ở trong một mê cung hình chữ nhật có kích thước 5x5. Robot muốn tìm cách
đi từ ô bắt đầu (0, 0) đến ô đích (4, 4), trong khi tránh các ô có vật cản. Mỗi bước đi từ một ô
sẽ có xác suất 0.1 là robot trượt sang ô liền kề theo một hướng ngẫu nhiên.
Yêu cầu:
   1. Mô hình hóa mê cung như một MDP với các thành phần trạng thái, hành động, xác
         suất chuyển trạng thái và phần thưởng.
   2. Sử dụng thuật toán Value Iteration để tìm ra chính sách di chuyển tối ưu.
   3. Thực hiện một đoạn mã Python để mô phỏng việc đi qua mê cung theo chính sách tìm
         được.
Gợi ý:
         Hành động: Các bước di chuyển (trên, dưới, trái, phải).
         Phần thưởng: +10 khi đến ô đích, -1 cho mỗi bước đi, và -10 nếu rơi vào ô có vật cản.
Bài 2. Lập Kế Hoạch Sản Xuất Tối Ưu
Một công ty sản xuất muốn lập kế hoạch sản xuất trong 3 tháng tới để tối đa hóa lợi nhuận.
Nhu cầu thị trường biến động ngẫu nhiên mỗi tháng, và công ty phải quyết định mỗi tháng có
sản xuất bao nhiêu sản phẩm dựa trên mức tồn kho hiện có.
Thông tin bài toán:
         Các trạng thái: Số lượng sản phẩm tồn kho ở đầu mỗi tháng.
         Các hành động: Số lượng sản phẩm sản xuất trong tháng.
         Xác suất chuyển trạng thái: Phụ thuộc vào nhu cầu thị trường mỗi tháng (có thể chọn
các mức như cao, trung bình và thấp).
         Phần thưởng: Tương ứng với doanh thu bán sản phẩm và chi phí sản xuất, chi phí lưu
kho.
Yêu cầu:
   1. Mô hình hóa bài toán này bằng MDP.
   2. Sử dụng Policy Iteration để tìm chính sách tối ưu về số lượng sản phẩm cần sản xuất
         mỗi tháng.
   3. Viết đoạn mã Python để tính toán và đánh giá chính sách tối ưu.
Bài 3. Thực hiện lại bài 1 và 2 với Q_Learning.


