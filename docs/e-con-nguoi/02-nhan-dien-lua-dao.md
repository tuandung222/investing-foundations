# E2. Nhận diện lừa đảo

!!! abstract "Học xong bài này"
    - Đi qua một vụ lừa từ tin nhắn đầu tiên tới lúc mất tiền, và thấy từng bước được tính trước ra sao.
    - Có sáu dấu hiệu để dừng lại, và một phép tính làm lộ những lời hứa vô lý.
    - Biết tra ở đâu trước khi chuyển tiền, và làm gì trong những giờ đầu nếu đã lỡ chuyển.

    **Phần E:** bài 2 trong 4. **Thời gian đọc:** khoảng 15 phút. **Cần biết trước:** trang [Kênh nào hợp pháp ở Việt Nam](../phap-ly.md).

## 1. Một câu hay nghe

> "Lãi 1% một ngày thôi, không nhiều đâu. Rút lúc nào cũng được, chị rút thử rồi."

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Bỏ 10 triệu, lãi 1% một ngày, lãi nhập vào gốc. Sau một năm thành bao nhiêu?
    2. Rút thử được tiền rồi thì có chắc là thật không?

## 2. Phép tính 1% một ngày

1% một ngày nghe rất nhỏ. Bấm máy:

$$
10\times1{,}01^{365}\approx378\text{ triệu}.
$$

10 triệu thành **378 triệu sau một năm**. Năm thứ hai thành 14 tỷ. Năm thứ ba thành gần 540 tỷ. Người nắm được cách làm đó không cần đi rủ ai. Họ chỉ cần vay 10 triệu rồi ngồi chờ ba năm.

Đổi mọi lời hứa ra một năm là cách nhanh nhất để thấy nó vô lý:

| Lời hứa | Một năm, lãi nhập gốc | So với tiết kiệm khoảng 7% |
|---|---:|---|
| 0,5% một ngày | $+517\%$ | hơn 70 lần |
| 1% một ngày | $+3.678\%$ | hơn 500 lần |
| 5% một tháng | $+80\%$ | hơn 11 lần |
| 3% một tháng | $+43\%$ | hơn 6 lần |

Nhà đầu tư nổi tiếng Warren Buffett kiếm được khoảng 20% một năm trong nhiều chục năm, và được coi là huyền thoại.

## 3. Một vụ lừa, từng bước

*(Ví dụ giả định, ghép từ các bước mà Bộ Công an đã mô tả trong cảnh báo về nhóm chat đầu tư chứng khoán.)*

| Ngày | Chuyện xảy ra | Bên kia đang làm gì |
|---|---|---|
| 1 | Có người gọi, tự nhận là nhân viên một công ty chứng khoán lớn, mời A vào nhóm học miễn phí | Mượn uy tín của một cái tên thật |
| 3 | Nhóm có 200 người. "Thầy" giảng khá hay, không bán gì | Tạo thói quen, tạo lòng tin |
| 10 | Nhiều người trong nhóm khoe lãi, đăng ảnh tài khoản | Phần lớn là tài khoản giả, do cùng một nhóm điều khiển |
| 14 | A được mời mua "cổ phiếu nội bộ giá rẻ", qua một app riêng. Nạp 5 triệu | App do họ viết ra. Con số trên màn hình do họ gõ |
| 17 | App báo lãi 1 triệu. A **rút thử 2 triệu, tiền về thật** | Trả 2 triệu để lấy lòng tin, giống như thả mồi |
| 20 | A nạp thêm 200 triệu | Đây là lúc họ chờ |
| 35 | App báo 480 triệu. Rút không được: "sai nội dung chuyển khoản, nạp 40 triệu để mở khóa" | Con số 480 triệu không tồn tại. Họ lấy thêm được đồng nào hay đồng đó |
| 36 | Rồi tới "đóng thuế 10%" | Như trên |
| 40 | Nhóm biến mất, số điện thoại không liên lạc được | |
| 50 | Có "luật sư" nhắn: lấy lại tiền giúp, phí 15 triệu | **Lừa lần hai**, nhiều khi vẫn là nhóm cũ |

Đáp án cho câu đoán thứ hai: rút thử được **không chứng minh gì cả**. Họ trả 2 triệu để lấy 200 triệu.

