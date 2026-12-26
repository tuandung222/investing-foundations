# C6. Dòng vốn ngoại và chuyện nâng hạng

!!! abstract "Học xong bài này"
    - Giải thích được "Việt Nam được nâng hạng" nghĩa là gì, và ai là người xếp hạng.
    - Tự ước lượng số tiền các quỹ chỉ số phải mua, rồi so với số khối ngoại đã bán.
    - Hiểu vì sao tin tốt chính thức xảy ra mà giá vẫn có thể giảm.

    **Thời gian đọc:** khoảng 13 phút. **Cần biết trước:** [bài C2](02-ai-tren-thi-truong.md), [bài B6](../b-cac-kenh/06-quy-mo-etf.md). Nên đọc [bài C5](05-lai-suat-fed.md).

*Nhắc lại: mua ròng là mua trừ bán (bài C2). Quỹ chỉ số là quỹ mua y theo một danh sách cổ phiếu có sẵn (bài B6). Tin đã ai cũng biết thì thường đã nằm trong giá (bài C5).*

## 1. Một câu hay nghe

> "Nâng hạng rồi mà sao cứ rơi hoài? Hồi trước ai cũng bảo tây sẽ vào ào ào mà."

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Nâng hạng có hiệu lực ngày 21/9/2026. Từ hôm đó tới 24/12, khối ngoại mua ròng hay bán ròng?
    2. Trong đợt đầu tiên, các quỹ chỉ số phải mua khoảng bao nhiêu tiền cổ phiếu Việt Nam: 5, 50 hay 500 nghìn tỷ đồng?

## 2. Các nhóm thị trường

**FTSE Russell** là một công ty ở Anh chuyên làm chỉ số chứng khoán. **MSCI** là một công ty tương tự ở Mỹ. Họ xếp các nước vào nhóm:

| Nhóm của FTSE Russell | Hiểu nôm na |
|---|---|
| Phát triển (*developed*) | Mua bán dễ, luật chơi rõ, vào ra tự do |
| Mới nổi (*emerging*), chia hai bậc: tiên tiến và thứ cấp | Lớn, vào ra được, còn vài chỗ vướng |
| Cận biên (*frontier*) | Nhỏ, hoặc nhà đầu tư nước ngoài khó vào |

Việt Nam vừa đi từ **cận biên** lên **mới nổi thứ cấp** trong bảng của FTSE Russell.

Điều hay bị hiểu nhầm: đây **không phải** điểm số cho nền kinh tế. Họ chấm xem người nước ngoài mua bán có thuận tiện không. Với Việt Nam, vướng mắc chính là trước đây tổ chức nước ngoài phải có đủ 100% tiền từ trước khi đặt lệnh mua. Quy định này đã được bỏ từ cuối 2024, và nay đã có quy trình xử lý khi một giao dịch không thanh toán được. Tới năm 2026, họ được giao dịch qua các công ty môi giới toàn cầu quen thuộc.

Còn MSCI thì **chưa**. Tháng 6/2026, họ vẫn giữ Việt Nam ở nhóm cận biên và chưa đưa vào danh sách theo dõi để nâng hạng. Nghe "nâng hạng" thì nên hỏi: của bên nào?

## 3. Xếp hạng và tiền của các quỹ

Có những quỹ được lập ra để **chép đúng** một chỉ số. Nếu quen SQL, hình dung danh sách mua của họ là một câu truy vấn:

```sql
SELECT ma, ty_trong
FROM co_phieu_toan_cau
WHERE nuoc IN (SELECT nuoc FROM ftse_moi_noi);
```

Thêm Việt Nam vào bảng `ftse_moi_noi` thì câu truy vấn trả về thêm vài chục dòng. Quỹ phải mua những dòng đó, dù người quản lý thích hay không. Tiền này gọi là **vốn thụ động** (*passive*).

Ngược lại, **vốn chủ động** (*active*) là tiền của các quỹ tự chọn. Nâng hạng giúp họ **được phép** hoặc dễ mua Việt Nam hơn, chứ không bắt họ mua.

Vậy câu "tây sẽ vào ào ào" gộp hai loại tiền khác hẳn nhau. Loại thứ nhất tính được. Loại thứ hai thì không ai biết trước.

## 4. Số tiền quỹ chỉ số phải mua

Tỷ trọng của Việt Nam trong các chỉ số này nhỏ. Theo tài liệu của FTSE Russell, khi vào đủ, Việt Nam chiếm khoảng **0,31%** chỉ số thị trường mới nổi gồm các công ty lớn và vừa, và khoảng **0,49%** chỉ số gồm thêm cả công ty nhỏ. Quỹ có 1.000 USD thì mua khoảng 3 tới 5 USD cổ phiếu Việt Nam.

