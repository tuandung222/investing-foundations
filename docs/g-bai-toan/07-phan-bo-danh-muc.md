# G7. Phân bổ danh mục

!!! abstract "Học xong bài này"
    - Hiểu bài toán "chia tiền vào nhiều cổ phiếu" được viết thành phép tối ưu ra sao.
    - Thấy vì sao danh mục tối ưu trên giấy thường thua cách chia đều.
    - Biết vài cách làm cho kết quả bớt bị nhiễu điều khiển.

    **Phần G:** bài 7 trong 15. **Thời gian đọc:** khoảng 15 phút. **Cần biết trước:** [bài A5](../a-nen-tang/05-da-dang-hoa.md) và [bài G6](06-backtest.md).

*Nhắc lại: A5 cho thấy chia tiền vào nhiều mã thì dao động giảm. Bài này hỏi tiếp: chia đều, hay có tỷ lệ nào tốt hơn?*

## 1. Một câu hay nghe

> "Mình chạy tối ưu rồi, danh mục này Sharpe 1,5. Dồn một nửa vào đúng một mã là đẹp nhất."

**Sharpe** ở [bài G6](06-backtest.md) là lãi trừ lãi tiết kiệm, rồi chia cho độ dao động. Bài này bỏ qua phần trừ cho gọn, nên các con số cao hơn một chút.

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Có 20 cổ phiếu **giống hệt nhau** về bản chất. Đưa 60 tháng dữ liệu cho máy tối ưu. Nó sẽ chia đều, hay dồn vào vài mã?
    2. Danh mục có Sharpe 1,5 trên dữ liệu đã dùng để tính. Hai năm rưỡi sau đó, Sharpe thật là bao nhiêu?

## 2. Hai cổ phiếu

*(Ví dụ giả định.)* X và Y đều dao động 10% một tháng và không liên quan gì tới nhau. Bỏ $w$ phần tiền vào X, phần còn lại vào Y. Độ dao động của cả danh mục là:

| Tỷ lệ X : Y | Cách tính | Dao động |
|---|---|---:|
| 100 : 0 | | 10% |
| 80 : 20 | $\sqrt{8^2+2^2}$ | 8,2% |
| 50 : 50 | $\sqrt{5^2+5^2}$ | **7,1%** |

Chia đôi cho dao động thấp nhất. Bây giờ thêm thông tin: X lãi trung bình 2% một tháng, Y lãi 1%. Lúc này nên nghiêng về X, nhưng không bỏ hẳn Y, vì Y giúp giảm dao động.

Với 20 cổ phiếu thì không nhẩm được, nhưng câu hỏi vẫn vậy: **chọn tỷ lệ sao cho lãi trung bình chia cho dao động là lớn nhất**. Cách viết này do Harry Markowitz đưa ra năm 1952, thường gọi là *mean-variance*. Máy tính giải trong chưa tới một phần nghìn giây.

Đầu vào cần có:

- **20** con số lãi trung bình.
- **210** con số về dao động và tương quan: 20 độ dao động, cộng với $20\times19:2=190$ cặp.

Tất cả đều phải **ước lượng từ dữ liệu quá khứ**. Rắc rối bắt đầu từ đây.

## 3. Thử trong thế giới biết trước sự thật

Repo tạo ra 20 cổ phiếu giả lập **giống hệt nhau**: lãi trung bình 0,8% một tháng, dao động 9%, tương quan 0,3. Vì chúng giống nhau, cách chia tốt nhất chắc chắn là chia đều. Đưa cho máy tối ưu 60 tháng dữ liệu rồi xem nó chọn gì. Làm 500 lần:

| | Trung bình 500 lần |
|---|---:|
| Số mã máy chọn | khoảng 5 trên 20 |
| Tỷ lệ dồn vào mã nặng nhất | 42% |
| Sharpe máy **tưởng** là có | **1,33** |
| Sharpe **thật** của danh mục đó | 0,43 |
| Sharpe thật nếu chỉ cần chia đều | **0,53** |

Đáp án cho câu đoán thứ nhất: nó dồn vào vài mã. Trong 60 tháng, thể nào cũng có vài cổ phiếu **tình cờ** lãi cao hơn. Máy tưởng đó là bản chất, và dồn tiền vào đúng những chỗ bị ước lượng quá cao.

Một bài viết năm 1989 của Richard Michaud mô tả đúng chuyện này: tối ưu mean-variance có xu hướng **phóng đại sai số của đầu vào**.

## 4. Thử trên HOSE