## 4. Trả lãi bằng tiền của người sau

Có loại lừa không cần app giả. Tiền lãi trả thật, đều đặn, có khi vài năm. Nó lấy từ tiền gốc của người vào sau, gọi là **mô hình Ponzi**.

*(Ví dụ giả định.)* A góp 100 triệu, mỗi tháng nhận 10 triệu "lợi nhuận". Sau sáu tháng A đã cầm 60 triệu, tin hẳn, và góp thêm 300 triệu. Tháng thứ bảy, công ty biến mất. Nhìn lại thì 60 triệu kia chỉ là một phần của 100 triệu mà A đã đưa.

Vì sao nó **chắc chắn** sập? Mỗi người vào đem theo 100 triệu, và mỗi tháng phải trả cho mỗi người 10 triệu. Không có việc kinh doanh nào ở dưới. Vậy mỗi tháng phải có thêm số người mới bằng 10% số người đang có:

| Sau | Số người cần có, bắt đầu từ 10 người |
|---|---:|
| 1 năm | 31 |
| 5 năm | khoảng 3.000 |
| 10 năm | khoảng 930.000 |
| 15 năm | khoảng 280 triệu, gấp gần ba lần dân số Việt Nam |

Không ai cần phát hiện ra gian lận. Chỉ cần tới lúc hết người để rủ, hoặc có nhiều người cùng rút.

**Vụ hay được gọi là lớn nhất** là của Bernard Madoff ở Mỹ, sập tháng 12/2008. Trên giấy, khách của ông có khoảng 65 tỷ USD. Phần lớn là lãi ghi khống. Tiền gốc mất thật vào khoảng 17,5 tới 20 tỷ USD. Dấu hiệu không nằm ở chỗ lãi cao, mà ở chỗ **lãi quá đều**: một quỹ rót tiền cho ông báo lãi khoảng 15% một năm, và trong 139 tháng chỉ có 4 tháng lỗ, tháng tệ nhất lỗ 0,55%. Cùng khoảng thời gian như vậy, thị trường chứng khoán có rất nhiều tháng lỗ. Một người trong nghề đã gửi cảnh báo cho cơ quan quản lý từ năm 2000, mà không được xử lý tới nơi.

## 5. Sáu dấu hiệu

| | Dấu hiệu | Vì sao đáng ngờ |
|---|---|---|
| 1 | Cam kết lãi cố định và cao, "không rủi ro", hoặc hứa bù lỗ | Lãi cao luôn đi kèm khả năng mất. Ai biết chắc thì không cần tiền của bạn |
| 2 | Bị giục: "còn hai suất", "hết hôm nay" | Để bạn không kịp hỏi ai và tra cứu |
| 3 | Tiền chuyển vào tài khoản cá nhân, hoặc một công ty lạ | Công ty có phép nhận tiền vào tài khoản mang tên họ |
| 4 | App tải từ đường link người ta gửi, không có trong App Store hay Google Play, hoặc trang web chỉ khác trang thật một chữ | Số dư trong đó là do họ gõ |
| 5 | Muốn rút thì phải **nạp thêm** | Không nơi thật nào đòi nạp tiền để được rút tiền. Thuế và phí được trừ thẳng vào số tiền rút |
| 6 | Được hoa hồng khi rủ thêm người | Tiền của người sau đang nuôi người trước |

Chỉ cần **một** dấu hiệu là đủ để dừng lại và tra. Gặp dấu hiệu 5 thì coi như chắc chắn.

**Giọng nói và khuôn mặt cũng giả được.** Công an đã cảnh báo về cuộc gọi video dùng deepfake, tức hình và tiếng do máy tạo ra. Người quen gọi mượn tiền gấp thì cúp máy, rồi gọi lại bằng số mình đã lưu từ trước.

**Người rủ có thể là người thân.** Họ rút được tiền thật, tin thật, và rủ mình vì thương mình. Lòng tốt của họ không làm cái app thật hơn.

## 6. Những chiêu hay gặp ở Việt Nam

