# D4. Phân tích kỹ thuật

!!! abstract "Học xong bài này"
    - Đọc được một cây nến, một đường trung bình và chỉ số RSI, tính được cả ba bằng tay.
    - Biết kết quả khi thử RSI trên chín năm dữ liệu VN-Index.
    - Biết nghiên cứu nói gì về phân tích kỹ thuật, và phần nào của nó vẫn dùng được.

    **Phần D:** bài 4 trong 6. **Thời gian đọc:** khoảng 17 phút. **Cần biết trước:** [bài B4](../b-cac-kenh/04-co-phieu.md). Đọc thêm [bài G6](../g-bai-toan/06-backtest.md) nếu muốn hiểu kỹ cách thử một quy tắc.

*Nhắc lại: bài D2 và D3 nhìn vào công ty, xem nó làm ra bao nhiêu tiền. Bài này nhìn vào thứ hoàn toàn khác: chỉ nhìn giá và khối lượng mua bán, không cần biết công ty bán gì.*

## 1. Một câu hay nghe

> "Chart đẹp quá, vừa test lại MA20 xong bật lên, RSI còn thấp, vào được rồi."

**Phân tích kỹ thuật** (*technical analysis*) là đoán giá sắp tới bằng cách nhìn giá đã qua. "Chart" là biểu đồ giá. "Test lại MA20" là giá rơi về gần đường trung bình 20 phiên.

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Trong bốn hình dưới đây chỉ có một hình là VN-Index thật, trong 250 phiên. Ba hình kia do máy tính trộn ngẫu nhiên. Hình nào là thật?
    2. RSI xuống dưới 30 được gọi là "quá bán", nhiều người coi là lúc nên mua. Trong chín năm qua, 20 phiên sau những lần đó, VN-Index trung bình tăng hay giảm?

![Bốn biểu đồ, một thật và ba do máy trộn](../assets/d4-hinh-nao-that.svg)

Ghi lại câu trả lời cho câu 1 trước khi kéo xuống.

## 2. Cây nến

Biểu đồ trên app thường vẽ bằng **nến** (*candlestick*). Mỗi cây nến gói bốn con số của một ngày:

![Một cây nến cho biết bốn mức giá của một ngày](../assets/d4-nen.svg)

- **Thân nến** đi từ giá mở cửa tới giá đóng cửa. Trên app Việt Nam, ngày tăng thường màu xanh lá, ngày giảm màu đỏ. Hình này dùng xanh dương và cam.
- **Râu nến** là hai que mảnh, cho biết trong ngày giá từng lên tới đâu và xuống tới đâu.

Râu dưới dài nghĩa là trong ngày giá đã rơi sâu rồi có người mua kéo lên lại. Đó là **dữ kiện** về ngày hôm nay. Còn "râu dưới dài nên mai sẽ tăng" là một **dự đoán**, cần kiểm tra riêng.

## 3. Đường trung bình

Đường trung bình (*moving average*, MA) 3 phiên là trung bình giá đóng cửa của 3 phiên gần nhất. *(Ví dụ giả định.)*

| Ngày | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Giá đóng cửa | 20 | 21 | 22 | 20 | 24 |
| MA3 | | | 21 | 21 | 22 |

MA20 trên app cũng vậy, chỉ thay 3 bằng 20. Nó làm trơn các dao động lặt vặt để dễ thấy hướng chung. Cái giá phải trả là **chậm**: ngày 4 giá đã rơi mà MA3 còn đứng yên.

"Giá cắt lên MA20" nghĩa là giá hôm nay vừa vượt trung bình của 20 phiên gần nhất, tức gần đây giá đang tăng. Nó tóm tắt quá khứ.

## 4. RSI

**RSI** (*relative strength index*) so tổng mức tăng với tổng mức giảm trong những phiên gần đây, rồi đổi về thang 0 tới 100. *(Ví dụ giả định, năm phiên cho dễ tính. Trên app mặc định là 14 phiên.)*

| Phiên | 1 | 2 | 3 | 4 | 5 | Cộng |
|---|---:|---:|---:|---:|---:|---:|
| Tăng | 2 | | 1 | 3 | | **6** |
| Giảm | | 1 | | | 1 | **2** |

$$
\text{RSI}=100\times\frac{\text{tổng tăng}}{\text{tổng tăng}+\text{tổng giảm}}=100\times\frac{6}{6+2}=75 .
$$

*(RSI trên app còn làm trơn thêm một bước, cho phiên gần nặng hơn phiên xa, nên số lệch đi một chút.)*

