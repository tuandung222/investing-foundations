# D6. Alpha, beta và factor

!!! abstract "Học xong bài này"
    - Tính được beta và alpha bằng tay, và hiểu mỗi con số trả lời câu hỏi gì.
    - Biết phần lãi nào là "nhờ thị trường", phần nào mới là "nhờ chọn".
    - Biết factor là gì, vì sao nó giống feature trong hồi quy.
    - Biết vì sao alpha đã qua gần như không báo trước alpha sắp tới.

    **Phần D:** bài 6 trong 6. **Thời gian đọc:** khoảng 17 phút. **Cần biết trước:** [bài A4](../a-nen-tang/04-rui-ro.md) và [bài D5](05-tu-chon-hay-mua-ca.md).

*Nhắc lại: bài D5 cho thấy hơn được thị trường là khó. Bài này hỏi kỹ hơn: khi ai đó lãi, làm sao biết họ giỏi, hay chỉ vì cả thị trường cùng lên?*

## 1. Một câu hay nghe

> "Quỹ này năm ngoái lãi 25%, alpha dương đó nha."

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Thị trường tăng 20%. Danh mục của bạn tăng 25%. Bạn có chọn cổ phiếu giỏi không?
    2. Lấy 20% số cổ phiếu có alpha cao nhất trong hai năm rưỡi. Hai năm rưỡi sau, nhóm này có hơn các cổ phiếu còn lại không?

## 2. Beta

*(Ví dụ giả định.)* Theo dõi một cổ phiếu trong bốn tháng, đặt cạnh thị trường:

| Tháng | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Thị trường | $+10\%$ | $-5\%$ | $+5\%$ | $-10\%$ |
| Cổ phiếu | $+12\%$ | $-6\%$ | $+6\%$ | $-12\%$ |

Tháng nào cổ phiếu cũng đi cùng chiều, và mạnh gấp **1,2 lần**. Con số 1,2 đó là **beta**.

| Beta | Thị trường giảm 10% thì cổ phiếu thường |
|---:|---|
| 1,2 | giảm khoảng 12% |
| 1 | giảm khoảng 10% |
| 0,5 | giảm khoảng 5% |
| 0 | không liên quan |

Chữ "thường" rất quan trọng. Ngoài đời không có cổ phiếu nào đi đều như bảng trên. Beta là độ dốc của đường thẳng vẽ qua một đám chấm:

![Mỗi chấm là một tháng, từ 2022 tới 2026](../assets/d6-hai-beta.svg)

*Mỗi chấm là một tháng. Cổ phiếu chỉ dùng để minh họa cho beta cao và beta thấp, không phải gợi ý mua bán.*

Trong giai đoạn này, beta của SSI là 1,8 và của VNM là 0,4. Một cách hiểu hợp lý: việc kinh doanh của công ty chứng khoán gắn với thị trường hơn việc bán sữa.

## 3. Alpha

*(Ví dụ giả định.)* Một năm, gửi tiết kiệm lãi 5%, thị trường tăng 20%. Danh mục của bạn có beta 1,4 và lãi 25%.

**Bước 1.** Ai cũng lấy được 5% mà không cần làm gì.

**Bước 2.** Thị trường cho thêm $20-5=15$ điểm phần trăm. Danh mục của bạn nhạy gấp 1,4 lần, nên phần "nhờ thị trường" là $1{,}4\times15=21$.

**Bước 3.** Vậy chỉ cần giữ beta 1,4, không cần chọn gì, đã được $5+21=26\%$.

**Bước 4.** Bạn được 25%. Phần còn lại:

$$
\text{alpha}=25\%-26\%=-1\%.
$$

Đó là đáp án cho câu đoán thứ nhất: hơn thị trường 5 điểm mà **alpha âm**. Bạn lãi nhiều hơn vì nhận nhiều rủi ro hơn, không phải vì chọn giỏi. Năm sau thị trường giảm 20% thì danh mục này rơi khoảng 30%: $5+1{,}4\times(-20-5)=-30$.

Viết gọn:

$$
\text{lãi}=\text{lãi tiết kiệm}+\beta\times(\text{lãi thị trường}-\text{lãi tiết kiệm})+\alpha .
$$

