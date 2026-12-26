# B6. Quỹ mở và ETF

!!! abstract "Học xong bài này"
    - Hiểu mua quỹ là mua gì, và vì sao người vào sau không làm người vào trước bị thiệt.
    - Phân biệt được quỹ mở với ETF, quỹ chủ động với quỹ chỉ số.
    - Biết vì sao phí 2% một năm nghe rất nhỏ mà lấy đi gần một phần ba số tiền.

    **Đường nhanh:** bài 6 trong 10. **Thời gian đọc:** khoảng 13 phút. **Cần biết trước:** [bài B4](04-co-phieu.md).

*Nhắc lại: cổ phiếu là một phần của một công ty, và một công ty riêng lẻ có thể mất giá rất nặng. Bài này nói về cách mua nhiều công ty cùng lúc.*

## 1. Một câu hay nghe

> "Không biết chọn mã nào thì mua quỹ, để chuyên gia lo."

Câu này có hai ý. Ý đầu, mua quỹ thì khỏi phải chọn mã, là đúng. Ý sau, chuyên gia chọn thì tốt hơn, phải xem lại bằng số liệu.

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Có 30 quỹ cổ phiếu do chuyên gia chọn cổ phiếu. Tính từ đầu năm tới cuối tháng 11/2026, bao nhiêu quỹ thắng được VN-Index?
    2. Một quỹ lãi 8% một năm, thu phí 2% một năm. Sau 20 năm, phí lấy mất bao nhiêu phần số tiền cuối cùng?

## 2. Góp tiền mua chung

*(Ví dụ giả định.)* Bốn đồng nghiệp muốn mua cổ phiếu của 30 công ty, nhưng mỗi người chỉ có 100 triệu. Họ góp lại thành **400 triệu**, nhờ một người mua giúp cả 30 mã.

Để biết ai có bao nhiêu, họ chia quỹ thành các phần nhỏ, gọi là **chứng chỉ quỹ**. Ban đầu mỗi phần 10.000 đồng, nên có 40.000 phần, mỗi người 10.000 phần.

Một thời gian sau, các cổ phiếu lên giá, cả quỹ đáng giá **440 triệu**. Mỗi phần giờ là:

$$
\frac{440.000.000}{40.000}=11.000\text{ đồng}.
$$

Con số 11.000 đồng này là **NAV** một chứng chỉ quỹ (*net asset value*): toàn bộ tài sản của quỹ, trừ nợ, chia cho số phần.

Giờ một người thứ năm muốn vào với 110 triệu. Người này mua theo giá **11.000**, nên được 10.000 phần. Kiểm tra lại:

| | Trước khi có người mới | Sau khi có người mới |
|---|---:|---:|
| Tài sản của quỹ | 440 triệu | 550 triệu |
| Số phần | 40.000 | 50.000 |
| Mỗi phần | 11.000 đồng | 11.000 đồng |

Giá mỗi phần không đổi, nên không ai được lợi hay bị thiệt vì có người mới vào.

Thử làm sai để thấy vì sao phải thế. Cho người thứ năm mua theo giá **cũ** là 10.000. Người này được 11.000 phần, quỹ có 51.000 phần, và mỗi phần chỉ còn $550.000.000:51.000\approx10.784$ đồng. Bốn người cũ, mỗi người mất khoảng 2,2 triệu, và số tiền đó chạy sang người mới.

## 3. Quỹ chủ động và quỹ chỉ số

Ai quyết định quỹ mua công ty nào? Có hai kiểu, và đây là khác biệt quan trọng nhất giữa các quỹ:

- **Quỹ chủ động:** có một đội chuyên gia chọn mã (mã là tên viết tắt của một cổ phiếu, ở đây cứ hiểu là một công ty), mục tiêu là **thắng** thị trường.
- **Quỹ chỉ số:** không chọn gì cả, chỉ chép theo một chỉ số có sẵn. Chỉ số VN30 gồm 30 công ty nào, tỷ lệ bao nhiêu thì quỹ mua y như vậy. Mục tiêu là **bằng** thị trường, trừ một chút phí.

Nghe thì kiểu thứ hai có vẻ lười. Mục 5 sẽ xem ai thắng.

## 4. Quỹ mở và ETF

Còn một cách phân loại nữa, theo **chỗ mua bán**:

| | Quỹ mở | ETF |
|---|---|---|
| Mua ở đâu | Từ công ty quản lý quỹ, qua app hoặc đại lý | Trên sàn, như mua một cổ phiếu |
| Mua bán lúc nào | Đặt lệnh trước, khớp vào các ngày định sẵn | Bất cứ lúc nào trong giờ giao dịch |
| Giá mua | NAV tính **sau khi** bạn đặt lệnh | Giá đang thấy trên bảng, có thể lệch NAV một chút |
| Thường là | Do người chọn mã | Chép theo một chỉ số |