Quy ước phổ biến, do người đặt ra RSI đề xuất từ năm 1978: trên 70 gọi là **quá mua** (*overbought*), dưới 30 gọi là **quá bán** (*oversold*). Hai cái tên này nghe như một lời khuyên. Thật ra chúng chỉ nói: gần đây giá tăng nhiều, hoặc gần đây giá giảm nhiều.

## 5. Đáp án của bốn hình

Hình thật là **hình 3**: VN-Index trong 250 phiên từ tháng 6/2023.

Ba hình còn lại dùng đúng 250 mức tăng giảm hằng ngày đó, chỉ **xáo thứ tự** như xáo bài. Trong ba hình này không có tâm lý, không có dòng tiền, không có "tay to". Vậy mà nhìn đâu cũng thấy đỉnh, đáy, "hỗ trợ", "hai đỉnh" và "phá vỡ".

Nếu bạn đoán sai thì cũng bình thường. Mắt người rất giỏi tìm hình mẫu, giỏi tới mức thấy cả hình mẫu ở nơi không có. Đó là lý do phải kiểm tra bằng số.

*(Có một dấu hiệu phân biệt được, là các ngày biến động mạnh trong dữ liệu thật hay đi liền nhau. [Bài G5](../g-bai-toan/05-dao-dong.md) nói kỹ chuyện này. Nó giúp đoán mức **lắc**, không giúp đoán **hướng**.)*

## 6. Thử RSI trên VN-Index

Lấy VN-Index từ tháng 8/2017 tới 24/12/2026, tính RSI 14 phiên. Mỗi lần RSI vừa rơi xuống dưới 30 thì ghi lại, rồi xem sau đó chỉ số thay đổi bao nhiêu:

| Trung bình sau | Mọi phiên | RSI vừa xuống dưới 30 | RSI vừa lên trên 70 |
|---:|---:|---:|---:|
| 5 phiên | $+0{,}2\%$ | $+0{,}6\%$ | $+0{,}5\%$ |
| 20 phiên | $+0{,}8\%$ | $\mathbf{-0{,}7\%}$ | $+1{,}2\%$ |
| 60 phiên | $+2{,}4\%$ | $+3{,}6\%$ | $+3{,}2\%$ |

Đáp án cho câu đoán thứ hai: 20 phiên sau khi "quá bán", VN-Index trung bình **giảm 0,7%**, trong khi một phiên bất kỳ thì tăng 0,8%. Nhưng đừng vội tin con số âm đó. Nó gần như do một đợt duy nhất, cuối tháng 2/2020, khi COVID bắt đầu. Bỏ một lần tệ nhất (24/2/2020, 20 phiên sau mất 26%) thì trung bình bằng 0. Và 24 trong 37 lần, 20 phiên sau chỉ số **tăng**. Còn sau khi "quá mua", chỉ số lại tăng tiếp nhiều hơn bình thường.

Ba điều cần để ý trước khi kết luận:

- **Chỉ có 37 lần** trong chín năm (chỉ đếm những lần đã đủ 20 phiên sau đó), và nhiều lần nằm sát nhau. Con số trung bình này rất không chắc.
- **Trung bình bị kéo bởi vài lần rất xấu.** Trong 37 lần, 65% số lần chỉ số vẫn tăng sau 20 phiên. Nhưng ngày 24/2/2020 RSI vừa xuống dưới 30, ai mua hôm đó thì 20 phiên sau lỗ 26%, vì COVID.
- **"Quá bán" còn bán tiếp được.** RSI thấp nghĩa là vừa giảm nhiều, và không có luật nào bắt giá phải dừng ở đó.

Thử thêm cách dùng trong sách: RSI dưới 30 thì mua, trên 70 thì bán hết và đứng ngoài.

| Từ 2018 tới 24/12/2026 | Tổng lãi |
|---|---:|
| Quy tắc RSI 30 và 70, chưa trừ phí | 10% |
| Quy tắc RSI 30 và 70, đã trừ phí và thuế | 5% |
| Mua rồi để yên | **60%** |

Quy tắc chỉ mua 11 lần và giữ cổ phiếu 43% thời gian, nên bỏ lỡ phần lớn những đợt tăng. Con số này chưa cộng cổ tức, và chưa cộng lãi tiết kiệm của lúc đứng ngoài. Cộng thêm hai khoản đó thì chênh lệch hẹp lại, nhưng quy tắc vẫn không cho thấy lợi thế gì.