| Chiêu | Điều cần biết |
|---|---|
| Sàn forex, vàng thế giới, "vốn 100 đô đánh 10.000 đô" | Ngân hàng Nhà nước cho biết **chưa cấp phép cho sàn forex nào** ([trang Pháp lý](../phap-ly.md)) |
| Sàn đoán giá lên xuống trong 30 giây | Không được cấp phép, và đã có vụ bị xử là đánh bạc ([bài E4](04-kenh-trai-phep-va-an-tu.md)) |
| Nhóm "phím hàng", bán cổ phiếu "nội bộ" | Không có cổ phiếu nội bộ giá rẻ dành cho người lạ. Hoặc là app giả, hoặc bạn là người mua để họ bán |
| Giả danh công ty chứng khoán, giục liên kết VNeID trước 31/12/2026 | Hạn này có thật, nên kẻ gian lợi dụng. Chỉ làm trong app chính thức của công ty mình đang dùng |
| Trái phiếu, "hợp đồng hợp tác đầu tư" lãi cao | Bán cho bạn không đúng điều kiện thì quyền lợi cũng khác hẳn ([bài B3](../b-cac-kenh/03-trai-phieu-doanh-nghiep.md)) |
| Coin mới, "nhân 10 tài khoản" | Xem ba câu hỏi ở [bài B11](../b-cac-kenh/11-ethereum-stablecoin.md) |
| "Lấy lại tiền bị lừa" | Trò lừa lần hai |

**Mất bao nhiêu tiền?** Con số khác nhau nhiều tùy nguồn. Năm 2024, cơ quan an ninh mạng của Bộ Công an nêu hơn 6.000 vụ lừa đảo trên mạng, thiệt hại hơn 12.000 tỷ đồng. Năm 2025, có nơi dẫn gần 5.000 tỷ, có nơi dẫn hơn 8.000 tỷ. Sáu tháng đầu 2026 là 959 vụ, khoảng 1.500 tỷ. Đây là mọi loại lừa trên mạng, và chỉ gồm những vụ được trình báo.

## 7. Kiểm tra trước khi chuyển tiền

**Ba bước ở [trang Pháp lý](../phap-ly.md)**: tìm tên công ty, tra tên đó ở trang của cơ quan cấp phép, xem tên người nhận tiền. Thêm vài công cụ:

| Công cụ | Làm được gì |
|---|---|
| **nTrust**, app miễn phí của Hiệp hội An ninh mạng quốc gia | Tra số điện thoại, đường link, số tài khoản |
| **chongluadao.vn**, dự án cộng đồng | Tra đường link, có tiện ích cho trình duyệt |
| Cảnh báo trong **app ngân hàng** (hệ thống SIMO) | Báo khi tài khoản nhận đang bị nghi ngờ. Tới 20/12/2026 đã cảnh báo cho hơn 8,9 triệu lượt khách, khoảng 3,6 triệu lượt dừng lại |
| Tổng đài **156**, tin nhắn **5656** | Báo cuộc gọi, tin nhắn nghi lừa đảo |

Các công cụ này tra trong một **danh sách đã bị báo cáo**. "Không tìm thấy" chỉ có nghĩa là chưa ai báo. Nó không có nghĩa là an toàn.

Và một cách không cần công cụ: **kể cho một người khác nghe** trước khi chuyển. Nếu bên kia dặn đừng nói với ai, thì đó là dấu hiệu thứ bảy.

## 8. Những giờ đầu sau khi lỡ chuyển

1. **Dừng chuyển.** Không nạp thêm để "cứu" số đã nạp.
2. **Gọi ngay cho ngân hàng** của mình, số in ở mặt sau thẻ, yêu cầu tra soát và phong tỏa giao dịch. Làm trong vài phút đầu thì còn hy vọng, để tới hôm sau thì tiền thường đã đi qua nhiều tài khoản khác.
3. **Đổi mật khẩu, khóa thẻ** nếu đã đưa thông tin hoặc đã cài app lạ.
4. **Giữ mọi thứ:** tin nhắn, đường link, số tài khoản nhận, biên lai. Chụp lại trước khi họ xóa nhóm.
5. **Trình báo công an** nơi mình ở. App VNeID cũng có mục kiến nghị, phản ánh về an ninh trật tự, nhưng không thay cho đơn trình báo.
6. **Bỏ qua mọi lời "lấy lại tiền giúp".**

Bị lừa không phải vì dốt. Kịch bản ở mục 3 được một nhóm làm toàn thời gian viết ra, thử trên hàng nghìn người, và chỉ giữ lại những câu có tác dụng. Nói cho người nhà biết sớm, vì im lặng là thứ giúp họ lấy thêm được lần nữa.