Giá ETF có thể lệch NAV vì nó do người mua và người bán trên sàn quyết định, như một cổ phiếu.

ETF là viết tắt của *exchange-traded fund*, nghĩa đen là quỹ được mua bán trên sàn.

## 5. Kết quả của các quỹ chủ động

**Việt Nam, từ đầu năm tới 27/11/2026** (thống kê của Chứng khoán Rồng Việt, 30 quỹ mở cổ phiếu):

| | Kết quả |
|---|---:|
| VN-Index | $-7{,}3\%$ |
| Quỹ nằm ở giữa (trung vị) | $-14{,}8\%$ |
| Số quỹ thắng VN-Index | **4 trên 30** |

Đó là đáp án cho câu đoán thứ nhất. Nhưng khoan kết luận các chuyên gia đều kém. Nhớ lại [bài B4](04-co-phieu.md): năm nay, nhóm Vingroup nặng tới mức kéo cả chỉ số. VN-Index giảm 7,3%, còn nếu bỏ nhóm đó ra thì Rồng Việt tính là giảm 17,1%. So với con số sau, **24 trên 30** quỹ lại thắng.

Cùng 30 quỹ, cùng thời gian, đổi thước đo thì từ 4 thành 24. Còn nếu lấy cách tính của Chứng khoán MB (giảm 13,4%, tính tới 11/12) thì quỹ nằm ở giữa lại thua. Khi ai nói "quỹ này thắng thị trường", hãy hỏi: **so với cái gì?**

Kết quả ở Việt Nam còn đổi nhiều theo từng năm: năm 2024, có 41 trên 66 quỹ cổ phiếu **thắng** VN-Index. Vài năm số liệu thì chưa kết luận được.

**Nước Mỹ, 15 năm tới hết 2025** thì rõ hơn nhiều: khoảng **90%** quỹ chủ động mua cổ phiếu công ty lớn thua chỉ số S&P 500 (báo cáo SPIVA của S&P). S&P 500 là chỉ số của khoảng 500 công ty lớn ở Mỹ, vai trò giống VN-Index.

Vì sao người giỏi lại thua một cách làm đơn giản như vậy? *(Ví dụ giả định.)* Để dễ thấy, coi như cả thị trường chỉ có hai người chơi là hai quỹ chủ động to bằng nhau, và thị trường lãi 8%:

| | Trước phí | Phí | Bạn nhận |
|---|---:|---:|---:|
| Quỹ chủ động A | 10% | 2% | 8% |
| Quỹ chủ động B | 6% | 2% | 4% |
| Quỹ chỉ số | 8% | 0,65% | **7,35%** |

1. A lãi 10% thì B chỉ còn 6%, vì cộng cả hai lại phải bằng thị trường. Mua cổ phiếu là mua từ một người khác, nên người này hơn thì người kia phải kém.
2. Trung bình của A và B sau phí là 6%, **thua** quỹ chỉ số.
3. Năm nay A thắng. Nhưng muốn thắng sau 15 năm, A phải hơn người khác nhiều năm liền, còn phí thì năm nào cũng trừ. Và cái khó nhất là biết **trước** ai sẽ là A.

Ngoài đời còn có những người mua khác, như nhà đầu tư cá nhân. Nên có năm các quỹ cùng thắng, vì người thua nằm ở nhóm khác. Phép tính trên chỉ đúng khi gộp **tất cả** mọi người lại.

## 6. Phí nhỏ trong thời gian dài

*(Ví dụ giả định.)* Bỏ 100 triệu, thị trường lãi đều 8% một năm, trong 20 năm. Bốn mức phí khác nhau:

| Phí một năm | Thực nhận một năm | Sau 20 năm |
|---:|---:|---:|
| 0% | 8% | 466 triệu |
| 0,65% | 7,35% | 413 triệu |
| 1% | 7% | 387 triệu |
| 2% | 6% | **321 triệu** |

![Số tiền từ 100 triệu sau 20 năm với bốn mức phí khác nhau](../assets/b6-phi.svg)

Phí 2% làm bạn nhận ít hơn 145 triệu, tức **31%** số tiền cuối cùng. Đó là đáp án cho câu đoán thứ hai. Lý do: phí không chỉ lấy đi 2 triệu, nó còn lấy đi mọi khoản lãi mà 2 triệu đó sẽ sinh ra trong những năm sau.

Lãi tương lai thì không ai biết. Phí thì biết trước. Vì vậy khi so hai quỹ giống nhau, **hãy so phí trước**. Phí này thường được trừ dần trong NAV mỗi ngày, nên bạn không thấy khoản nào bị trừ cả. Phải tự tìm dòng "phí quản lý" trong **bản cáo bạch**, là tài liệu mà quỹ bắt buộc công bố, ghi rõ quỹ mua gì và thu phí bao nhiêu.