*(Bài G6 đã thử 278 cặp đường trung bình: cặp tốt nhất của giai đoạn trước lỗ 9% ở giai đoạn sau.)*

## 7. Nghiên cứu nói gì

Phân tích kỹ thuật được nghiên cứu rất nhiều, và kết quả không một chiều:

| Nghiên cứu | Dữ liệu | Thấy gì |
|---|---|---|
| Brock, Lakonishok, LeBaron (1992) | Chỉ số Dow Jones, 1897 tới 1986 | 26 quy tắc kiểu MA và "phá vùng giá" đều hơn giữ tiền mặt |
| Sullivan, Timmermann, White (1999) | Cùng chỉ số, thử tới 7.846 quy tắc | Trên mười năm **mới** (1987 tới 1996), quy tắc tốt nhất không còn khác may mắn |
| Park, Irwin (2007) | Gom 95 nghiên cứu | 56 nghiên cứu thấy có lãi, 20 thấy lỗ, 19 lẫn lộn. Phần lớn có lỗi về cách thử hoặc bỏ qua phí |
| Bajgrowicz, Scaillet (2012) | Dow Jones, 1897 tới 2011 | Không có cách nào chọn trước quy tắc sẽ thắng, và chỉ cần phí thấp là hết lãi |

Đọc từ trên xuống thì ra một câu chuyện quen thuộc với người làm data. Thử trên dữ liệu cũ thì đẹp. Thử đủ nhiều quy tắc, rồi kiểm tra trên dữ liệu mới và trừ phí, thì phần đẹp biến mất gần hết.

Có một thứ sống dai hơn là **đà giá** (*momentum*): tài sản nào tăng trong khoảng một năm qua thường tăng tiếp vài tháng nữa. Moskowitz, Ooi và Pedersen (2012) thấy điều này ở 58 loại hợp đồng tương lai khác nhau. Nhưng họ đo trên hàng chục thị trường cùng lúc, giữ hàng tháng, chứ không nhìn một biểu đồ rồi đoán ngày mai.

*(Với Việt Nam, một nghiên cứu năm 2021 trên các cổ phiếu lớn trong rổ VN30 thấy cơ hội ở mức vừa phải kể cả sau phí, nhưng số tiền khai thác được thì nhỏ. Chừng đó chưa đủ để kết luận.)*

## 8. Vì sao nhiều người vẫn dùng

Không phải ai dùng biểu đồ cũng tin nó đoán được tương lai. Có ba công dụng không cần tới dự đoán:

1. **Tìm chỗ đặt lệnh.** Đã quyết định mua rồi thì nhìn biểu đồ và khối lượng để biết giá nào dễ khớp.
2. **Đặt sẵn điểm cắt lỗ.** "Giá xuống dưới 18.000 thì bán" là một quy tắc rõ ràng, giúp tránh việc gồng lỗ theo cảm xúc. Bài E1 nói về chuyện này.
3. **Nói chung một ngôn ngữ.** Khi ai cũng nhìn mốc 1.700 điểm của VN-Index thì mốc đó có ý nghĩa với tâm lý đám đông, dù bản thân nó chỉ là một con số tròn.

## 9. Đọc một nhận định kỹ thuật

*(Ví dụ giả định, XYZ không phải mã có thật.)*

> "XYZ vừa có phiên rút chân tại vùng hỗ trợ 18.000, RSI về 27, khả năng cao sẽ hồi phục kỹ thuật lên 20.000."

Tách câu này ra:

| Mảnh | Loại |
|---|---|
| "Rút chân" (râu nến dưới dài) | Dữ kiện, kiểm tra được trên biểu đồ |
| "RSI về 27" | Dữ kiện, tính lại được |
| "Vùng hỗ trợ 18.000" | Ý kiến: người viết tự chọn mốc |
| "Khả năng cao" | Ý kiến, và **không có con số**. Cao là 55% hay 90%? |
| "Lên 20.000" | Dự đoán, không nói trong bao lâu |

Hỏi lại hai câu: "Khả năng cao là bao nhiêu phần trăm?" và "Trong bao nhiêu phiên?". Không trả lời được hai câu này thì về sau không ai biết nhận định đúng hay sai.

## 10. Pháp lý ở Việt Nam