Công thức này đến từ một mô hình tên **CAPM**, đưa ra trong thập niên 1960.

## 4. Phần beta giải thích được

Beta cao chưa chắc nghĩa là cổ phiếu đi theo thị trường. Cần thêm một con số nữa là **R²**: trong mọi dao động của cổ phiếu, bao nhiêu phần được giải thích bởi thị trường. Tính trên 60 tháng từ 2022 tới 2026, giá đã cộng cổ tức:

| Mã | Beta | R² | Nghĩa là |
|---|---:|---:|---|
| SSI | 1,8 | 68% | Phần lớn dao động là do thị trường |
| VIC | 1,5 | 26% | Dao động mạnh, nhưng phần lớn vì chuyện riêng |
| HPG | 1,2 | 52% | Khoảng nửa nọ nửa kia |
| FPT | 0,7 | 23% | Chủ yếu là chuyện riêng |
| VNM | 0,4 | 13% | Gần như đi đường riêng |

[Bài A5](../a-nen-tang/05-da-dang-hoa.md) đã nói về hai loại rủi ro. R² cho biết bao nhiêu phần dao động là đi chung với thị trường, phần còn lại là rủi ro riêng. Mua nhiều mã thì phần còn lại bớt đi, phần beta thì không.

## 5. Độ bền của beta và alpha

Lấy 373 mã giao dịch đều trên HOSE từ cuối 2021, đo beta và alpha của từng mã trong 30 tháng đầu, rồi đo lại trong 30 tháng sau. Nếu con số đo được là "bản tính" của cổ phiếu thì hai lần đo phải giống nhau.

| | Tương quan giữa hai lần đo |
|---|---:|
| Beta | **0,52** |
| Alpha | **0,02** |

Beta có lặp lại, dù không hoàn hảo. Alpha thì gần như không. Nhìn cụ thể hơn, chia theo nhóm 20%:

| Nhóm, xếp bằng 30 tháng đầu | 30 tháng đầu | 30 tháng sau |
|---|---:|---:|
| Beta cao nhất, beta trung bình | 2,1 | 1,0 |
| Beta thấp nhất, beta trung bình | 0,1 | 0,3 |
| Tất cả các mã, beta trung bình | 1,0 | 0,6 |
| Alpha cao nhất, alpha mỗi tháng | $+2{,}5\%$ | $-0{,}9\%$ |
| Tất cả các mã, alpha mỗi tháng | | $-0{,}8\%$ |

Đáp án cho câu đoán thứ hai nằm ở hai dòng cuối. Nhóm từng có alpha cao nhất, về sau không hơn gì phần còn lại.

*(Alpha ở đây là hệ số chặn của đường thẳng, chưa trừ lãi tiết kiệm. Khoảng hai phần ba số mã có alpha âm ở nửa sau, vì VN-Index được vài công ty rất lớn kéo lên, nên cổ phiếu bình thường thua chỉ số.)*

Bảng còn cho thấy một thói quen của dữ liệu: các con số cực đoan **co về giữa** ở lần đo sau. Nhóm beta 2,1 chỉ còn 1,0. Nhưng beta trung bình của **mọi** mã cũng giảm từ 1,0 xuống 0,6, nên phần lớn mức giảm là do cách VN-Index vận động đã đổi. Phần còn lại là vì nhóm này được chọn đúng lúc nó cao bất thường. Vì vậy người trong nghề hay kéo beta đo được về gần 1 trước khi dùng.

**Tháng 3/2026** là một dịp để kiểm tra. VN-Index mất 10,9% trong một tháng. Nhóm beta cao, xếp từ trước đó gần hai năm, mất 8,0%. Nhóm beta thấp chỉ mất 2,2%. Thứ tự vẫn đúng, dù độ lớn không khớp với con số 2,1.

## 6. Factor

Thị trường chung không phải thứ duy nhất kéo nhiều cổ phiếu cùng lúc. Từ lâu người ta để ý thấy những **nhóm có chung đặc điểm** hay đi cùng nhau. Đặc điểm đó gọi là **factor** (nhân tố). Vài factor hay được nhắc:

| Factor | Mua nhóm nào | Câu giải thích hay gặp |
|---|---|---|
| Quy mô (*size*) | Công ty nhỏ | Nhỏ thì rủi ro hơn, nên phải trả lãi cao hơn |
| Giá trị (*value*) | Giá rẻ so với sổ sách hoặc lợi nhuận | Đang bị chê quá mức |
| Đà tăng (*momentum*) | Đã tăng mạnh trong 6 tới 12 tháng qua | Tin tốt ngấm vào giá từ từ |
| Chất lượng (*quality*) | Lãi đều, ít nợ | Người ta trả chưa đủ cho sự ổn định |

Với data scientist thì factor rất quen: đó là **feature** trong hồi quy. CAPM có một biến là thị trường. Fama và French (1993) thêm quy mô và giá trị thành ba biến. Năm 2015 họ thêm hai biến nữa về khả năng sinh lãi và mức đầu tư.

Vài con số để biết factor lớn cỡ nào, và bền cỡ nào:

- **Đà tăng.** Jegadeesh và Titman (1993), cổ phiếu Mỹ 1965 tới 1989: mua nhóm tăng mạnh nhất trong sáu tháng qua, bán khống nhóm giảm mạnh nhất, giữ sáu tháng, thì hơn khoảng **12% một năm**, chưa trừ phí. Hơn nửa phần tích lũy của năm đầu mất đi trong hai năm sau đó.
- **Sau khi công bố thì yếu đi.** McLean và Pontiff (2016) theo dõi 97 đặc điểm đã được đăng báo. Sau khi đăng, phần lãi thêm trung bình thấp hơn **58%** so với trong bài nghiên cứu.
- **Quá nhiều factor.** Harvey, Liu và Zhu (2016) đếm được **316** cái, và đề nghị nâng tiêu chuẩn kiểm định, như [bài G6](../g-bai-toan/06-backtest.md) đã nhắc.
- **Ngay cả huyền thoại.** Công ty Berkshire Hathaway của Warren Buffett, từ 1976 tới 2017, lãi hơn tín phiếu kho bạc Mỹ trung bình 18,6% một năm. Frazzini, Kabiller và Pedersen cho thấy phần lớn thành tích giải thích được bằng việc mua công ty chất lượng, ít dao động, và **vay thêm** khoảng 1,7 lần. Khi thêm hai factor đó vào hồi quy, alpha không còn khác 0 một cách rõ ràng. *(Ba tác giả làm ở một công ty bán sản phẩm đầu tư theo factor.)* Dĩ nhiên, biết điều đó **trước** bốn mươi năm, rồi giữ được kỷ luật suốt thời gian đó, vẫn là chuyện rất khó.

Ở Việt Nam đã có vài nghiên cứu. Vo và Truong (2018) thấy có đà tăng trên HOSE giai đoạn 2007 tới 2015. Nghiên cứu còn ít, dữ liệu ngắn, và phần lớn cách làm cần bán khống, thứ mà nhà đầu tư cá nhân ở Việt Nam chưa làm được với cổ phiếu.

## 7. Đọc câu "alpha dương"

Khi nghe "quỹ này có alpha", hỏi:

1. **So với cái gì?** So với VN-Index, hay so với một rổ công ty nhỏ? Đổi thước đo là alpha đổi theo, như 30 quỹ ở [bài B6](../b-cac-kenh/06-quy-mo-etf.md).
2. **Trong bao lâu?** Một năm thì quá ngắn để phân biệt giỏi với may.
3. **Đã trừ phí chưa?**
4. **Có đang nhận một factor không?** Quỹ chỉ mua công ty nhỏ trong năm công ty nhỏ tăng mạnh thì phần hơn đó là của factor. Có thể mua rẻ hơn bằng một quỹ chỉ số công ty nhỏ, nếu thị trường có bán.

## 8. Pháp lý ở Việt Nam

Bài này là kiến thức để đọc báo cáo quỹ. Quỹ đại chúng phải công bố báo cáo định kỳ theo quy định của pháp luật chứng khoán. Ai dùng câu "alpha 3% mỗi tháng" để kêu gọi bạn chuyển tiền vào tài khoản cá nhân thì đó là dấu hiệu lừa đảo, xem bài E2.

