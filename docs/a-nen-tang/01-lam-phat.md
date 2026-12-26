# A1. Lạm phát

!!! abstract "Học xong bài này"
    - Giải thích được vì sao tiền cất trong tủ vẫn "mất", dù không ai lấy đi đồng nào.
    - Tính được một khoản tiết kiệm thật ra lãi bao nhiêu.
    - Đọc đúng một bản tin về CPI, và biết "lạm phát giảm" không có nghĩa là giá giảm.

    **Đường nhanh:** bài 2 trong 10. **Thời gian đọc:** khoảng 12 phút. **Cần biết trước:** [bài 0](../index.md).

## 1. Một câu hay nghe

> "Gửi tiết kiệm làm gì, lạm phát nó ăn hết!"

A trong bài 0 vừa gửi 100 triệu và nhận 105,2 triệu. Câu trên bảo rằng A thật ra chẳng được gì. Có đúng không?

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Giá cả tăng 4% một năm. Cất 100 triệu trong tủ một năm thì "mất" bao nhiêu?
    2. Báo viết "lạm phát giảm". Bát phở của bạn có rẻ đi không?

## 2. Ví dụ với bát phở

Tiền chỉ có ích khi đem mua thứ gì đó. Vậy thay vì đếm tiền, hãy đếm **số bát phở** mua được. *(Giá phở ở đây là ví dụ giả định, số liệu chỉ để minh họa.)*

Năm nay một bát phở giá 50.000 đồng. 100 triệu mua được

$$
\frac{100.000.000}{50.000}=2000\text{ bát}.
$$

Năm sau giá cả tăng 4%, bát phở thành 52.000 đồng. Hai người cùng bắt đầu với 100 triệu:

| | Tiền sau một năm | Số bát phở mua được | So với 2000 bát |
|---|---:|---:|---:|
| Cất trong tủ | 100 triệu | 1.923 | thiếu 77 bát |
| Gửi tiết kiệm lãi 5,2% | 105,2 triệu | 2.023 | thêm 23 bát |

**Người cất tủ** vẫn còn nguyên 100 triệu, không thiếu tờ nào. Nhưng tiền đó mua được ít đi 77 bát, tức là nghèo đi 3,8% mà không hề hay biết. (Không phải đúng 4%, vì 77 bát thiếu đi được so với 2000 bát ban đầu: $77:2000\approx3{,}8\%$.) Đó là đáp án cho câu đoán thứ nhất.

**Người gửi tiết kiệm** thì có thêm 23 bát, tức giàu lên khoảng 1,2%. Không phải 5,2% như trên sổ, nhưng cũng không phải bằng 0.

Vậy câu "lạm phát nó ăn hết" sai ở chữ **hết**. Trong ví dụ này, lạm phát ăn 4 phần trong 5,2 phần lãi.

## 3. Các thuật ngữ

- **Lạm phát:** giá cả nói chung tăng lên theo thời gian. Ở ví dụ trên là 4% một năm.
- **Sức mua:** số bát phở, tức lượng hàng mua được bằng số tiền đó.
- **Lãi danh nghĩa:** con số ghi trên sổ tiết kiệm, 5,2%.
- **Lãi thực:** phần giàu lên thật sự sau khi trừ lạm phát, khoảng 1,2%.

Cách tính nhẩm, đủ dùng khi nói chuyện:

$$
\text{lãi thực}\approx\underbrace{5{,}2\%}_{\text{lãi danh nghĩa}}-\underbrace{4\%}_{\text{lạm phát}}=1{,}2\% .
$$

??? proof "Cách tính chính xác"
    Đếm bát phở chính là lấy tiền chia cho giá, nên

    $$
    1+\text{lãi thực}=\frac{1+\text{lãi danh nghĩa}}{1+\text{lạm phát}}=\frac{1{,}052}{1{,}04}\approx1{,}0115 .
    $$

    Lãi thực là 1,15%, rất gần với cách tính nhẩm. Khi lạm phát lên tới hàng chục phần trăm thì hai cách mới lệch nhau nhiều.

    Cũng vì là phép chia, người cất tủ mất $1-\frac1{1{,}04}\approx3{,}8\%$ sức mua, không phải đúng 4%.