## 9. Liên hệ với data science

- **Người khoe lãi là mẫu bị chọn.** Bạn thấy 50 ảnh lãi. Bạn không thấy mẫu số, và cũng không biết 50 ảnh đó có phải do một người làm ra.
- **Lãi quá đều là một điểm bất thường** cũng đáng ngờ như lãi quá cao. Chỉ cần đặt hai cột cạnh nhau: lãi hằng tháng của Madoff, và lãi hằng tháng của thị trường. Độ dao động gần bằng 0 trong khi tài sản nói là đang giữ thì dao động mạnh, vậy có gì đó không khớp.
- **Danh sách đen có recall thấp.** Tài khoản mới mở hôm qua chưa có trong danh sách. Muốn bắt sớm thì phải nhìn hành vi, xem [bài G11](../g-bai-toan/11-gian-lan.md).

## 10. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Đổi lời hứa ra một năm. 1% một ngày là 38 lần một năm, không ai có được.
    2. Rút thử được không chứng minh gì. Phải nạp thêm mới rút được thì chắc chắn là lừa.
    3. Lỡ chuyển rồi thì gọi ngân hàng ngay trong phút đó, rồi trình báo công an. Đừng trả tiền cho người hứa lấy lại giúp.

**Một câu để góp chuyện:** "1% một ngày thì 10 triệu thành 378 triệu sau một năm. Làm được vậy thật thì họ rủ mình làm gì."

## 11. Tự kiểm tra

**Câu 1.** Một nơi hứa 2% một tuần, lãi nhập gốc. Một năm có 52 tuần. Tương đương bao nhiêu phần trăm một năm?

??? proof "Đáp án"
    $1{,}02^{52}\approx2{,}80$, tức lãi khoảng 180% một năm. Gấp hơn hai mươi lần tiết kiệm.

**Câu 2.** Bạn góp 50 triệu, mỗi tháng được trả 5 triệu, đã nhận bảy tháng. Bạn đang lãi 35 triệu phải không?

??? proof "Đáp án"
    Chưa. Bạn đã đưa 50 và nhận lại 35, nên còn thiếu 15 triệu mới hòa. Nếu đây là Ponzi thì 35 triệu đó là một phần tiền gốc của chính bạn, hoặc của người vào sau. Tiền nhận từ người khác bị lừa còn có thể phải trả lại.

**Câu 3.** App báo số dư 300 triệu, muốn rút phải đóng "thuế thu nhập 10%" là 30 triệu vào tài khoản một cá nhân. Có mấy điểm sai?

??? proof "Đáp án"
    Ít nhất ba. Thuế và phí thật được trừ vào số tiền rút, không bắt nạp thêm. Thuế không nộp vào tài khoản cá nhân. Và người bán hàng thật không giữ tiền của khách để đòi thêm tiền.

## 12. Phần thêm cho ai muốn chạy code

Đoạn này mô phỏng một Ponzi: mỗi người vào góp 100 triệu, rồi mỗi tháng nhận 10 triệu. Trong ba năm đầu, số người mới tăng 10% mỗi tháng. Từ năm thứ tư, số người mới **vẫn đông như cũ**, chỉ là không tăng thêm nữa.

```python
nguoi, quy = 0.0, 0.0
for thang in range(1, 121):
    moi = 10 * 1.1 ** min(thang, 36)
    quy += 100 * moi - 10 * nguoi  # người mới góp vào, trừ tiền trả cho người cũ
    nguoi += moi
    if thang % 12 == 0:
        print(f"tháng {thang}: {nguoi:,.0f} người, trong quỹ còn {quy:,.0f} triệu")
    if quy < 0:
        print(f"tháng {thang}: hết tiền, {nguoi:,.0f} người cùng mất")
        break
```

Suốt ba năm, quỹ mỗi ngày một đầy hơn và ai cũng được trả đúng hẹn. Rồi chỉ cần **ngừng tăng**, vài tháng sau là hết sạch. Vì vậy câu "họ trả đều ba năm nay rồi" không phải là bằng chứng.

---

Tiếp theo: [Bài E3. Những cú sập được nhắc mãi](03-nhung-cu-sap.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