## 9. Liên hệ với data science

- **Đây là hồi quy tuyến tính một biến.** Beta là hệ số góc, alpha là hệ số chặn, R² là R². Thêm factor là thêm biến vào hồi quy.
- **Alpha là phần dư trung bình.** Thêm feature giải thích được nhiều hơn thì phần dư nhỏ đi. Nhiều "alpha" ngày xưa giờ được gọi tên thành factor.
- **Co về giữa** (*shrinkage*). Kéo beta đo được về gần 1 chính là ý tưởng của ridge regression: dữ liệu ít và nhiễu thì đừng tin hết vào ước lượng.
- **Hệ số đo trên quá khứ có thể đổi.** Mẫu 60 tháng cho sai số chuẩn rất lớn, và bản thân cổ phiếu cũng thay đổi.

## 10. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Beta là độ nhạy với thị trường. Beta 1,2 thì thị trường giảm 10%, cổ phiếu thường giảm khoảng 12%.
    2. Alpha là phần còn lại sau khi trừ công của thị trường. Lãi cao trong năm thị trường tốt chưa phải là alpha.
    3. Beta đo được còn lặp lại phần nào. Alpha đo được thì gần như không.

**Một câu để góp chuyện:** "Lãi 25% trong năm thị trường tăng 20% mà beta 1,4 thì alpha âm rồi."

## 11. Tự kiểm tra

**Câu 1.** Gửi tiết kiệm 5%, thị trường tăng 10%, danh mục có beta 0,6 lãi 9%. Alpha bằng bao nhiêu?

??? proof "Đáp án"
    Phần không cần chọn: $5+0{,}6\times(10-5)=8\%$. Alpha $=9-8=+1\%$. Danh mục này lãi ít hơn thị trường mà alpha vẫn dương, vì nó nhận ít rủi ro hơn.

**Câu 2.** Cổ phiếu X có beta 1,5 nhưng R² chỉ 5%. Thị trường giảm 10% trong tháng tới. Bạn có chắc X giảm khoảng 15% không?

??? proof "Đáp án"
    Không. R² 5% nghĩa là 95% dao động của X đến từ chuyện khác. Con số 15% chỉ là mức trung bình qua rất nhiều lần, còn trong một tháng cụ thể thì chuyện riêng của X lấn át.

**Câu 3.** Một người chọn 10 cổ phiếu, hai năm liền hơn VN-Index. Theo mục 5, điều đó nói gì về năm thứ ba?

??? proof "Đáp án"
    Nói rất ít. Trên HOSE từ 2022 tới 2026, alpha của nửa trước gần như không liên quan tới nửa sau (tương quan 0,02).

## 12. Phần thêm cho ai muốn chạy code

Đoạn này không cần tải dữ liệu. Nó tạo ra 200 cổ phiếu **không có alpha thật**, rồi xem alpha đo được trông ra sao.

```python
import numpy as np

rng = np.random.default_rng(0)
thi_truong = rng.normal(0.5, 6, 60)  # 60 tháng, phần trăm
beta_that = rng.uniform(0.3, 1.8, 200)
co_phieu = beta_that[:, None] * thi_truong + rng.normal(0, 10, (200, 60))


def do(thang):
    he_so = np.polyfit(thi_truong[thang], co_phieu[:, thang].T, 1)
    return he_so[0], he_so[1]  # beta, alpha


beta_1, alpha_1 = do(slice(0, 30))
beta_2, alpha_2 = do(slice(30, 60))
print("alpha đo được, cao nhất:", round(alpha_1.max(), 1), "% một tháng, dù alpha thật bằng 0")
print("beta lặp lại:", round(np.corrcoef(beta_1, beta_2)[0, 1], 2))
print("alpha lặp lại:", round(np.corrcoef(alpha_1, alpha_2)[0, 1], 2))
```

Trong thế giới giả lập này, không ai có tài. Vậy mà vẫn có cổ phiếu "alpha hơn 4% mỗi tháng". Con số cao nhất trong một danh sách dài luôn trông như thế.

---

Hết phần D. Tiếp theo: [Bài E1. Những lỗi tâm lý hay gặp](../e-con-nguoi/01-tam-ly.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