## 7. Một quỹ chỉ số có thật

E1VFVN30 là ETF chép theo rổ VN30, có từ năm 2014, phí quản lý 0,65% một năm. *(Lấy làm ví dụ vì nó có lịch sử dài, không phải gợi ý mua.)* Kết quả theo từng năm:

| | 2022 | 2023 | 2024 | 2025 | 2026 | Cả năm năm |
|---|---:|---:|---:|---:|---:|---:|
| Quỹ E1VFVN30 | $-33\%$ | $+12\%$ | $+21\%$ | $+54\%$ | $-16\%$ | $+18\%$ |
| Chỉ số VN30 | $-35\%$ | $+13\%$ | $+19\%$ | $+51\%$ | $-18\%$ | $+8\%$ |

Quỹ đã trừ phí mà vẫn hơn chỉ số 10 điểm phần trăm. Không phải do tài chọn mã, vì quỹ chỉ số không chọn. Phần hơn đó là **cổ tức**: chỉ số VN30 chỉ tính giá, còn quỹ nhận cổ tức của 30 công ty và giữ lại trong quỹ.

Bảng này cũng nhắc một điều: chia tiền ra 30 công ty vẫn mất 33% trong năm 2022. Quỹ giúp tránh chuyện **một công ty** phá sản, không giúp tránh chuyện **cả thị trường** giảm.

## 8. Mua đều mỗi tháng

Bạn sẽ hay nghe "cứ DCA đi". DCA (*dollar-cost averaging*) nghĩa là mỗi tháng mua một số tiền cố định, không cần đoán giá lên hay xuống. Xem nó hoạt động ra sao, mỗi tháng 3 triệu, mua ba tháng rồi tính tiền theo giá tháng thứ ba. *(Ví dụ giả định, giá tính bằng nghìn đồng.)*

| Giá ba tháng | Số phần mua được | Đã bỏ vào | Giờ đáng giá |
|---|---:|---:|---:|
| 10, rồi 5, rồi 10 | 300 + 600 + 300 = 1.200 | 9 triệu | **12 triệu** |
| 10, rồi 15, rồi 10 | 300 + 200 + 300 = 800 | 9 triệu | **8 triệu** |

Cả hai trường hợp, giá cuối đều bằng giá đầu. Nhưng một bên lãi, một bên lỗ. Lấy số tiền đã bỏ chia cho số phần thì ra **giá mua bình quân**:

- Hàng đầu: $9.000:1.200=7{,}5$ nghìn, thấp hơn giá cuối là 10, nên lãi. Lúc giá xuống 5, 3 triệu mua được nhiều phần hơn, và kéo giá bình quân xuống.
- Hàng sau: $9.000:800=11{,}25$ nghìn, cao hơn 10, nên lỗ.

Vậy mua đều mỗi tháng **không bảo đảm có lãi**. Nó làm được hai việc khiêm tốn hơn:

- Tránh chuyện dồn hết tiền vào đúng ngày giá cao nhất.
- Khỏi phải đoán, nên dễ giữ kỷ luật.

Thử với số thật: mỗi cuối tháng bỏ 1 triệu theo VN-Index, từ tháng 1/2022 tới tháng 11/2026. Tổng cộng 59 triệu, tới 24/12/2026 thành khoảng **70 triệu**. Trong khi đó, ai bỏ hết một lần vào cuối 2021 chỉ hơn được 5%. Giai đoạn này có lợi cho cách mua đều vì thị trường rơi ngay lúc đầu. Nếu thị trường tăng ngay từ đầu, bỏ một lần sẽ hơn.

## 9. Bốn câu hỏi cho quỹ

| Câu hỏi | Trả lời |
|---|---|
| Có được phép không, qua ai? | Được, qua công ty quản lý quỹ có giấy phép, hoặc mua ETF ở công ty chứng khoán |
| Lãi từ đâu ra? | Từ các công ty trong rổ: cổ tức và giá tăng, trừ đi phí |
| Mất tiền theo cách nào? | Cả thị trường giảm. Quỹ chủ động còn có thể chọn sai |
| Cần tiền gấp thì sao? | ETF bán trong giờ giao dịch. Quỹ mở phải chờ ngày khớp lệnh rồi mới nhận tiền, thường vài ngày làm việc |

## 10. Pháp lý ở Việt Nam

*Tra ngày 25/12/2026.*

