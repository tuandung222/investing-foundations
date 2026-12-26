# C4. Margin và bán khống

!!! abstract "Học xong bài này"
    - Tính được giá giảm tới đâu thì bị gọi nộp thêm tiền, tới đâu thì bị bán.
    - Hiểu vì sao có người mất hết vốn mà **vẫn còn nợ**.
    - Hiểu bán khống là gì, và vì sao ở Việt Nam chưa làm được với cổ phiếu.

    **Thời gian đọc:** khoảng 15 phút. **Cần biết trước:** [bài B4](../b-cac-kenh/04-co-phieu.md), [bài C1](01-mua-mot-co-phieu.md).

*Nhắc lại: margin là vay tiền công ty chứng khoán để mua cổ phiếu. Bài B4 đã tính: có 100, vay thêm 100, giá giảm 20% thì mất 40% vốn. Bài này đi tiếp: chuyện gì xảy ra ở giữa đường.*

## 1. Một câu hay nghe

> "Con này chắc lắm, mình full margin rồi. Có giảm thì gồng, chưa bán là chưa lỗ."

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Bạn có 100 triệu, vay thêm 100 triệu, mua hết. Giá giảm 30%. Bạn có "gồng" tiếp được không?
    2. Vay margin mà thua thì mất nhiều nhất là hết số vốn của mình, đúng không?

## 2. Lãi lỗ khi vay bằng số vốn

*(Ví dụ giả định.)* Bạn có 100 triệu, vay thêm 100 triệu, mua số cổ phiếu trị giá 200 triệu đồng. Món nợ đứng yên. Chỉ có giá là chạy:

| Giá giảm | Cổ phiếu còn | Trừ nợ, bạn còn | Bạn mất |
|---:|---:|---:|---:|
| 10% | 180 | 80 | 20% |
| 20% | 160 | 60 | 40% |
| **30%** | 140 | **40** | **60%** |
| 40% | 120 | 20 | 80% |
| 50% | 100 | 0 | 100% |

*(Đơn vị: triệu đồng, chưa tính lãi vay.)*

Giảm 30% thì mất 60%. Muốn gỡ lại từ 140 về 200, giá phải tăng 43%.

![Vốn còn lại khi giá giảm: không vay thì giảm dần, vay thêm 100 thì giảm nhanh gấp đôi và về 0 khi giá giảm 50%](../assets/c4-margin.svg)

## 3. Tỷ lệ ký quỹ

Công ty chứng khoán không muốn mất tiền cho vay, nên họ canh một con số, gọi là **tỷ lệ ký quỹ**:

$$
\text{tỷ lệ ký quỹ}=\frac{\text{phần của bạn}}{\text{giá trị cổ phiếu}}
$$

Lúc đầu là $100:200=50\%$. Giá giảm 30% thì còn $40:140=28{,}6\%$.

Quy định của Ủy ban Chứng khoán Nhà nước đặt hai mức tối thiểu. Công ty chứng khoán được đặt chặt hơn, không được lỏng hơn:

| Mức | Quy định | Nghĩa là |
|---|---:|---|
| **Tỷ lệ ban đầu** | Ít nhất 50% | Có 100 thì vay được nhiều nhất 100 |
| **Tỷ lệ duy trì** | Ít nhất 30% | Thấp hơn mức này thì phải nộp thêm |

Ví dụ Chứng khoán DSC công bố: dưới **35%** thì gọi nộp thêm, dưới **30%** thì bán. Hai mức này ứng với giá giảm bao nhiêu?

Giải ngược công thức cho mức 35%. Phần của bạn là 35% thì nợ là 65% giá trị cổ phiếu. Nợ vẫn là 100, nên giá trị cổ phiếu lúc đó là $100:0{,}65=153{,}8$ triệu. So với 200 ban đầu là giảm 23,1%. Làm tương tự cho mức 30%:

| Tỷ lệ ký quỹ còn | Giá đã giảm |
|---:|---:|
| 35% | **23,1%** |
| 30% | **28,6%** |

Đáp án cho câu đoán thứ nhất: giá giảm 30% thì **không còn tự mình gồng được nữa**. Ở công ty đặt mức như DSC, lúc đó đã qua mức bị bán. Ở công ty chỉ áp mức tối thiểu 30%, đó là lúc bị gọi nộp thêm tiền, và không nộp kịp thì cũng bị bán. "Chưa bán là chưa lỗ" không đúng với người vay, vì người bấm nút bán có thể không phải là bạn.

## 4. Bị gọi nộp thêm tiền

Khi tỷ lệ xuống dưới mức duy trì, bạn nhận tin nhắn yêu cầu nộp thêm. Đó là **call margin**. Theo quy định, thời hạn bổ sung tối đa là **3 ngày làm việc**, và nhiều công ty đặt ngắn hơn. Không nộp thì họ bán, gọi là **bán giải chấp** (*force sell*).