Cộng lại cho các quỹ thì được bao nhiêu? Không ai biết chính xác, và các con số tăng dần theo thời gian:

| Khi nào | Ai nói | Cả bốn đợt |
|---|---|---:|
| Tháng 7/2026 | Chứng khoán Vietcap | khoảng 1,5 tỷ USD |
| Tháng 8/2026 | Chứng khoán VPS | gần 2,4 tỷ USD |
| 14/9/2026 | Chứng khoán SSI, chỉ tính 6 quỹ lớn của Vanguard | khoảng 2,4 tỷ USD |
| 18/9/2026 | Đại diện Vanguard, nói về riêng họ | 2,5 tỷ USD trong khoảng một năm |

*(Vanguard là công ty quản lý quỹ lớn thứ hai thế giới.)* Lấy khoảng 1,5 tới 2,5 tỷ USD, đổi theo giá USD ngân hàng bán ra ngày 24/12/2026 (26.150 đồng) thì được **39 tới 65 nghìn tỷ đồng**.

Nhưng số đó không vào một lần. FTSE Russell chia làm bốn đợt:

| Đợt | Ngày có hiệu lực | Phần được thêm | Cộng dồn |
|---|---|---:|---:|
| 1 | 21/9/2026 | 10% | 10% |
| 2 | 22/3/2027 | 20% | 30% |
| 3 | 21/6/2027 | 35% | 65% |
| 4 | 20/9/2027 | 35% | 100% |

Đợt đầu chỉ có 10%, tức khoảng **3,9 tới 6,5 nghìn tỷ đồng**. Đáp án cho câu đoán thứ hai là **khoảng 5 nghìn tỷ**.

Đặt cạnh những con số khác của năm 2026 trên HOSE:

| | Nghìn tỷ đồng |
|---|---:|
| Quỹ chỉ số phải mua ở đợt 1 | 3,9 tới 6,5 |
| Khối ngoại bán ròng riêng trong tháng 10 | 23,7 |
| Khối ngoại bán ròng từ đầu năm tới 24/12 | **136,0** |

Tiền vào vì nâng hạng là có thật. Nhưng tiền ra lớn gấp **hơn hai mươi lần**, kể cả khi lấy ước tính cao nhất. Cả bốn đợt cộng lại, 39 tới 65 nghìn tỷ, cũng chưa bằng một nửa số đã bán ròng trong năm.

*(Đây là ước tính và dự định, không phải số đã đo. Cũng có chiều ngược lại: quỹ chép chỉ số cận biên **của FTSE Russell** phải bán hết Việt Nam, vì Việt Nam rời chỉ số đó trong một lần vào tháng 9/2026. Quỹ chép chỉ số cận biên của MSCI thì không phải bán, vì MSCI vẫn để Việt Nam ở nhóm đó.)*

## 5. Chuyện đã xảy ra

![Năm 2026: VN-Index dao động từ dưới 1.600 tới trên 1.900 rồi giảm về 1.571 cuối năm, khối ngoại bán ròng cả mười hai tháng, tháng 10 nhiều nhất với 23,7 nghìn tỷ đồng](../assets/c6-dong-von.svg)

| Ngày | Chuyện gì | VN-Index |
|---|---|---:|
| 7/10/2025 | FTSE Russell công bố sẽ nâng hạng | 1.685 |
| 7/4/2026 | Xác nhận lại lịch, chia nhiều đợt | 1.678 |
| 18/9/2026 | Phiên cuối trước khi có hiệu lực | 1.816 |
| 24/12/2026 | Hơn ba tháng sau | 1.571 |

Phiên 18/9, khối ngoại **mua ròng** khoảng 1,3 nghìn tỷ đồng. SSI dự tính các quỹ Vanguard mua khoảng 240 triệu USD, tức 6,3 nghìn tỷ, đúng vào phiên này, vì họ cần có hàng trước sáng thứ Hai 21/9. Nhưng những người nước ngoài khác lại bán ra: tính chung, hôm đó khối ngoại mua 10,5 và bán 9,2 nghìn tỷ, trong khi một phiên thường của năm 2026 họ chỉ mua khoảng 2 nghìn tỷ. Rồi sau đó?

Từ 21/9 tới 24/12, khối ngoại **bán ròng 44,6 nghìn tỷ**. Trong 67 phiên có số liệu, chỉ có 17 phiên họ mua ròng. Đáp án cho câu đoán thứ nhất: **bán ròng**.

VN-Index thì tăng 7,7% từ lúc công bố tới phiên 18/9, rồi giảm 13,5% từ đó tới 24/12 *(tính từ số chưa làm tròn)*.

## 6. Lý do họ bán

Không ai hỏi được hết từng người bán, nên phần này là **giải thích của giới phân tích**, không phải điều đã chứng minh. Trong báo cáo ngày 14/12/2026, Vietcap nêu bốn lý do:

- Lãi suất trong nước tăng, làm cổ phiếu kém hấp dẫn hơn ([bài C5](05-lai-suat-fed.md), mục 3).
- Địa chính trị bất ổn.
- Lãi khi cho vay ở nước ngoài đang cao, nên để tiền ở nơi an toàn hơn cũng đã có lời.
- Họ chuyển tiền sang thị trường khác.

Một con số đáng chú ý: trong 27 cổ phiếu được đưa vào chỉ số ở đợt đầu, có **21 mã** bị khối ngoại bán ròng từ 21/8 tới 30/11, khoảng 31.100 tỷ đồng, theo Bloomberg Intelligence. Tức là ngay trong nhóm được quỹ chỉ số mua, người chủ động bán ra vẫn nhiều hơn.

Còn tiền trong nước? Như bài C2 đã nói, khối ngoại bán bao nhiêu thì người trong nước mua bấy nhiêu. Nên cũng có thể hỏi ngược: vì sao người trong nước chỉ chịu mua khi giá thấp hơn?

## 7. Giá trước và sau ngày hiệu lực

Ngày 21/9 không có gì bất ngờ. Ai theo dõi thị trường cũng biết ngày đó từ gần một năm trước. Người muốn mua đón đầu thì đã mua rồi. Khi ngày đó tới, họ có thể bán ra. Dân trong nghề nói: *"mua khi có tin đồn, bán khi tin ra"*.

Chuyện này có từng xảy ra ở nước khác không? Có một nghiên cứu xem các lần MSCI đổi hạng từ năm 2000 tới 2015. Trong 8 lần một nước chuyển sang chỉ số được **nhiều quỹ chép theo hơn**:

| Giai đoạn | Lợi nhuận trung bình |
|---|---:|
| Từ lúc công bố tới lúc có hiệu lực | $+23{,}2\%$ |
| Trong một năm sau khi có hiệu lực | $-12{,}4\%$ |

Nghe rất giống. Nhưng đừng vội kết luận, vì ba lý do:

- **Chỉ có 8 lần.** Một công ty quản lý quỹ khác đã phản biện rằng kết quả này do hai nước là UAE và Qatar kéo lên. Họ cũng nêu một điều đáng nhớ: một nước thường được nâng hạng **sau khi** thị trường đã tăng tốt.
- Việt Nam tăng 7,7% trước ngày hiệu lực, thấp hơn nhiều so với 23,2%.
- Cuối năm 2026 còn nhiều chuyện khác cùng xảy ra, như Fed tăng lãi suất (bài C5). Không có một Việt Nam thứ hai không được nâng hạng để so.

Vì vậy nói "nâng hạng làm chỉ số giảm" là quá đà. Nói vừa đủ thì là: **tiền vì nâng hạng nhỏ hơn nhiều so với tiền đang ra, và phần mong đợi có thể đã nằm trong giá từ trước**.

## 8. Những mốc sắp tới

Ba đợt còn lại rơi vào tháng 3, tháng 6 và tháng 9/2027, và lớn hơn đợt đầu nhiều. Đó là lịch, ai cũng biết. Đừng coi nó là lý do chắc chắn giá sẽ tăng, vì đúng kiểu suy nghĩ đó đã không đúng với đợt một. Repo này không đoán giá.

Khi đọc tin về dòng vốn ngoại, ba câu hỏi giúp bạn tỉnh táo:

1. Tiền này **bắt buộc** phải vào, hay chỉ là mong đợi?
2. Con số đó so với **giá trị giao dịch** và số đang bán ra thì lớn cỡ nào?
3. Tin này được biết từ bao giờ?

## 9. Pháp lý ở Việt Nam

*Tra ngày 26/12/2026.*

- Người nước ngoài được mua cổ phiếu Việt Nam. Công ty trong các ngành có hạn chế, như ngân hàng, thì có trần sở hữu nước ngoài ([bài C2](02-ai-tren-thi-truong.md)). Theo báo chí, MSCI coi đây là một trong những vướng mắc lớn, và 8 trong 18 tiêu chí của Việt Nam còn cần cải thiện.
- Tổ chức nước ngoài được đặt mua mà chưa cần có đủ tiền ngay. Nhà đầu tư trong nước thì vẫn phải có đủ tiền, trừ phần vay margin.
- Việc xếp hạng là của một công ty tư nhân, không phải quy định pháp luật. Thứ có thể đổi quyền lợi hay nghĩa vụ của bạn là các nghị định, thông tư đi kèm.

## 10. Liên hệ với data science