## 4. Cách tính CPI

Không ai chỉ ăn phở. Cơ quan thống kê lập một **giỏ hàng** gồm những thứ một gia đình thường mua: đồ ăn, nhà ở, xăng, thuốc, học phí. Rồi họ theo dõi giá của cả giỏ. Mức giá đó gọi là **CPI** (*consumer price index*, chỉ số giá tiêu dùng). **Lạm phát** là phần trăm mà CPI tăng lên. Báo hay viết gọn là "CPI tăng 4,44%".

Thử một giỏ chỉ có ba món. *(Ví dụ giả định.)*

| Món | Chiếm bao nhiêu trong chi tiêu | Giá tăng | Góp vào lạm phát |
|---|---:|---:|---:|
| Ăn uống | 50% | $+6\%$ | $+3{,}0\%$ |
| Nhà ở | 30% | $+4\%$ | $+1{,}2\%$ |
| Xăng xe | 20% | $-10\%$ | $-2{,}0\%$ |
| **Cả giỏ** | 100% | | $\mathbf{+2{,}2\%}$ |

Cộng cột cuối lại là ra lạm phát của cả giỏ. Đây chỉ là một phép **trung bình có trọng số**.

Bảng này cũng giải thích một điều nhiều người thắc mắc: "Báo nói lạm phát có 2%, sao đi chợ thấy cái gì cũng đắt?". Hãy tính cho một người không đi xe, dành 60% cho ăn uống và 40% cho nhà ở:

$$
60\%\times6\%+40\%\times4\%=5{,}2\% .
$$

Cùng một thành phố, cùng những mức giá đó, nhưng lạm phát **của người này** là 5,2%. Với họ, gửi tiết kiệm lãi 5,2% chỉ vừa hòa. Báo không nói sai, chỉ là giỏ hàng của họ khác giỏ trung bình.

## 5. Lạm phát của Việt Nam năm 2026

Cùng một bản tin đầu tháng 12/2026 có tới ba con số, rất dễ lẫn:

| Bản tin viết | Con số | Nó trả lời câu hỏi nào |
|---|---:|---|
| CPI **bình quân** 11 tháng so với cùng kỳ | 4,44% | Trung bình năm nay đắt hơn trung bình năm ngoái bao nhiêu |
| CPI tháng 11 so với **cùng tháng năm trước** | 3,14% | Sau đúng 12 tháng, giá đã tăng bao nhiêu |
| CPI tháng 11 so với **tháng 12 năm trước** | 2,94% | Từ cuối năm ngoái tới giờ, giá đã tăng bao nhiêu |

A gửi tiền từ cuối năm ngoái tới cuối năm nay, nên con số đúng cho A là **2,94%**. Lãi thực của A:

$$
5{,}2\%-2{,}94\%\approx2{,}3\% .
$$

Vậy trong năm 2026, tính theo giỏ hàng trung bình, gửi tiết kiệm lãi 5,2% **vẫn thắng lạm phát**. Dù lấy con số lớn nhất là 4,44% thì A vẫn còn dương, khoảng 0,7%. Các con số này chưa có tháng 12, nên có thể thay đổi chút ít.

**"Lạm phát giảm" không phải là "giá giảm".** Lạm phát là tốc độ tăng. Nó giống như vận tốc của xe:

- Lạm phát từ 5% xuống 3%: xe đi chậm lại, nhưng **vẫn đi tới**. Bát phở vẫn đắt thêm, chỉ là đắt chậm hơn.
- Giá chỉ giảm khi con số **âm**. Tháng 11/2026 là một tháng như vậy: CPI giảm 1,41% so với tháng 10, chủ yếu do giá xăng dầu.

Đó là đáp án cho câu đoán thứ hai: nói chung là **không**.

## 6. Lạm phát qua nhiều năm

3% một năm nghe rất nhỏ. Nhưng nó cộng dồn:

| Cất 100 triệu trong tủ | sau 5 năm | sau 10 năm | sau 20 năm |
|---|---:|---:|---:|
| Lạm phát 3% một năm | 86 triệu | 74 triệu | 55 triệu |
| Lạm phát 5% một năm | 78 triệu | 61 triệu | 38 triệu |
| Lạm phát 10% một năm | 62 triệu | 39 triệu | 15 triệu |

*Đọc bảng: sau 10 năm với lạm phát 3%, 100 triệu trong tủ chỉ mua được lượng hàng mà hôm nay 74 triệu mua được.*

![Sức mua của 100 triệu cất trong tủ theo số năm, ở ba mức lạm phát](../assets/a1-suc-mua.svg)

**Mẹo nhẩm: quy tắc 72.** Lấy 72 chia cho lạm phát là ra số năm để tiền mất nửa sức mua. Lạm phát 4% thì khoảng $72:4=18$ năm. Lạm phát 10% thì khoảng 7 năm. Mẹo này dùng được cả cho lãi suất: lãi 6% một năm thì khoảng 12 năm tiền gấp đôi.

Việt Nam từng trải qua cả lúc lạm phát cao lẫn lúc thấp. Theo World Bank, lạm phát năm 2008 là 23%, năm 2011 là 19%. Mười năm gần đây thì êm hơn, phần lớn quanh mức 3%. Kể cả vậy, giỏ hàng giá 100 nghìn của năm 2016 thì năm 2025 đã là 132 nghìn.

## 7. So các kênh với lạm phát

Bảng năm năm của bài 0 giờ có thêm một vạch để so. Từ cuối 2021 tới nay, giá cả tăng khoảng 19%, tính bằng cách nhân dồn lạm phát từng năm: $1{,}0455\times1{,}0358\times1{,}0294\times1{,}0348\times1{,}0294\approx1{,}19$. Vậy 100 triệu phải thành **119 triệu** thì mới chỉ là đứng yên:

| Bỏ 100 triệu vào cuối 2021 | Bây giờ có | So với vạch 119 |
|---|---:|---|
| Vàng miếng SJC | 213 triệu | mua được nhiều hàng hơn |
| Tiết kiệm, giả sử 5% mỗi năm | 128 triệu | mua được nhiều hơn một chút |
| Bitcoin | 114 triệu | nhìn như lãi, nhưng chưa kịp giá cả |
| Cổ phiếu, theo VN-Index | 105 triệu | nhìn như lãi, nhưng chưa kịp giá cả |
| Cất trong tủ | 100 triệu | mua được ít hàng hơn |

Hai hàng "nhìn như lãi" đáng nhớ nhất. Số tiền tăng lên, mà mua được ít hàng hơn lúc đầu. *(Hàng cổ phiếu chưa tính cổ tức. Cộng cổ tức vào thì khá hơn, [bài B4](../b-cac-kenh/04-co-phieu.md) sẽ tính.)*

Bảng này cho thấy hai điều. Cất tiền trong tủ thì chắc chắn thua lạm phát. Nhưng đem đi đầu tư cũng **chưa chắc thắng**. Vì vậy với kênh nào cũng nên hỏi: *trừ lạm phát rồi thì còn lại bao nhiêu?*

Và đây là chuyện đã qua. Nó không nói gì về năm năm tới.

## 8. Nguyên nhân của lạm phát

Không cần nhớ hết, chỉ cần nhận ra khi nghe tin tức. Ba lý do hay gặp:

- **Người mua nhiều hơn hàng.** Ai cũng có tiền và muốn mua, hàng không kịp làm ra. Người bán tăng giá.
- **Làm ra hàng tốn kém hơn.** Xăng tăng thì tiền chở rau tăng, rau tăng theo.
- **Ai cũng nghĩ giá sẽ tăng.** Người bán tăng giá trước cho chắc, người lao động đòi tăng lương, và thế là giá tăng thật.

Khi lạm phát quá cao, ngân hàng trung ương (ở Việt Nam là Ngân hàng Nhà nước) thường **tăng lãi suất** để người ta bớt vay và bớt mua. Bài C5 sẽ nói kỹ, vì việc này ảnh hưởng tới cả giá cổ phiếu, vàng và bitcoin.

