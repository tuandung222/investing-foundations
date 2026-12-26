# C7. Sàn crypto, ví và khóa

!!! abstract "Học xong bài này"
    - Giải thích được "not your keys, not your coins" bằng lời của mình.
    - Hiểu khóa riêng, khóa công khai, địa chỉ và 12 từ khôi phục liên quan với nhau thế nào.
    - Biết để coin trên sàn thì mất kiểu gì, tự giữ thì mất kiểu gì.

    **Thời gian đọc:** khoảng 14 phút. **Cần biết trước:** [bài B10](../b-cac-kenh/10-bitcoin.md).

*Nhắc lại: blockchain là một cuốn sổ chung, ghi địa chỉ nào có bao nhiêu coin. Ai có khóa riêng của địa chỉ thì chuyển được coin ở đó. Bài này đi vào chi tiết. Bài để hiểu, không hướng dẫn mua. Tình trạng pháp lý ở mục 9.*

## 1. Một câu hay nghe

> "Để coin trên sàn làm gì? Not your keys, not your coins."

Dịch ra: không giữ khóa thì coin không phải của bạn.

!!! predict "Đoán thử trước khi đọc tiếp"
    1. App của sàn ghi bạn có 0,1 bitcoin. Trên blockchain, số đó đang nằm ở địa chỉ của ai?
    2. Bạn tự giữ ví, ghi 12 từ khôi phục ra giấy. Nhà cháy, mất cả điện thoại lẫn tờ giấy. Gọi cho ai để lấy lại?

## 2. Thứ mà ví giữ

Tên "ví" làm người ta hiểu nhầm. Nếu quen pandas, cuốn sổ chung có thể hình dung là một bảng hai cột:

| `dia_chi` | `so_du` |
|---|---:|
| `bc1q…a7` | 0,5 |
| `bc1q…k2` | 0,1 |
| `bc1q…z9` | 12.000 |

*(Ví dụ giả định. Sổ thật của bitcoin ghi từng lần chuyển thay vì số dư, nhưng cộng lại ra như bảng này.)*

Bảng này có hàng nghìn bản sao trên khắp thế giới, và ai cũng đọc được. Coin **luôn nằm trong bảng**, không nằm trong điện thoại của bạn.

Vậy ví giữ gì? Giữ **khóa**: thứ chứng minh bạn được quyền chuyển coin ra khỏi địa chỉ `bc1q…k2`. Mất điện thoại mà còn khóa thì cài lại trên máy khác, coin vẫn còn. Mất khóa thì dòng đó vẫn nằm trong bảng, ai cũng thấy, và **không ai chuyển đi được nữa**, kể cả bạn.

## 3. Khóa riêng, khóa công khai, địa chỉ

![Từ 12 tới 24 từ khôi phục tạo ra khóa riêng, từ khóa riêng tạo ra khóa công khai, rồi tới địa chỉ ví. Hai cái đầu phải giữ kín, hai cái sau cho người khác xem được](../assets/c7-khoa.svg)

| | Giống như | Cho người khác xem được không |
|---|---|---|
| **Địa chỉ** | Số tài khoản, để nhận tiền | Được |
| **Khóa công khai** (*public key*) | Mẫu chữ ký lưu ở ngân hàng, để người khác kiểm tra | Được |
| **Khóa riêng** (*private key*) | Cây bút duy nhất ký ra được chữ ký đó | **Không bao giờ** |

Dòng cuối nhắc tới chữ ký. Muốn chuyển coin, ví dùng khóa riêng để tạo ra một đoạn mã gắn với đúng lệnh chuyển đó. Việc này gọi là **ký**. Người khác dùng khóa công khai để kiểm tra đoạn mã, mà không cần thấy khóa riêng. Đổi một chữ trong lệnh là chữ ký hết khớp.

Vì sao biết địa chỉ mà không suy ra được khóa riêng? Vì có những phép tính **đi xuôi rất dễ, đi ngược rất khó**.