- **So độ lớn trước khi tìm nguyên nhân.** Đặt 6,5 cạnh 136 thì biết tiền nâng hạng quá nhỏ để tự nó kéo cả thị trường lên. Nó không cho biết vì sao thị trường giảm: năm 2025 khối ngoại cũng bán rất nhiều mà chỉ số tăng 41% (bài C2).
- **Event study** là cách làm chuẩn để đo tác động của một sự kiện: xem lợi nhuận quanh ngày sự kiện, trừ đi phần của cả thị trường. Khó ở chỗ chọn **ngày nào**. Lấy ngày 21/9 thì muộn, vì tin đã có từ 7/10/2025.
- **Thiếu đối chứng.** Đây là một *treatment* xảy ra đúng một lần, cho một nước, không ngẫu nhiên. Có thể dựng một "Việt Nam giả định" từ các nước tương tự (*synthetic control*), nhưng sai số sẽ lớn.
- **Tám mẫu thì đừng tin trung bình.** Bỏ thử từng nước ra rồi tính lại (*leave-one-out*). Kết quả đổi hẳn khi bỏ một hai nước thì nó là chuyện của những nước đó.

## 11. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Nâng hạng nghĩa là người nước ngoài vào ra dễ hơn. Nó không chấm điểm nền kinh tế, và mới chỉ là của FTSE Russell, chưa phải MSCI.
    2. Đợt đầu quỹ chỉ số mua khoảng 4 tới 6,5 nghìn tỷ. Cả năm khối ngoại bán ròng 136 nghìn tỷ.
    3. Tin đã biết trước một năm thì ngày nó xảy ra không còn là tin mới.

**Một câu để góp chuyện:** "Đợt tháng 9 mới có 10% thôi, cỡ 4 tới 6 nghìn tỷ, trong khi riêng tháng 10 tây bán ròng hơn 23 nghìn tỷ."

## 12. Tự kiểm tra

**Câu 1.** Giả sử bốn đợt cộng lại là 2 tỷ USD. Đợt ba chiếm 35%. Đợt đó khoảng bao nhiêu nghìn tỷ đồng, với giá 26.150 đồng một USD?

??? proof "Đáp án"
    $2\times35\%=0{,}7$ tỷ USD. $0{,}7\times26.150=18.305$ tỷ đồng, khoảng **18,3 nghìn tỷ**.

**Câu 2.** Một bài viết: "Được nâng hạng, dòng vốn 2,5 tỷ USD sẽ đẩy VN-Index tăng mạnh." Bạn hỏi lại điều gì?

??? proof "Đáp án"
    Tiền đó vào trong bao lâu, và cùng lúc đó bao nhiêu tiền đi ra. 2,5 tỷ USD chia cho bốn đợt trong một năm. Ngoài ra tin này đã công bố từ 10/2025, nên phần mong đợi có thể đã nằm trong giá.

**Câu 3.** Vì sao quỹ chép chỉ số cận biên của FTSE Russell lại phải bán cổ phiếu Việt Nam?

??? proof "Đáp án"
    Vì Việt Nam không còn trong danh sách của họ. Họ chép đúng danh sách, nên ra khỏi danh sách thì phải bán, dù cổ phiếu tốt hay xấu.

## 13. Phần thêm cho ai muốn chạy code

```python
import numpy as np

USD = 26_150  # đồng, giá ngân hàng bán ra ngày 24/12/2026
dot = {"21/9/2026": 0.10, "22/3/2027": 0.20, "21/6/2027": 0.35, "20/9/2027": 0.35}
for ty_usd in (1.5, 2.5):
    print(f"{ty_usd} tỷ USD:", {k: round(p * ty_usd * USD / 1000, 1) for k, p in dot.items()})

ban_rong = 136.0  # nghìn tỷ đồng, khối ngoại trên HOSE năm 2026 tới 24/12
print("bán ròng gấp đợt 1:", round(ban_rong / (0.10 * 2.5 * USD / 1000)), "lần")

# Vì sao 8 lần là ít: bốc 8 số từ một thứ không có gì đặc biệt, trung bình 0, giả sử dao động 30%
rng = np.random.default_rng(0)
trung_binh = rng.normal(0, 0.30, size=(100_000, 8)).mean(axis=1)
for lech in (0.124, 0.232):
    print(
        f"trung bình của 8 lần lệch khỏi 0 quá {lech:.1%}:",
        f"{(abs(trung_binh) > lech).mean():.0%}",
    )
```

Hai dòng cuối nói rằng: dù không có tác động nào, chỉ bốc 8 lần thì khoảng một phần tư số trường hợp vẫn ra trung bình lệch quá 12,4%. Còn lệch quá 23,2% thì hiếm, khoảng 3%. Vậy con số tăng trước ngày hiệu lực khó là do may rủi hơn con số giảm sau đó. Mức dao động 30% là giả định, thử đổi thành 45%, hoặc đổi 8 thành 80.

---

Tiếp theo: [Bài C7. Sàn crypto, ví và khóa](07-san-crypto-vi-khoa.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
