# P3. Sách, khóa học và nguồn dữ liệu

*Tra ngày 26/12/2026. Repo này không nhận tiền giới thiệu từ ai, và không có link nào là link hoa hồng. Danh sách ngắn có chủ ý: đọc xong hai cuốn thì tốt hơn lưu hai mươi cuốn.*

## 1. Sách

**Cho người mới:**

| Sách | Đọc vì | Đọc lúc nào |
|---|---|---|
| Morgan Housel, *The Psychology of Money*, 2020 | Nói về hành vi, chương ngắn, gần như không có số | Sau phần A |
| Burton Malkiel, *A Random Walk Down Wall Street*, bản đầu 1973 | Vì sao khó thắng thị trường, kể cả với chuyên gia | Sau phần B |
| Peter Bernstein, *Against the Gods*, 1996 | Lịch sử của xác suất và rủi ro. Dân data đọc rất thích | Lúc nào cũng được |

**Đi sâu hơn:**

| Sách | Đọc vì | Hợp với bài |
|---|---|---|
| Benjamin Graham, *The Intelligent Investor*, bản đầu 1949 | Gốc của cách nghĩ "giá và giá trị là hai thứ" | D2, D3 |
| Bodie, Kane, Marcus, *Investments* | Giáo trình đại học đầy đủ, có bài tập | A5, D6, G7 |
| Howard Schilit, *Financial Shenanigans* | Các kiểu làm đẹp báo cáo tài chính, qua các vụ thật ở Mỹ | D1, D3 |
| Daniel Kahneman, *Thinking, Fast and Slow*, 2011 | Các lỗi suy nghĩ ở bài E1. Có vài thí nghiệm trong sách về sau không lặp lại được, nên đọc với sự nghi ngờ vừa đủ | E1 |

**Cho phần bài toán data:**

| Sách | Đọc vì | Hợp với bài |
|---|---|---|
| Hyndman, Athanasopoulos, [*Forecasting: Principles and Practice*](https://otexts.com/fpp3/) | Dự báo chuỗi thời gian, đọc miễn phí trên mạng | G4, G5 |
| James, Witten, Hastie, Tibshirani, [*An Introduction to Statistical Learning*](https://www.statlearning.com) | Nền machine learning, tác giả cho tải miễn phí | G9, G10 |
| Naeem Siddiqi, *Intelligent Credit Scoring* | Làm scorecard trong ngân hàng, viết bởi người làm nghề | G10, H4 |
| Marcos López de Prado, *Advances in Financial Machine Learning*, 2018 | Vì sao backtest đẹp thường sai. Khó, nên đọc sau G6 và G9 | G6, G9 |
| Narayanan và đồng tác giả, [*Bitcoin and Cryptocurrency Technologies*](https://bitcoinbook.cs.princeton.edu/), 2016 | Bitcoin chạy bằng gì. Trang của sách có bản nháp miễn phí | B10, C7 |

## 2. Khóa học miễn phí

| Khóa | Nội dung | Ghi chú |
|---|---|---|
| [Financial Markets, Đại học Yale](https://oyc.yale.edu/economics/econ-252) | Bức tranh chung: cổ phiếu, trái phiếu, bảo hiểm, ngân hàng | Video cũ nhưng nền tảng không đổi. Tiếng Anh, dễ nghe |
| [Finance Theory I, MIT](https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/) | Giá trị hiện tại, trái phiếu, cổ phiếu, danh mục, có bài tập | Hợp sau phần A và D |
| [Topics in Mathematics with Applications in Finance, MIT](https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/) | Toán dùng trong tài chính, có người trong ngành tới giảng | Khó hơn hai khóa trên. Có hồi quy, chuỗi thời gian, dao động, danh mục, VaR, factor: hợp sau G4, G5, G7, G8, D6 |

## 3. Nguồn dữ liệu

| Cần gì | Lấy ở đâu | Chú ý |
|---|---|---|
| Lạm phát, GDP của Việt Nam | [Cục Thống kê](https://www.nso.gov.vn) | CPI ra đầu mỗi tháng, GDP ra đầu mỗi quý |
| Lãi suất, tỷ giá trung tâm | [Ngân hàng Nhà nước](https://sbv.gov.vn) | |
| Công bố thông tin của công ty | [HOSE](https://www.hsx.vn), [HNX](https://www.hnx.vn), hoặc trang của chính công ty | Nguồn gốc, đáng tin hơn bảng tổng hợp |
| Lãi suất, lạm phát của Mỹ | [FRED](https://fred.stlouisfed.org) | Có thư viện cho Python |
| So sánh giữa các nước | [World Bank](https://data.worldbank.org) | Tải được CSV |
| Factor của thị trường Mỹ và thế giới | [Kenneth French](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) | Dùng cho bài D6 |
| Dữ liệu chấm điểm tín dụng | [UCI, 30.000 khách ở Đài Loan](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients) | Giấy phép CC BY 4.0. Repo dùng ở G10 và H4 |
| Đề bài thật, có cách chấm điểm | [Home Credit](https://www.kaggle.com/competitions/home-credit-default-risk), [Optiver](https://www.kaggle.com/competitions/optiver-realized-volatility-prediction), [JPX](https://www.kaggle.com/competitions/jpx-tokyo-stock-exchange-prediction) trên Kaggle | Đọc bài thắng giải, và đọc cả phần bàn luận về lỗi |

**Xem được không có nghĩa là được đăng lại.** Trước khi đưa dữ liệu vào một repo công khai, đọc điều khoản của nguồn đó. Vì lý do ấy, repo này không đăng bảng giá từng ngày hay từng mã. Trong repo chỉ có script để bạn tự tải, hai file nhỏ ghi vài mốc giá, và các con số, hình vẽ đã tính ra trong bài.

## 4. Văn bản luật

| Trang | Dùng để |
|---|---|
| [Công báo Chính phủ](https://congbao.chinhphu.vn) | Bản chính thức của nghị định, thông tư |
| [vbpl.vn](https://vbpl.vn) | Xem văn bản còn hiệu lực không, đã bị sửa bởi văn bản nào |
| [Ủy ban Chứng khoán Nhà nước](https://ssc.gov.vn) | Tra công ty chứng khoán, công ty quản lý quỹ có giấy phép |

## 5. Cách chọn nguồn khác

Bốn câu hỏi, áp dụng cho cả sách, khóa học và kênh video:

1. **Người này kiếm tiền từ đâu?** Từ việc dạy, hay từ việc bạn mở tài khoản và giao dịch nhiều?
2. Họ có nói về **lần sai** của mình không?
3. Số liệu có ghi ngày và nguồn không?
4. Có hứa mức lãi không? Có thì đóng lại ([bài E2](../e-con-nguoi/02-nhan-dien-lua-dao.md)).

---

Repo này để học, không phải lời khuyên mua bán.