Bốc ngẫu nhiên 20 mã trong 373 mã giao dịch đều. Tính tỷ lệ trên 30 tháng đầu (tháng 1/2022 tới tháng 6/2024), rồi giữ tỷ lệ đó cho 30 tháng sau. Làm 1.000 lần, lấy kết quả ở giữa:

| Cách chia | Lãi 30 tháng sau | Dao động một tháng |
|---|---:|---:|
| Tối ưu Sharpe | $-5\%$ | 3,8% |
| Dao động thấp nhất | $+1\%$ | 3,5% |
| Chia đều | $-10\%$ | 4,1% |

Và đây là lời hứa so với thực tế của cách tối ưu Sharpe:

| | Sharpe |
|---|---:|
| Trên 30 tháng đã dùng để tính | **1,5** |
| Trong 30 tháng sau | **−0,1** |

Đáp án cho câu đoán thứ hai: từ 1,5 thành âm.

Để ý là lần này chia đều lại **thua**. Danh mục tối ưu hơn chia đều trong 58% số lần. Nhưng cả 1.000 lần đều nằm trong **cùng 30 tháng đó**, nên đây chỉ là bằng chứng từ một giai đoạn, không phải 1.000 bằng chứng. Lý do không phải vì máy đoán được lãi. Nó tránh các mã giật mạnh, mà giai đoạn này các mã giật mạnh lại rơi nhiều hơn, như [bài D6](../d-dat-hay-re/06-alpha-beta-factor.md) đã thấy ở nhóm beta cao. Một giai đoạn khác có thể cho kết quả ngược lại.

Bài học chắc chắn hơn cả ở hai bảng là: **con số Sharpe trên giấy không đáng tin**, dù cách chia đó về sau có tốt hay không.

*(Hai chỗ bảng này đẹp hơn thực tế: 373 mã được lọc vì giao dịch đều trong cả 60 tháng, tức có nhìn trước, và chưa trừ phí chỉnh lại tỷ lệ mỗi tháng.)*

## 5. Bằng chứng từ nghiên cứu

DeMiguel, Garlappi và Uppal so **14 cách tối ưu** với cách chia đều, trên bảy bộ dữ liệu. Không cách nào hơn chia đều một cách ổn định, xét theo dữ liệu chưa dùng để tính. Họ ước tính với 25 tài sản, theo số liệu cổ phiếu Mỹ, cần khoảng **3.000 tháng** dữ liệu, tức 250 năm, thì cách tối ưu cơ bản mới hơn được chia đều.

Vì sao cần nhiều vậy? Thử tính: một cổ phiếu dao động 9% một tháng, sau 60 tháng thì sai số của lãi trung bình khoảng $9\%:\sqrt{60}\approx1{,}2\%$. Con số cần đo là 0,8%. Sai số còn lớn hơn chính nó.

## 6. Cách làm cho đỡ nhiễu

| Cách | Ý tưởng | Quen thuộc với bạn dưới tên |
|---|---|---|
| Bỏ hẳn lãi trung bình | Chỉ dùng dao động và tương quan, vốn đo chắc hơn. Đó là cách "dao động thấp nhất" | Bỏ feature quá nhiễu |
| Kéo ước lượng về giữa | Mã nào lãi cao bất thường thì hạ xuống, thấp bất thường thì nâng lên | Shrinkage, ridge |
| Giới hạn tỷ lệ mỗi mã | Không mã nào quá 10% | Ràng buộc, regularization |
| Tối ưu trên nhiều mẫu rồi lấy trung bình | Lấy mẫu lại dữ liệu, tối ưu từng lần | Bagging |
| Chia đều | Không ước lượng gì | Baseline mạnh |

Khi trình bày một danh mục tối ưu, luôn đặt chia đều cạnh nó. Không hơn được chia đều thì không có gì để khoe.

**Phí cũng là một phần của bài toán.** Tỷ lệ tối ưu đổi mỗi tháng, mà mỗi lần đổi mất khoảng 0,4% trên phần tiền phải mua bán lại. Vì vậy người ta thường thêm một hình phạt cho việc thay đổi tỷ lệ.

## 7. Năm câu hỏi cho bài toán này

| Câu hỏi | Trả lời |
|---|---|
| Ai cần? | Công ty quản lý quỹ, bảo hiểm, ngân hàng, app tư vấn phân bổ tài sản |
| Dữ liệu gì? | Lợi suất đã điều chỉnh, tính cả cổ tức. Nhiều mã, ít tháng |
| Nhãn là gì? | Không có nhãn. Đây là bài toán ra quyết định dựa trên ước lượng |
| Đo bằng gì? | Sharpe, dao động, mức giảm sâu nhất, tỷ lệ mua bán lại, trên dữ liệu **chưa dùng để tính**, đã trừ phí |
| Hay sai ở đâu? | Báo cáo Sharpe trên chính dữ liệu đã tối ưu. Quên so với chia đều |