*(Ví dụ giả định, số nhỏ cho dễ thấy.)* Lấy số bí mật của bạn là 271.828. Tính 5 mũ 271.828, chia cho 1.000.003, lấy phần dư. Máy tính làm xong ngay, ra **999.254**. Bạn đưa số 999.254 cho mọi người.

Giờ ai muốn tìm số bí mật thì phải thử: 5 mũ 0, mũ 1, mũ 2… Thử lần lượt thì tới lần thứ **271.829** mới trúng.

Với số nhỏ thì máy vẫn thử được. Khóa thật thì lớn tới mức có ít nhất $2^{128}$ khả năng. Mỗi giây thử một nghìn tỷ khóa thì cũng cần khoảng **10 tỷ tỷ năm**. Vì vậy kẻ trộm không ngồi đoán khóa. Họ làm cách rẻ hơn nhiều: **lừa bạn đưa ra**.

## 4. Mười hai từ khôi phục

Khóa riêng là một dãy số rất dài, chép tay dễ sai. Nên ví làm theo chiều khác. Nó tạo ra một số ngẫu nhiên, viết số đó thành 12 tới 24 từ tiếng Anh thông thường, lấy từ một danh sách 2.048 từ. Rồi mọi khóa riêng của bạn được tính ra từ các từ này. Tên gọi là **cụm từ khôi phục** (*seed phrase*).

Phần mềm nào theo cùng chuẩn cũng tính lại được y như vậy. Nên có hai hệ quả:

- Còn 12 từ thì mất điện thoại không sao.
- Ai đọc được 12 từ thì **lấy được hết**, từ bất kỳ đâu, không cần điện thoại của bạn, không cần mật khẩu mở app của bạn. *(Trừ khi bạn đã tự đặt thêm một cụm mật khẩu phụ cho các từ này.)*

Vì vậy đừng chụp màn hình, đừng lưu vào ghi chú trên mạng, đừng gõ vào trang web nào. Không có nhân viên hỗ trợ nào cần tới 12 từ của bạn. Ai hỏi thì đó là lừa đảo.

Và đáp án cho câu đoán thứ hai: **không gọi được cho ai cả**. Không có công ty nào đứng sau cuốn sổ chung. Đó là cái giá của việc không phải tin ai.

## 5. Coin gửi trên sàn

Giả sử A có 0,1 bitcoin gửi ở một sàn. Sàn không mở cho A một dòng riêng trên blockchain. Họ ghi vào **cơ sở dữ liệu của họ**.

*(Ví dụ giả định.)* Một sàn có bốn khách:

| Sổ của sàn | | Trên blockchain | |
|---|---:|---|---:|
| A | 0,1 | Địa chỉ của sàn | 10 |
| B | 2 | | |
| C | 3 | | |
| D | 4,9 | | |
| **Sàn nợ khách** | **10** | **Sàn đang giữ** | **10** |

Đáp án cho câu đoán thứ nhất: trên blockchain, 0,1 bitcoin của A nằm ở địa chỉ **của sàn**. A có một **lời hứa** là sàn sẽ trả khi A yêu cầu.

Bây giờ sàn lấy 7 bitcoin đi làm việc khác và thua hết. Bên phải còn 3. Bên trái vẫn ghi 10. App của A vẫn hiện 0,1, không có gì khác thường. Chỉ khi nhiều người cùng rút thì mới lộ. Đó là chuyện của FTX ở [bài B10](../b-cac-kenh/10-bitcoin.md).

Sau vụ đó nhiều sàn công bố **bằng chứng dự trữ** (*proof of reserves*): cho người ngoài kiểm tra số coin họ đang giữ. Bản sơ sài chỉ có cột phải. Bản làm kỹ có cả cột trái, tức tổng số đang nợ khách, và cho từng khách kiểm tra số dư của mình có được cộng vào không. Nhưng cả hai đều chỉ chụp ở **một thời điểm**, và khó cho biết sàn có đang nợ ai khác hay không. Có thì tốt hơn không, nhưng chưa phải bảo hiểm.

## 6. Vụ Binance ngày 29/10/2026