Tự xem biểu đồ rồi tự mua bán là chuyện của bạn. Nhưng mở nhóm rồi đưa khuyến nghị mua bán mã cụ thể cho người khác thì có thể là **tư vấn đầu tư chứng khoán**, việc cần giấy phép. Định nghĩa trong luật không nhắc tới chuyện có thu tiền hay không, nên đừng coi hô mã miễn phí là chắc chắn an toàn. Xem [bài G1](../g-bai-toan/01-ban-do.md) và trang [Kênh nào hợp pháp ở Việt Nam](../phap-ly.md).

## 11. Liên hệ với data science

- **MA và RSI là feature**, tính từ đúng một cột là giá. Thêm mười chỉ báo thì vẫn là một cột đó nhào nặn mười kiểu, và chúng tương quan với nhau rất mạnh.
- **Muốn biết một tín hiệu có ích không thì so với baseline.** Ở mục 6, baseline là "một phiên bất kỳ". "Sau RSI dưới 30, 65% số lần tăng" nghe hay, cho tới khi biết phiên bất kỳ cũng tăng 59%.
- **Xáo thứ tự là một phép kiểm định** (*permutation test*). Nếu quy tắc của bạn cũng lãi đều trên dữ liệu đã xáo, thì nó không bắt được gì có thật về thứ tự.

## 12. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Nến, MA, RSI tóm tắt giá đã qua. Chúng không tự nói gì về ngày mai.
    2. Dữ liệu xáo ngẫu nhiên cũng cho ra biểu đồ "đẹp", nên phải kiểm tra bằng số.
    3. Tách dữ kiện khỏi dự đoán. Hỏi "bao nhiêu phần trăm" và "trong bao lâu".

**Một câu để góp chuyện:** "Chín năm qua VN-Index có 37 lần RSI vừa xuống dưới 30. 20 phiên sau, có lần tăng, có lần mất 26%, trung bình gần bằng 0. Quá bán không phải là chắc chắn sẽ lên."

## 13. Tự kiểm tra

**Câu 1.** Trong 14 phiên, tổng mức tăng là 9 và tổng mức giảm là 21. RSI (chưa làm trơn) bằng bao nhiêu? Gọi là gì?

??? proof "Đáp án"
    $100\times9:(9+21)=30$. Nằm đúng ở ngưỡng "quá bán". Nghĩa là trong 14 phiên vừa rồi giá giảm nhiều hơn tăng, chỉ vậy thôi.

**Câu 2.** Một người nói: "Mô hình hai đỉnh này đúng 60% số lần". Bạn cần biết thêm gì?

??? proof "Đáp án"
    Baseline là bao nhiêu, vì phiên bất kỳ cũng tăng khoảng 59% số lần (tính trên 20 phiên). Thêm nữa: đã đếm bao nhiêu lần, ai quyết định hình nào được coi là "hai đỉnh", và khi sai thì lỗ bao nhiêu.

**Câu 3.** Vì sao MA200 đổi hướng chậm hơn MA20?

??? proof "Đáp án"
    Mỗi giá mới chỉ chiếm 1/200 trong MA200, còn trong MA20 nó chiếm 1/20. Trung bình càng dài thì càng trơn và càng chậm.

## 14. Phần thêm cho ai muốn chạy code

Cần tải dữ liệu trước bằng `uv run python scripts/tai_du_lieu.py`.

```python
import numpy as np
import pandas as pd

gia = pd.read_csv("du-lieu/tai-ve/vn-index-theo-ngay.csv", index_col="ngay")["vn_index"]
doi = gia.diff()
tang = doi.clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean()
giam = (-doi).clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean()
rsi = 100 * tang / (tang + giam)

sau_20 = gia.shift(-20) / gia - 1
vua_xuong_30 = (rsi < 30) & (rsi.shift(1) >= 30)
print("RSI hôm cuối:", round(rsi.iloc[-1]))
print("mọi phiên:", f"{sau_20.mean():+.1%}")
print("sau khi RSI vừa dưới 30:", f"{sau_20[vua_xuong_30].mean():+.1%}", vua_xuong_30.sum(), "lần")

# Xáo thứ tự các mức tăng giảm: biểu đồ khác hẳn, điểm đầu và điểm cuối y như cũ
muc = gia.pct_change().dropna().to_numpy()
xao = np.random.default_rng(0).permutation(muc)
print("thật và xáo cùng kết thúc ở:", round(np.prod(1 + muc), 3), round(np.prod(1 + xao), 3))
```

Đổi `30` thành `35` hoặc `25`. Kết quả có giữ nguyên dấu không?

---

Tiếp theo: [Bài D5. Tự chọn cổ phiếu hay mua cả thị trường](05-tu-chon-hay-mua-ca.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