- Quỹ mở và ETF **được phép**. Quỹ và công ty quản lý quỹ phải được Ủy ban Chứng khoán Nhà nước cấp phép.
- **Thuế** (Luật 109/2025/QH15, từ 1/7/2026): bán chứng chỉ quỹ mở đã giữ từ hai năm trở lên thì được miễn thuế. Bán ETF thì chịu 0,1% giá bán, như bán cổ phiếu. ETF giữ từ hai năm có được miễn như quỹ mở hay không thì repo chưa thấy hướng dẫn rõ, nên hỏi công ty chứng khoán trước khi tính.
- Tiền của quỹ do một **ngân hàng giám sát** giữ, tách khỏi tiền của công ty quản lý quỹ. Tên ngân hàng này có trong bản cáo bạch.
- App bán quỹ chỉ là nơi trung gian. Khi chuyển tiền, tên người nhận thường là quỹ hoặc ngân hàng giám sát, không phải một cá nhân.
- Một nhóm trên mạng xưng là "quỹ", nhận tiền rồi hứa lãi cố định mỗi tháng thì **không phải** quỹ đầu tư theo luật. Quỹ thật không hứa lãi cố định. Cách tra ở trang [Kênh nào hợp pháp ở Việt Nam](../phap-ly.md).

## 11. Liên hệ với data science

- **Quỹ chỉ số là baseline.** Quỹ chủ động là model phức tạp hơn, tốn hơn. Trước khi khen model, hãy so với baseline, và so **sau khi trừ chi phí**.
- **Chọn baseline sai thì kết luận sai.** 4 trên 30 hay 24 trên 30 là do chọn thước đo nào.
- **Thiên lệch sống sót** (*survivorship bias*). Quỹ làm ăn tệ thường bị đóng cửa hoặc sáp nhập rồi biến mất khỏi danh sách. Nếu chỉ lấy các quỹ còn sống tới hôm nay để tính trung bình, kết quả sẽ đẹp hơn sự thật.

## 12. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Mua quỹ là mua một rổ nhiều công ty. Tránh được rủi ro của một công ty, không tránh được rủi ro của cả thị trường.
    2. Quỹ chỉ số chép theo thị trường, phí thấp. Ở Mỹ, khoảng 90% quỹ chủ động thua chỉ số sau 15 năm. Ở Việt Nam thì chưa đủ số liệu để kết luận.
    3. Lãi thì không biết trước, phí thì biết trước. So phí trước khi mua.

**Một câu để góp chuyện:** "Rồng Việt thống kê tới cuối tháng 11 mới có 4 trên 30 quỹ cổ phiếu thắng VN-Index. Nhưng bỏ nhóm Vingroup ra thì lại là 24 quỹ, nên còn tùy so với cái gì."

## 13. Tự kiểm tra

**Câu 1.** Một quỹ có tài sản 1.200 triệu, chia thành 100.000 phần. Bạn bỏ 24 triệu thì được bao nhiêu phần?

??? proof "Đáp án"
    Mỗi phần: $1.200.000.000:100.000=12.000$ đồng. 24 triệu mua được $24.000.000:12.000=2.000$ phần.

**Câu 2.** Quỹ A thu phí 2%, năm ngoái lãi 20%. Quỹ B chép theo chỉ số, phí 0,65%, năm ngoái lãi 15%. Cả hai con số đều đã trừ phí. Có nên kết luận A tốt hơn không?

??? proof "Đáp án"
    Chưa. Một năm chỉ là một mẫu. Cần xem nhiều năm, xem A có chịu rủi ro lớn hơn không. Năm sau, A vẫn trừ 2% dù thắng hay thua, còn phần thắng thì không chắc sẽ lặp lại.

**Câu 3.** Một người nói: "DCA thì không bao giờ lỗ". Đưa ra một ví dụ để phản bác.

??? proof "Đáp án"
    Hàng thứ hai ở bảng mục 8: giá 10, 15, rồi 10. Bỏ vào 9 triệu, còn 8 triệu. Chỉ cần giá cuối thấp hơn giá mua bình quân là lỗ.

## 14. Phần thêm cho ai muốn chạy code

```python
for phi in (0, 0.0065, 0.01, 0.02):  # bảng ở mục 6
    print(f"phí {100 * phi:.2f}%: {100 * (1.08 - phi) ** 20:.0f} triệu")


def mua_deu(gia, moi_thang=3000):  # nghìn đồng
    so_phan = sum(moi_thang / g for g in gia)
    return moi_thang * len(gia), so_phan * gia[-1]


print("xuống rồi lên:", mua_deu([10, 5, 10]))
print("lên rồi xuống:", mua_deu([10, 15, 10]))
```

Chạy `uv run python scripts/tai_du_lieu.py` để lấy giá theo tháng, nằm ở `du-lieu/tai-ve/gia-cuoi-thang.csv`. Thử tính lại con số 70 triệu ở mục 8, rồi đổi tháng bắt đầu xem kết quả thay đổi ra sao.

---

Tiếp theo trong đường nhanh: [Bài B7. Vàng](07-vang.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