Tính với mức tối thiểu 30%. Muốn đưa tỷ lệ về lại đúng 30% thì phải nộp tiền để trả bớt nợ, hoặc bán bớt cổ phiếu lấy tiền trả nợ:

| Giá giảm | Tỷ lệ còn | Nộp thêm | Hoặc bán cổ phiếu trả nợ |
|---:|---:|---:|---:|
| 30% | 28,6% | 2 triệu | khoảng 7 triệu |
| 35% | 23,1% | 9 triệu | **30 triệu** |

Kiểm lại dòng thứ hai. Cổ phiếu còn 130 triệu, nợ 100 triệu.

- **Nộp tiền:** nợ chỉ được bằng 70% của 130, tức 91 triệu. Vậy phải trả bớt 9 triệu.
- **Bán cổ phiếu:** bán 30 triệu thì còn 100 triệu cổ phiếu, nợ còn 70, phần của bạn là 30. Đúng 30%.

Công ty nào đòi đưa về mức cao hơn, chẳng hạn 35%, thì số phải nộp hay phải bán còn lớn hơn nữa.

So hai dòng với nhau: giá chỉ giảm thêm một chút mà số phải bán nhảy từ 7 lên 30 triệu. Vì vậy khi thị trường rơi nhanh, lệnh bán giải chấp dồn ra rất nhiều cùng lúc. Bán nhiều thì giá giảm tiếp, rồi tới lượt người khác bị gọi.

Mã đang rơi không bán được thì công ty bán **mã khác** trong cùng tài khoản để thu nợ. Đó là **bán giải chấp chéo**. Vì vậy có ngày một cổ phiếu tốt, không có tin gì xấu, vẫn giảm mạnh theo.

## 5. Khả năng giá giảm tới mức bị gọi

Repo lấy 400 cổ phiếu có trên HOSE từ cuối 2025, xem trong năm 2026 giá từng chạm mức nào so với đầu năm:

| | Số mã | Trong đó tới 24/12 đã cao hơn đầu năm |
|---|---:|---:|
| Từng giảm 23,1% (mức gọi nộp thêm của DSC) | **201**, khoảng một nửa | 8 mã |
| Từng giảm 28,6% (mức bị bán của DSC) | **153**, khoảng 38% | 3 mã |

*(Giá đã điều chỉnh như [bài G2](../g-bai-toan/02-du-lieu-gia.md). Giả sử mua cuối năm 2025 và vay tối đa. Năm 2026 là năm giảm, năm tăng thì các con số này nhỏ hơn.)*

Hai điều rút ra:

- Riêng trong năm 2026, chọn bừa **một mã**, vay tối đa rồi giữ cả năm thì khả năng bị gọi là khoảng một nửa. Đó không phải chuyện hiếm.
- Người không vay thì ít nhất còn quyền chờ. 8 mã trong nhóm đầu đã về trên giá đầu năm. Người vay tối đa ở 8 mã đó có thể đã bị gọi, hoặc bị bán, trước khi giá quay lại.

Với người vay, **đường đi** của giá quan trọng ngang với điểm cuối.

## 6. Lãi vay

Vay thì trả lãi. Tháng 12/2026 mức phổ biến là khoảng **13,5% một năm**, có nơi khoảng 16%.

Vay 100 triệu cả năm thì lãi 13,5 triệu. Số cổ phiếu bạn mua trị giá 200 triệu, nên giá phải tăng **6,75%** thì bạn mới hòa vốn, chưa tính phí. Một khoản margin có thời hạn tối đa 3 tháng, muốn giữ lâu hơn thì phải gia hạn.

So một chút: gửi tiết kiệm ([bài B1](../b-cac-kenh/01-tiet-kiem.md)) thì ngân hàng trả lãi cho bạn. Ở đây bạn trả lãi để được chịu thêm rủi ro.

## 7. Khoản nợ còn lại sau khi bán giải chấp

Bán giải chấp chỉ có tác dụng khi **có người mua**. Đây là chuyện của cổ phiếu KOS năm 2026:

![Giá KOS từ tháng 9 tới tháng 12/2026: 29 phiên giảm sàn liền nhau, từ 30.050 xuống 3.800 đồng](../assets/c4-kos.svg)

Từ 21/9 tới 29/10, cổ phiếu này giảm sàn **29 phiên liên tiếp**, từ 30.050 còn 3.800 đồng. Có phiên cả ngày chỉ khớp 1.400 cổ phiếu. Nhiều người xếp hàng bán, gần như không ai mua.

*(Ví dụ giả định.)* Bạn có 100 triệu, vay 100 triệu, mua hết KOS ở giá 30.050 và chỉ bán được ở giá 3.800:

- Số cổ phiếu mua 200 triệu giờ chỉ bán được khoảng **25 triệu**.
- Nợ 100 triệu.
- Bạn mất hết 100 triệu, và **còn nợ khoảng 75 triệu**, chưa tính lãi.

Đáp án cho câu đoán thứ hai: **không đúng**, có thể mất nhiều hơn số vốn mình có. Quy định cũng ghi rõ: bán hết mà không đủ trả nợ thì công ty chứng khoán vẫn được đòi phần còn lại.

Theo báo chí tổng hợp các báo cáo công bố ngày 4/11/2026, từ 28/10 tới 2/11, bảy cá nhân và tổ chức có liên quan tới ban lãnh đạo công ty cũng bị bán giải chấp, tổng cộng hơn 43,7 triệu cổ phiếu. Công ty giải trình rằng giá chịu tác động của tâm lý thị trường, của việc các công ty chứng khoán giảm tỷ lệ cho vay, và của chính hoạt động bán giải chấp. Repo này không suy đoán thêm nguyên nhân.

Biên độ 7% một ngày ([bài C1](01-mua-mot-co-phieu.md)) làm giá rơi chậm lại, nhưng không giúp bạn thoát ra. Bốn phiên sàn liền nhau đã là giảm 25%, năm phiên là 30%. Vượt qua cả hai mức ở mục 3 mà bạn chưa kịp bán cổ phiếu nào.

## 8. Bán khống

**Bán khống** (*short selling*) là làm ngược thứ tự: bán trước, mua sau. Bạn **mượn** một cổ phiếu, bán nó, chờ giá giảm rồi mua lại để trả.

*(Ví dụ giả định.)* Mượn và bán ở giá 100 nghìn:

| Giá lúc mua lại để trả | Bạn lãi hay lỗ |
|---:|---:|
| 70 | lãi 30 |
| 100 | hòa |
| 130 | lỗ 30 |
| 200 | lỗ 100 |
| 300 | **lỗ 200** |

*(Đơn vị: nghìn đồng, chưa tính phí mượn.)*

Mua bình thường thì lỗ nhiều nhất 100%, vì giá không xuống dưới 0. Bán khống thì ngược lại: **lãi nhiều nhất 100%, còn lỗ thì không có giới hạn**, vì giá có thể tăng mãi.

Khi giá tăng mạnh, người bán khống phải vội mua lại để cắt lỗ. Họ mua thì giá lại tăng tiếp, ép người bán khống khác. Đó là **short squeeze**.

Bán khống có ích gì? Nhờ nó, người cho rằng giá đang quá cao cũng có cách đặt tiền vào ý kiến của mình. Không có nó thì người chưa giữ cổ phiếu mà nghĩ giá sẽ giảm chỉ biết đứng ngoài.

## 9. Pháp lý ở Việt Nam

*Tra ngày 26/12/2026.*

**Margin thì được phép**, với các điều kiện:

- Phải ký hợp đồng riêng, ở công ty chứng khoán được cấp phép cho vay margin. Mỗi công ty chỉ được mở **một** tài khoản ký quỹ cho một người.
- Không phải cổ phiếu nào cũng vay được. Mã lên sàn chưa đủ 6 tháng, mã bị cảnh báo, mã của công ty đang lỗ nằm trong nhóm bị loại. Danh sách này đổi thường xuyên, và một mã đang được vay có thể **bị loại giữa chừng**. Lúc đó mã này không còn được tính vào tài sản của bạn, nên tỷ lệ ký quỹ tụt ngay, dù giá không đổi.
- Nhà đầu tư nước ngoài không được vay margin.
- Tổng số tiền một công ty chứng khoán cho vay không quá 2 lần vốn của họ. Vì vậy có lúc bạn nghe "công ty hết room margin": họ đã cho vay kịch trần. Cũng có khi chỉ hết ở riêng một mã, vì từng mã và từng khách cũng có trần riêng.

Tất cả quy tắc trên chỉ ràng buộc công ty chứng khoán được cấp phép. Có người hay nhóm nào khác mời cho vay để mua cổ phiếu với tỷ lệ cao hơn thì các quy tắc trên không bảo vệ bạn.

*(Đầu tháng 12/2026, Bộ Tài chính đang lấy ý kiến để đưa các quy định về margin vào một thông tư mới, dự kiến áp dụng từ 1/3/2027. Khi đó nên tra lại mục này.)*

**Bán khống cổ phiếu thì chưa làm được.** Thông tư đã có điều khoản về bán khống có bảo đảm, nhưng còn chờ Ủy ban Chứng khoán Nhà nước quyết định khi nào triển khai. Tới tháng 12/2026 vẫn chưa. Sản phẩm hợp pháp có lãi khi giá giảm hiện nay là hợp đồng tương lai trên chỉ số, chủ yếu là VN30. Đó là hợp đồng lãi lỗ theo số điểm của chỉ số ([bài B12](../b-cac-kenh/12-phai-sinh.md)). Nó cũng có thể làm mất nhiều hơn số vốn, và bài này không gợi ý dùng.