Đây là vụ trộm crypto lớn nhất từ trước tới nay, khoảng **6,3 tỷ USD**. Phần lớn số tiền đi ra trong khoảng 20 phút.

Điều đáng học là **cách làm**. Theo điều tra ban đầu:

1. Kẻ tấn công lập một công ty khởi nghiệp giả, có người tuyển dụng thật.
2. Họ mời một kỹ sư của Binance phỏng vấn. Trong vòng phỏng vấn, người này tải về một chương trình có mã độc.
3. Từ máy đó, họ lợi dụng một công cụ AI nội bộ để vào máy của hai nhân viên khác, có người trong đội vận hành ví, và lấy được một quyền truy cập quan trọng.
4. Chín ngày sau, họ dùng quyền đó để bắt hệ thống của sàn ký các lệnh chuyển tiền, không qua quy trình rút thông thường.

Binance cho biết chưa thấy dấu hiệu khóa riêng bị lộ. Nếu đúng vậy thì két không bị phá: kẻ trộm đứng sau quầy và **ra lệnh cho người giữ két mở**. FBI cho rằng nhóm này thuộc Triều Tiên. Triều Tiên phủ nhận.

Khách của sàn thì sao?

| Ngày | Chuyện gì |
|---|---|
| 29/10 | Sàn ngừng cho rút tiền, hứa bù toàn bộ |
| 31/10 | Sàn nói đã mua bù lại 90% số tài sản bị mất, 10% còn lại sẽ bù tiếp |
| Từ 1/11 | Mở rút dần |
| 26/11 | Gỡ hết hạn chế, trừ vài mạng đang bảo trì |

*(Có nhiều blockchain khác nhau, như của bitcoin, của ethereum ([bài B11](../b-cac-kenh/11-ethereum-stablecoin.md)). Mỗi cái gọi là một **mạng**.)*

Theo lời Binance, khách không mất tiền. Nhưng việc rút tiền bị ngừng rồi mở lại dần, tới **gần bốn tuần** sau mới bình thường. Và việc được bù phụ thuộc vào một chuyện: sàn đủ tiền **và** muốn trả. Sàn nhỏ hơn thì chưa chắc.

*(Ngày 25/12/2026, sàn Coinbase ở Mỹ cũng xác nhận bị trộm do một lỗi phần mềm. Các bên theo dõi ước khoảng 80 tới 86 triệu USD, còn Coinbase chưa xác nhận con số này. Coinbase nói tiền của khách không bị ảnh hưởng. Lúc viết bài, vụ này mới có thông tin ban đầu.)*

## 7. Rủi ro khi tự giữ khóa

Tự giữ khóa thì không lo sàn sập. Nhưng bạn thành người duy nhất chịu trách nhiệm. Năm 2026, Chainalysis ước ví cá nhân bị trộm hơn **1,3 tỷ USD**, với gần **105.000** nạn nhân. Con số thật có lẽ còn cao hơn, vì nhiều người bị mất mà không báo.

Các kiểu mất hay gặp:

| Kiểu | Diễn ra thế nào |
|---|---|
| **Lộ 12 từ** | Gõ vào trang web giả, hoặc cài phải ví giả |
| **Ký nhầm** (*approval phishing*) | Bấm "đồng ý" trên một trang lạ. Thứ bạn ký là giấy phép cho họ rút coin của bạn về sau |
| **Địa chỉ na ná** (*address poisoning*) | Kẻ gian gửi cho bạn một khoản rất nhỏ từ địa chỉ giống địa chỉ bạn hay dùng, chờ bạn chép nhầm từ lịch sử |
| **Gửi sai chỗ** | Sai địa chỉ, hoặc gửi trên mạng mà bên nhận không dùng. Không có nút hoàn tác |
| **Mất khóa** | Hỏng máy, mất giấy, hoặc qua đời mà người nhà không biết |

Người ta giảm rủi ro bằng cách tách ví: **ví nóng** (*hot wallet*) là app có nối mạng, để số ít hay dùng. **Ví lạnh** (*cold wallet*) giữ khóa trong thiết bị không nối mạng, để số nhiều ít đụng tới. Thiết bị giữ kín được khóa, nhưng không cứu được nếu chính bạn bấm ký vào lệnh sai.