**Pháp lý:** làm công cụ phân bổ cho chính mình thì được. Đưa ra tỷ lệ mua cụ thể cho khách hàng là tư vấn đầu tư chứng khoán, cần giấy phép, xem [bài G1](01-ban-do.md).

## 8. Liên hệ với data science

- **Optimizer tìm chỗ model sai nhiều nhất.** Bất kỳ khi nào bạn dự đoán trước rồi tối ưu trên dự đoán đó, kết quả sẽ nghiêng về các ước lượng lạc quan. Chọn chiến dịch có tỷ lệ chuyển đổi dự đoán cao nhất cũng gặp đúng chuyện này, tên là *winner's curse*.
- **Sharpe 1,33 trên giấy và 0,43 ngoài đời** là khoảng cách giữa train và test.
- **Ma trận tương quan của 404 mã có hơn 81 nghìn số, mà chỉ có 60 tháng.** Số tham số lớn hơn số quan sát nhiều lần, nên phải kéo về một cấu trúc đơn giản hơn.

## 9. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Tối ưu danh mục là chọn tỷ lệ để lãi trên mỗi đơn vị dao động là lớn nhất.
    2. Đầu vào đo từ quá khứ rất nhiễu, và máy tối ưu dồn tiền vào đúng chỗ nhiễu nhất.
    3. Chia đều là baseline mạnh. Luôn so với nó, trên dữ liệu mới.

**Một câu để góp chuyện:** "Sharpe 1,5 đó là trên dữ liệu đã tối ưu hả? Thử trên HOSE thì hai năm rưỡi sau Sharpe thật ở giữa là âm."

## 10. Tự kiểm tra

**Câu 1.** Danh mục có 30 cổ phiếu. Cần ước lượng bao nhiêu cặp tương quan?

??? proof "Đáp án"
    $30\times29:2=435$ cặp.

**Câu 2.** Cổ phiếu dao động 8% một tháng, có 36 tháng dữ liệu. Sai số của lãi trung bình một tháng khoảng bao nhiêu? Dữ liệu cho thấy nó lãi trung bình 1% một tháng. Có chắc nó tốt hơn gửi tiết kiệm không?

??? proof "Đáp án"
    $8\%:\sqrt{36}\approx1{,}3\%$. Tiết kiệm khoảng 0,5% một tháng, nên cổ phiếu này chỉ hơn 0,5 điểm, chưa bằng nửa sai số. Chưa kết luận được gì.

**Câu 3.** Vì sao cách "dao động thấp nhất" thường ổn định hơn cách "Sharpe cao nhất"?

??? proof "Đáp án"
    Vì nó không cần lãi trung bình, là thứ khó đo nhất. Dao động và tương quan đo từ cùng số tháng dữ liệu thì chắc hơn nhiều.

## 11. Phần thêm cho ai muốn chạy code

```python
import numpy as np
from scipy.optimize import nnls


def toi_uu(lai, hiep_phuong_sai):
    goc = np.linalg.cholesky(hiep_phuong_sai)
    w, _ = nnls(goc.T, np.linalg.solve(goc, lai))  # tỷ lệ không âm
    return w / w.sum()


rng = np.random.default_rng(1)
lai_that = np.full(20, 0.8)
cov_that = 81 * (0.3 + 0.7 * np.eye(20))  # dao động 9%, tương quan 0,3
x = rng.multivariate_normal(lai_that, cov_that, 60, method="cholesky")
w = toi_uu(x.mean(0), np.cov(x.T))


def sharpe(w, lai, cov):
    return w @ lai / np.sqrt(w @ cov @ w) * 12**0.5


print("mã nặng nhất:", f"{w.max():.0%}", " số mã:", (w > 0.01).sum())
print("trên giấy:", round(sharpe(w, x.mean(0), np.cov(x.T)), 2))
print("sự thật:  ", round(sharpe(w, lai_that, cov_that), 2))
print("chia đều: ", round(sharpe(np.full(20, 0.05), lai_that, cov_that), 2))
```

Đổi `60` tháng thành `600`, rồi `6000`. Mất bao lâu thì danh mục tối ưu mới gần bằng chia đều?

---

Tiếp theo: [Bài G8. Đo rủi ro](08-do-rui-ro.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