## 10. Liên hệ với data science

- **Đường đi quan trọng, không chỉ điểm cuối.** Bài toán ở đây là "giá có **từng** chạm mức này không", khác với "cuối năm giá là bao nhiêu". Trong mô phỏng, phải xét từng ngày. Chỉ lấy ngày cuối thì bỏ sót hầu hết các lần bị bán.
- **Cảnh báo sớm** là việc có thật ở công ty chứng khoán: tài khoản nào sắp bị gọi trong vài ngày tới, tổng giá trị sẽ phải bán là bao nhiêu nếu thị trường giảm 5%, 10%.
- **Kiểm tra sức chịu đựng** (*stress test*) phải tính cả thanh khoản. Giả định "chạm mức 30% là bán hết ngay" cho kết quả đẹp, và sai đúng ở những lúc cổ phiếu gần như không có người mua, như ví dụ ở trên.
- **Vòng phản hồi:** bán làm giá giảm, giá giảm gây bán. Dữ liệu lúc bình thường không cho thấy điều này, nên model học từ những năm yên ổn sẽ đánh giá thấp rủi ro.

## 11. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Vay bằng đúng số vốn mình có thì giá giảm chừng 23% tới 29% là bị gọi nộp tiền hoặc bị bán, tùy mức của từng công ty. Năm 2026, một nửa số mã trên HOSE từng giảm tới mức đầu.
    2. Khi không có người mua, bán giải chấp không cứu được ai. Có thể mất hết vốn và vẫn còn nợ.
    3. Bán khống cổ phiếu ở Việt Nam chưa triển khai. Lãi tối đa 100%, lỗ không giới hạn.

**Một câu để góp chuyện:** "Không vay thì sai vẫn còn thời gian để chờ. Vay rồi thì người quyết định lúc nào bán không còn là mình."

## 12. Tự kiểm tra

**Câu 1.** Bạn có 100 triệu, chỉ vay thêm 50 triệu. Giá giảm bao nhiêu thì tỷ lệ ký quỹ còn 30%?

??? proof "Đáp án"
    Gọi giá trị cổ phiếu lúc đó là $V$: $(V-50):V=30\%$, nên $V=50:0{,}7=71{,}4$ triệu. Từ 150 xuống 71,4 là giảm **52,4%**. Vay ít đi một nửa thì chịu được cú rơi sâu gần gấp đôi.

**Câu 2.** Lãi vay 13,5% một năm. Bạn có 100, vay 100, giữ một năm, giá tăng 5%. Lãi hay lỗ?

??? proof "Đáp án"
    Cổ phiếu tăng $200\times5\%=10$ triệu, trả lãi 13,5 triệu. **Lỗ 3,5 triệu**, dù giá đã tăng.

**Câu 3.** Vì sao bán khống ở giá 50 mà giá lên 200 thì lỗ gấp ba lần số tiền thu về lúc bán?

??? proof "Đáp án"
    Thu 50, phải mua lại giá 200, lỗ 150. $150:50=3$ lần. Giá càng tăng thì lỗ càng lớn, không có điểm dừng.

## 13. Phần thêm cho ai muốn chạy code

```python
import numpy as np

rng = np.random.default_rng(0)
# 20.000 cổ phiếu giả định, mỗi mã 242 phiên, dao động ngày 2,5%, không tăng không giảm về lâu dài
ngay = rng.normal(0, 0.025, size=(20_000, 242))
gia = np.exp(np.cumsum(ngay - 0.025**2 / 2, axis=1))

for ten, muc in (("gọi nộp thêm", -0.231), ("bị bán", -0.286)):
    tung_cham = (gia.min(axis=1) - 1 <= muc).mean()
    cuoi_nam = (gia[:, -1] - 1 <= muc).mean()
    print(f"{ten}: từng chạm {tung_cham:.0%}, chỉ nhìn cuối năm thì {cuoi_nam:.0%}")
```

Vì sao số "từng chạm" luôn lớn hơn số "nhìn cuối năm"? Thử đổi 2,5% thành 1,5% rồi 3,5%.

??? proof "Đáp án"
    Mã nào cuối năm còn nằm dưới mức đó thì chắc chắn đã từng chạm. Cộng thêm những mã chạm rồi hồi lại, nên số "từng chạm" luôn lớn hơn. Dao động càng mạnh thì cả hai số đều tăng.

---

Tiếp theo: [Bài C5. Lãi suất và Fed](05-lai-suat-fed.md), nếu đã đọc rồi thì qua [Bài C6. Dòng vốn ngoại và chuyện nâng hạng](06-dong-von-ngoai.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