## 8. So sánh hai cách giữ coin

| | Để trên sàn | Tự giữ khóa |
|---|---|---|
| Ai giữ khóa | Sàn | Bạn |
| Quên mật khẩu | Gọi hỗ trợ, làm lại được | 12 từ mất là hết |
| Bạn phải tin ai | Sàn trung thực, đủ tiền, giữ khóa giỏi | Chính bạn, và phần mềm ví |
| Mất vì | Sàn sập, bị trộm, bị ngừng rút, khóa tài khoản | Bị lừa ký, lộ hoặc mất 12 từ, gửi nhầm |
| Mất rồi thì | Có thể được bù, hoặc xếp hàng chờ tòa | Gần như không lấy lại được |

Không có cột nào an toàn hẳn. Câu "not your keys, not your coins" đúng, nhưng mới là một nửa. Nửa còn lại: **giữ khóa rồi thì lỗi của mình cũng là mình chịu**.

Bạn cũng sẽ nghe **DEX** (*sàn phi tập trung*): nơi hai bên đổi coin trực tiếp qua một chương trình chạy ngay trên blockchain (bài B11 gọi là hợp đồng thông minh), không gửi coin cho sàn giữ. Đỡ được rủi ro sàn ôm tiền chạy. Đổi lại là rủi ro chương trình có lỗi, và ký nhầm như ở mục 7. Ở Việt Nam, đổi coin qua DEX cũng là giao dịch không qua đơn vị được cấp phép (mục 9). Repo này giải thích từ này để bạn hiểu khi nghe, không gợi ý dùng.

## 9. Pháp lý ở Việt Nam

*Tra ngày 26/12/2026.*

- Việt Nam đang thí điểm thị trường tài sản mã hóa theo Nghị quyết 05/2025/NQ-CP. Tới tháng 12/2026 có 5 doanh nghiệp đã qua vòng xét hồ sơ ban đầu, **chưa đơn vị nào được cấp phép**.
- Quy định phạt đã có: 15 đến 25 triệu đồng với cá nhân trong nước giao dịch không qua đơn vị được cấp phép. Nghị quyết 05 còn ghi: tùy mức độ, vi phạm có thể bị truy cứu trách nhiệm hình sự. Nhưng việc xử lý chỉ tính từ sáu tháng sau khi đơn vị đầu tiên có giấy phép.
- Khi có sàn được cấp phép, họ phải **tách tiền và coin của khách khỏi của mình**. Đó đúng là chỗ FTX đã làm sai.
- Còn bây giờ, sàn nước ngoài sập hoặc khóa tài khoản thì rất khó đòi lại. Bị lừa thì vẫn trình báo công an được.

Từng mốc nằm ở trang [Kênh nào hợp pháp ở Việt Nam](../phap-ly.md), mục 4.

## 10. Liên hệ với data science

- **Blockchain là một đồ thị công khai.** Mỗi địa chỉ là một nút, mỗi lần chuyển là một cạnh có hướng, có số tiền và thời gian. Hiếm có loại dữ liệu tài chính nào mở như vậy.
- **Gom địa chỉ về cùng một chủ** là bài toán *entity resolution*. Con số "105.000 nạn nhân" ở trên thật ra là số **cụm địa chỉ**, không phải số người đếm từng người.
- **Phát hiện bất thường theo thời gian thực.** Phần lớn 6,3 tỷ USD đi ra trong khoảng 20 phút. Cảnh báo sau một giờ thì phần lớn tiền đã rời sàn. Nhưng báo nhanh vẫn có ích: trong khoảng bốn giờ rưỡi đầu, các bên phát hành stablecoin và vận hành mạng đã đóng băng được khoảng 2,7 tỷ USD. Đây là chỗ mà tốc độ và một ngưỡng chặn đơn giản đáng giá hơn một model phức tạp chạy cuối ngày.
- **Người viết code cũng là mục tiêu.** Một buổi phỏng vấn giả, kèm một chương trình phải tải về, là cách họ vào được Binance. Bạn làm data, máy có quyền truy cập dữ liệu công ty, nên cách này nhắm đúng vào nghề của bạn. Chạy code lạ thì chạy trong máy ảo, không chạy trên máy công ty.