??? note "Vì sao không giữ lạm phát bằng 0"
    Nếu giá **giảm** kéo dài, người ta hoãn mua để chờ rẻ hơn, công ty bán ít đi và cắt việc làm. Mức 0 nằm quá sát vùng đó. Vì vậy các nước thường nhắm một mức tăng nhẹ để có khoảng đệm. Mục tiêu của Việt Nam năm 2026 là khoảng 4,5%.

## 9. Liên hệ với data science

- **CPI là trung bình có trọng số**, nên nó có mọi tật của trung bình: nó mô tả một "gia đình trung bình" không có thật. Muốn biết cho một nhóm người, phải tính lại với trọng số của nhóm đó.
- **Tiền của các năm khác nhau là hai đơn vị khác nhau.** 1 tỷ năm 2016 và 1 tỷ năm 2025 không cộng được với nhau, cũng như không cộng mét với feet. Khi dự đoán giá nhà hay thu nhập bằng dữ liệu nhiều năm, thường nên chia cho CPI trước, hoặc đưa thời gian vào model. Nếu không, model học được "năm càng lớn thì giá càng cao" và tưởng đó là quy luật của căn nhà.
- **Bình quân cả năm và so với cuối năm trước** là hai cách tổng hợp khác nhau của cùng một chuỗi. Trước khi so hai con số, hãy kiểm tra chúng có cùng cách tính không.

## 10. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Đừng đếm tiền, hãy đếm số bát phở mua được.
    2. Lãi thực gần bằng lãi trên sổ trừ đi lạm phát.
    3. Lạm phát giảm nghĩa là giá tăng chậm lại, không phải giá giảm.

**Một câu để góp chuyện:** "Lạm phát có ăn thật, nhưng năm nay chưa ăn hết đâu. Tiết kiệm 5,2%, giá từ đầu năm tăng chưa tới 3%."

## 11. Tự kiểm tra

**Câu 1.** Lương tăng 3%, giá cả tăng 5%. Bạn giàu lên hay nghèo đi, khoảng bao nhiêu?

??? proof "Đáp án"
    Tính nhẩm $3\%-5\%=-2\%$. Lương nhiều tiền hơn nhưng mua được ít hơn khoảng 2%.

**Câu 2.** Lạm phát 6% một năm. Khoảng bao nhiêu năm thì tiền cất trong tủ mất nửa sức mua?

??? proof "Đáp án"
    Quy tắc 72: $72:6=12$ năm.

**Câu 3.** Báo viết: "Lạm phát hạ từ 5% xuống 3%". Một đồng nghiệp nói: "Vậy là hàng hóa rẻ đi 2%". Sai ở đâu?

??? proof "Đáp án"
    3% vẫn là số dương nên giá vẫn tăng, chỉ tăng chậm hơn trước. Hàng hóa chỉ rẻ đi khi con số này âm.

## 12. Phần thêm cho ai muốn chạy code

```python
gia_pho, lam_phat, lai = 50_000, 0.04, 0.052
print("năm nay:", 100_000_000 / gia_pho, "bát")
print("cất tủ:", 100_000_000 / (gia_pho * (1 + lam_phat)), "bát")
print("tiết kiệm:", 100_000_000 * (1 + lai) / (gia_pho * (1 + lam_phat)), "bát")

for ty_le in (0.03, 0.05, 0.10):  # bảng ở mục 6
    print(ty_le, [round(100 / (1 + ty_le) ** nam) for nam in (5, 10, 20)])
```

Thử tự lập giỏ hàng của riêng bạn: ghi lại chi tiêu một tháng, chia thành vài nhóm, rồi nhân với mức tăng giá của từng nhóm trong [thông cáo CPI của Cục Thống kê](https://www.nso.gov.vn/du-lieu-va-so-lieu-thong-ke/2026/01/thong-cao-bao-chi-ve-tinh-hinh-gia-thang-muoi-hai-quy-iv-va-nam-2025/). Lạm phát của bạn cao hơn hay thấp hơn con số trên báo?

---

Tiếp theo trong đường nhanh: [Bài A4. Rủi ro](04-rui-ro.md). Nếu đi đường đầy đủ: [Bài A2. Lãi suất và lãi kép](02-lai-kep.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