## 11. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Coin nằm trên cuốn sổ chung. Ví chỉ giữ khóa, và ai có khóa hoặc 12 từ thì lấy được coin.
    2. Coin trên sàn là một lời hứa trả. Nó tốt ngang với sự trung thực và số tiền của sàn.
    3. Tự giữ thì hết phải tin sàn, nhưng mất hay bị lừa thì không ai cứu.

**Một câu để góp chuyện:** "Theo điều tra ban đầu thì vụ Binance không phải do lộ khóa. Họ lừa một kỹ sư đi phỏng vấn, rồi ra lệnh rút tiền từ chính hệ thống của sàn."

## 12. Tự kiểm tra

**Câu 1.** Một người nói: "Mình cài ví trên điện thoại rồi, điện thoại hỏng thì coin mất theo." Đúng không?

??? proof "Đáp án"
    Không, nếu còn 12 từ. Coin nằm trên sổ chung. Cài ví trên máy khác, nhập lại 12 từ là thấy lại. Mất cả 12 từ thì mới mất.

**Câu 2.** Sàn chỉ công bố một điều: họ đang giữ 100.000 bitcoin. Còn thiếu thông tin gì để biết sàn có đủ tiền trả khách?

??? proof "Đáp án"
    Thiếu số sàn **đang nợ khách** (và nợ người khác). Giữ 100.000 mà nợ khách 120.000 thì vẫn thiếu. Và cần biết số đó có phải mượn tạm lúc chụp hay không.

**Câu 3.** Bạn vào một trang để "nhận coin miễn phí". Trang chỉ yêu cầu bấm ký, không hỏi 12 từ. Vậy là an toàn?

??? proof "Đáp án"
    Không. Thứ bạn ký có thể là giấy phép cho họ rút coin của bạn. Không cần 12 từ vẫn mất.

## 13. Phần thêm cho ai muốn chạy code

```python
# Đồ chơi để hiểu ý tưởng, không dùng để giữ tiền thật.
CO_SO, SO_NGUYEN_TO = 5, 1_000_003


def cong_khai(bi_mat):
    return pow(CO_SO, bi_mat, SO_NGUYEN_TO)  # đi xuôi: xong ngay


def doan_nguoc(so_cong_khai):
    gia_tri, thu = 1, 0
    while gia_tri != so_cong_khai:  # đi ngược: phải thử lần lượt
        gia_tri, thu = gia_tri * CO_SO % SO_NGUYEN_TO, thu + 1
    return thu, thu + 1


cua_minh = cong_khai(271_828)
print("đưa cho mọi người:", cua_minh)
print("số bí mật tìm lại được, số lần thử:", doan_nguoc(cua_minh))
print(f"2^128 khóa, mỗi giây thử 10^12: {2**128 / 1e12 / (365.25 * 24 * 3600):.1e} năm")

# Sàn: sổ của sàn và số coin thật là hai chuyện khác nhau
no_khach = {"A": 0.1, "B": 2, "C": 3, "D": 4.9}
dang_giu = 10 - 7
for ten, muon_rut in no_khach.items():
    tra = min(muon_rut, dang_giu)
    dang_giu -= tra
    print(ten, "đòi", muon_rut, "nhận", round(tra, 2))
```

Đổi thứ tự khách trong `no_khach`. Ai nhận được đủ, ai không?

??? proof "Đáp án"
    Theo thứ tự trong code: A và B nhận đủ, C nhận 0,9, D không nhận được gì. Đưa D lên đầu thì D nhận 3 và ba người kia trắng tay. Ai rút trước thì được. Đó là lý do khi có tin đồn, người ta đua nhau rút.

---

Hết phần C. Tiếp theo: [Bài D1. Đọc báo cáo tài chính](../d-dat-hay-re/01-bao-cao-tai-chinh.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
