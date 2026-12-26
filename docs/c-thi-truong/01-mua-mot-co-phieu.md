# C1. Mua một cổ phiếu, từ lúc bấm nút tới lúc về tài khoản

!!! abstract "Học xong bài này"
    - Đọc được sổ lệnh, và biết vì sao đặt mua rồi mà không khớp.
    - Phân biệt lệnh giới hạn, lệnh thị trường, ATO, ATC, và biết mỗi loại có thể làm bạn trả đắt ở chỗ nào.
    - Biết cổ phiếu và tiền đi đâu trong hai ngày sau khi khớp lệnh.

    **Thời gian đọc:** khoảng 15 phút. **Cần biết trước:** [bài B4](../b-cac-kenh/04-co-phieu.md).

*Nhắc lại: bài B4 đã nói về lô 100 cổ phiếu, biên độ 7%, T+2, các màu trên bảng giá, và một lượt mua rồi bán tốn khoảng 0,4% phí và thuế. Bài này đi vào bên trong: ai bán cho bạn, với giá nào, theo thứ tự nào.*

## 1. Một câu hay nghe

> "Mình đặt mua từ sáng, giá có chạm tới mà vẫn không khớp. Bực quá, chiều mua luôn giá cao hơn."

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Bảng giá ghi người bán rẻ nhất đang chào 20.000 đồng. Bạn mua ngay 1.000 cổ phiếu, giá nào cũng mua. Bạn có trả đúng 20 triệu không?
    2. Bạn mua cổ phiếu vào sáng thứ Năm. Sớm nhất là lúc nào bạn bán lại được?

## 2. Sổ lệnh

*(Ví dụ giả định.)* Một cổ phiếu có sáu người đang chờ. Ba người muốn bán, ba người muốn mua, mỗi người ghi giá và số lượng mình muốn:

![Sổ lệnh của một cổ phiếu: bên bán chờ ở 20.000, 20.050 và 20.200 đồng, bên mua chờ ở 19.950, 19.900 và 19.850 đồng](../assets/c1-so-lenh.svg)

Danh sách này là **sổ lệnh** (*order book*). Lúc này chưa có giao dịch nào xảy ra: người bán rẻ nhất đòi 20.000, người mua trả cao nhất chỉ chịu 19.950. Hai bên còn cách nhau 50 đồng. Khoảng cách đó gọi là **chênh lệch mua bán** (*spread*).

Vậy "giá cổ phiếu" trên app là giá nào? Là giá của **lần khớp gần nhất**, tức là chuyện đã xảy ra. Còn giá bạn sắp trả thì nằm ở sổ lệnh.

Nếu quen SQL, bạn có thể hình dung sổ lệnh là hai bảng được sắp sẵn:

```sql
SELECT * FROM lenh_ban ORDER BY gia ASC,  thoi_gian ASC;   -- ai bán rẻ hơn đứng trước
SELECT * FROM lenh_mua ORDER BY gia DESC, thoi_gian ASC;   -- ai trả cao hơn đứng trước
```

Cột thứ hai trong `ORDER BY` rất quan trọng: cùng một giá thì **ai đặt trước đứng trước**. Luật gọi đây là nguyên tắc ưu tiên về giá, rồi tới thời gian.

## 3. Lệnh giới hạn

Bạn đặt mua 100 cổ phiếu, giá tối đa 19.900. Đây là **lệnh giới hạn** (*limit order*, trên app ghi là **LO**): mua ở giá đó hoặc rẻ hơn, không bao giờ đắt hơn.

Lệnh của bạn vào sổ, nhưng ở mức 19.900 đã có 700 cổ phiếu chờ sẵn. Bạn đứng **sau** họ. Chiều hôm đó có người bán 1.000 cổ phiếu, giá nào cũng bán:

1. 400 cổ phiếu khớp với người trả 19.950.
2. 600 cổ phiếu còn lại khớp với những người trả 19.900. Nhóm này đang chờ 700.
3. Người bán hết hàng. Còn 100 cổ phiếu của những người đứng trước chưa khớp, rồi mới tới 100 của bạn.

Giá **đã chạm** 19.900 mà lệnh của bạn không khớp. Đó là chuyện của người bạn ở mục 1. App không hỏng. Chỉ là phía trước còn người.

Đổi lệnh đang chờ thì có mất chỗ không? Theo quy định của HOSE: chỉ **giảm** số lượng thì giữ chỗ, còn tăng số lượng hay đổi giá thì xếp lại từ cuối hàng.

## 4. Lệnh thị trường

Không muốn chờ thì dùng **lệnh thị trường** (*market order*, ở HOSE là **MTL**): mua ngay, từ giá tốt nhất đang có trở đi.

Bạn mua 1.000 cổ phiếu từ sổ lệnh ở mục 2:

| Khớp với ai | Số cổ phiếu | Thành tiền |
|---|---:|---:|
| Người bán giá 20.000 | 300 | 6.000.000 |
| Người bán giá 20.050 | 500 | 10.025.000 |
| Người bán giá 20.200 | 200 | 4.040.000 |
| **Tổng** | **1.000** | **20.065.000** |

Bạn trả trung bình **20.065 đồng**, không phải 20.000. Đó là đáp án cho câu đoán thứ nhất. Phần đắt thêm đó gọi là **trượt giá** (*slippage*). Mua càng nhiều so với số đang bày bán thì trượt càng xa. Nếu bên bán không đủ hàng, phần chưa mua được sẽ thành một lệnh giới hạn, cao hơn giá vừa khớp một bước giá, nằm lại trên sổ.

So hai loại lệnh:

| | Lệnh giới hạn (LO) | Lệnh thị trường (MTL) |
|---|---|---|
| Biết chắc | Giá tệ nhất phải trả | Sẽ khớp ngay, nếu bên kia đủ hàng |
| Không biết chắc | Có khớp hay không | Giá trung bình |

Có một cách ở giữa: đặt lệnh giới hạn với giá **bằng hoặc cao hơn một chút** so với giá người bán đang chào. Giá khớp lúc đó là giá của lệnh đã nằm chờ trên sổ từ trước. Vì vậy bạn đặt mua 100 cổ phiếu với giá tối đa 20.100 thì vẫn chỉ trả 20.000, vì người bán đang chờ ở 20.000.

## 5. Phiên mở cửa và đóng cửa

Phần lớn thời gian trong ngày, hễ có hai lệnh gặp nhau là khớp luôn. Đó là **khớp lệnh liên tục**. Riêng 15 phút đầu và 15 phút cuối thì khác: sàn gom hết lệnh lại, rồi khớp **một lần, ở một giá duy nhất**. Đó là **khớp lệnh định kỳ**.

Giá đó chọn ra sao? Chọn mức giá làm cho **nhiều cổ phiếu đổi chủ nhất**. *(Ví dụ giả định.)* Lúc đóng cửa có các lệnh sau:

- Bên mua: 500 cổ phiếu giá tối đa 20.100, 400 cổ phiếu giá tối đa 20.000, 600 cổ phiếu giá tối đa 19.900.
- Bên bán: 300 cổ phiếu giá thấp nhất 19.900, 500 cổ phiếu giá thấp nhất 20.000, 700 cổ phiếu giá thấp nhất 20.100.

Thử từng giá:

| Nếu giá là | Số cổ phiếu có người chịu mua | Số cổ phiếu có người chịu bán | Đổi chủ được |
|---:|---:|---:|---:|
| 19.900 | 1.500 | 300 | 300 |
| **20.000** | 900 | 800 | **800** |
| 20.100 | 500 | 1.500 | 500 |

Giá đóng cửa là 20.000. Người chịu trả tới 20.100 cũng chỉ trả 20.000.

Trong hai phiên này có thêm lệnh **ATO** (mở cửa) và **ATC** (đóng cửa). Nghĩa của chúng là: *khớp ở giá nào cũng được, miễn là giá mở cửa, hay giá đóng cửa*. Tiện, nhưng bạn không đặt được mức trần cho riêng mình.

!!! warning "Phiên đóng cửa không hủy được lệnh"
    Từ 14:30 tới 14:45, lệnh đã đặt thì không sửa, không hủy được. Điều này tính cả lệnh giới hạn bạn đặt từ sáng mà chưa khớp, vì nó được chuyển tiếp sang. Không muốn mua bán ở giá đóng cửa thì hủy trước 14:30. Phiên mở cửa 9:00 tới 9:15 cũng vậy.

## 6. Một ngày trên HOSE

| Giờ | Chuyện gì xảy ra |
|---|---|
| 9:00 tới 9:15 | Khớp định kỳ, ra giá mở cửa. Đặt được LO, ATO |
| 9:15 tới 11:30 | Khớp liên tục. Đặt được LO, MTL, và được sửa, hủy LO |
| 11:30 tới 13:00 | Nghỉ trưa. Không sửa, không hủy được |
| 13:00 tới 14:30 | Khớp liên tục |
| 14:30 tới 14:45 | Khớp định kỳ, ra giá đóng cửa. Đặt được LO, ATC |

Tới 15:00 còn **giao dịch thỏa thuận**: hai bên tự hẹn nhau giá và số lượng, rồi báo lên sàn. Các giao dịch rất lớn hay đi đường này.

*(Từ ngày 28/12/2026, khoảng 300 cổ phiếu của sàn Hà Nội chuyển sang HOSE, và cổ phiếu trên HOSE được chia vào hai bảng tên là Prime Board và Standard Board. Theo thông báo, giờ giao dịch, loại lệnh, biên độ và bước giá vẫn như trong bài, ở cả hai bảng. Riêng trong ngày đầu, các mã mới chuyển chỉ khớp lệnh theo lô chẵn 100 cổ phiếu.)*

## 7. Giá trần, giá sàn, bước giá

Bài B4 đã nói: một ngày giá chỉ được lên xuống tối đa 7% so với giá tham chiếu. Còn một quy tắc nữa. Giá phải đi theo **bước**:

| Giá cổ phiếu | Bước giá |
|---|---:|
| Dưới 10.000 | 10 đồng |
| 10.000 tới 49.950 | 50 đồng |
| Từ 50.000 | 100 đồng |

*(Ví dụ giả định.)* Giá tham chiếu là 26.300:

- Giá trần: $26.300\times1{,}07=28.141$. Không có mức 28.141, nên lùi về **28.100**.
- Giá sàn: $26.300\times0{,}93=24.459$. Nâng lên thành **24.500**.

Giá trần làm tròn xuống, giá sàn làm tròn lên. Nhờ vậy mức thay đổi không vượt 7%.

Repo kiểm tra quy tắc này trên dữ liệu thật ngày 9/3/2026: tính lại giá sàn của 403 cổ phiếu trên HOSE thì 401 mã ra đúng. Hai mã lệch hôm đó được áp biên độ 20%. HOSE dùng mức 20% cho vài trường hợp, chẳng hạn ngày đầu lên sàn, hoặc ngày đầu giao dịch lại sau khi ngừng từ 25 phiên trở lên.

## 8. Hai ngày sau khi khớp

Lệnh khớp lúc 10 giờ sáng thứ Hai. App báo "đã khớp". Nhưng cổ phiếu chưa phải của bạn, và người bán cũng chưa có tiền. Việc giao hàng do **VSDC** lo (Tổng công ty Lưu ký và Bù trừ chứng khoán), tức là nơi giữ sổ ai đang có bao nhiêu cổ phiếu.

| Ngày | Chuyện gì xảy ra |
|---|---|
| Thứ Hai (**T**) | Khớp lệnh. Tiền trong tài khoản bạn bị giữ lại |
| Thứ Ba (T+1) | VSDC cộng trừ sổ sách |
| Thứ Tư (**T+2**) | Khoảng 12:00 tới 13:00, cổ phiếu về tài khoản bạn, tiền về tài khoản người bán. Bán được từ phiên chiều |

**T+2** tính theo **ngày làm việc**. Mua thứ Năm thì T+1 là thứ Sáu, T+2 là thứ Hai tuần sau. Vậy sớm nhất là **chiều thứ Hai** mới bán được. Đó là đáp án cho câu đoán thứ hai.

Hệ quả cần nhớ: trong hai ngày đó giá có rơi bao nhiêu bạn cũng chỉ đứng nhìn. Thứ Năm khớp mua xong mà thứ Sáu giảm sàn thì chưa bán được.

??? note "Vì sao không giao ngay cho nhanh"
    Vì gom lại thì đỡ phải chuyển qua chuyển lại. *(Ví dụ giả định.)* Trong ngày, khách của công ty A mua của khách công ty B 100 tỷ, rồi khách của B lại mua của khách A 97 tỷ. Chuyển từng món thì mất 197 tỷ tiền mặt chạy qua chạy lại. Cộng trừ xong rồi mới chuyển thì A chỉ cần trả B **3 tỷ**. Việc cộng trừ này gọi là **bù trừ** (*clearing*).

    VSDC đang chuẩn bị đứng giữa mọi giao dịch cổ phiếu, để bên này không phải lo bên kia bỏ chạy. Người ta gọi cách đó là **CCP** (đối tác bù trừ trung tâm). Theo lãnh đạo VSDC ngày 18/12/2026, dự kiến triển khai vào quý II hoặc đầu quý III/2027.

## 9. Thanh khoản

**Thanh khoản** là chuyện có dễ mua bán hay không. Nghe trừu tượng, nên nhìn số. Repo lấy giá trị khớp lệnh trung bình mỗi phiên trong tháng 12/2026, tới ngày 24/12, của 412 cổ phiếu trên HOSE:

- Mã đứng giữa danh sách chỉ khớp khoảng **0,56 tỷ đồng mỗi phiên**.
- **229 mã** khớp chưa tới 1 tỷ mỗi phiên.
- **10 mã** đông nhất chiếm khoảng 36% giá trị của cả sàn.

Bạn giữ số cổ phiếu trị giá 100 triệu đồng của mã đứng giữa thì một mình bạn đã bằng gần một phần năm số giao dịch của cả ngày. Bán hết trong một phiên mà không ép giá xuống là rất khó. Vì vậy trước khi mua, hãy nhìn cả cột khối lượng, không chỉ cột giá.

## 10. Chi phí thật của một lượt mua bán

Bài B4 tính phí và thuế là 0,4%. Giờ thêm phần nằm trong sổ lệnh. Bạn mua ở 20.000. Hai ngày sau, sổ lệnh vẫn y như cũ, muốn bán ngay thì chỉ được 19.950. Giá không đổi mà bạn mất thêm 50 đồng, tức 0,25%.

| Khoản | Tỷ lệ |
|---|---:|
| Phí hai chiều và thuế bán (bài B4) | 0,40% |
| Chênh lệch mua bán trong ví dụ này | 0,25% |
| **Cộng lại** | **0,65%** |

Khoản thứ hai không hiện trên sao kê nào, nên người ta hay quên. Với cổ phiếu ít người mua bán, nó có thể lớn hơn cả phí.

## 11. Pháp lý ở Việt Nam

*Tra ngày 26/12/2026.*

- Quy định gốc là Thông tư 120/2020/TT-BTC, đã qua nhiều lần sửa. Bản gộp mới nhất repo tìm được là Văn bản hợp nhất 08/VBHN-BTC năm 2026.
- **Nhà đầu tư trong nước phải có đủ tiền khi đặt lệnh mua**, trừ phần được vay margin ([bài C4](04-margin-ban-khong.md)). Riêng tổ chức nước ngoài được mua cổ phiếu trước, nộp tiền sau.
- **Mua rồi bán ngay trong ngày** (hay gọi là **T+0**) đã có trong thông tư, nhưng chưa triển khai. Ngày 18/12/2026, lãnh đạo VSDC vẫn nói về nó như một việc cần xem xét.
- Vì vậy, lời mời "bán T+0" với cổ phiếu là dấu hiệu đáng ngờ. Cơ quan quản lý chưa cho triển khai việc đó.

## 12. Liên hệ với data science

- **Cách khớp lệnh là một thuật toán ngắn.** Hai hàng đợi có ưu tiên, sắp theo `(giá, thời gian)`, lấy phần tử đầu ra ghép với nhau. Phiên định kỳ là tìm giá trị lớn nhất của `min(số mua cộng dồn, số bán cộng dồn)`.
- **Giá đóng cửa không phải giá bạn mua được.** Backtest ở [bài G6](../g-bai-toan/06-backtest.md) hay giả định mua đúng giá đóng cửa, số lượng bao nhiêu cũng có. Với một nửa số mã khớp dưới 0,56 tỷ mỗi phiên, giả định đó sai nhiều.
- **Dữ liệu sổ lệnh** (*order book data*) ghi lại từng lần thêm, sửa, hủy, khớp. Đây là loại dữ liệu lớn hơn hẳn bảng giá theo ngày. Các bài toán ở đó thường nhìn vài giây tới vài phút phía trước.
- **Không quan sát được thì đừng coi như không có.** Lệnh của bạn không khớp thì không để lại dòng nào trong bảng giao dịch. Chỉ nhìn các lệnh đã khớp để đánh giá một cách đặt lệnh là gặp *selection bias*.

## 13. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Giá trên app là giá của lần khớp vừa rồi. Giá bạn sắp trả nằm trong sổ lệnh, và mua nhiều thì trả đắt dần.
    2. Lệnh giới hạn thì chắc giá, không chắc khớp. Lệnh thị trường thì gần như chắc khớp, không chắc giá.
    3. Mua hôm nay thì hai ngày làm việc sau, từ phiên chiều, mới bán được.

**Một câu để góp chuyện:** "Giá chạm mà không khớp là chuyện thường, vì mình xếp hàng sau. Muốn chắc khớp thì phải chịu giá của người đang chờ bên kia."

## 14. Tự kiểm tra

**Câu 1.** Vẫn sổ lệnh ở mục 2. Bạn đặt lệnh giới hạn mua 1.000 cổ phiếu, giá tối đa 20.050. Bạn mua được bao nhiêu, giá trung bình là bao nhiêu? Phần còn lại đi đâu?

??? proof "Đáp án"
    Mua được 800 cổ phiếu: 300 giá 20.000 và 500 giá 20.050, trung bình 20.031 đồng. 200 cổ phiếu còn lại vào sổ lệnh, đứng đầu bên mua với giá 20.050.

**Câu 2.** Giá tham chiếu 9.870 đồng. Giá trần là bao nhiêu?

??? proof "Đáp án"
    $9.870\times1{,}07=10.560{,}9$. Mức này trên 10.000 nên bước giá là 50 đồng, lùi về **10.550**.

**Câu 3.** Bạn đặt lệnh giới hạn bán từ 10 giờ sáng, chưa khớp. 14:35 bạn đổi ý, muốn giữ lại. Còn kịp không?

??? proof "Đáp án"
    Không. Từ 14:30 không được hủy lệnh nữa, kể cả lệnh đặt từ sáng. Nếu giá đóng cửa từ mức bạn đặt trở lên và tới lượt bạn, cổ phiếu sẽ được bán.

## 15. Phần thêm cho ai muốn chạy code

```python
import math


def khop(ben_ban, can_mua, gia_toi_da=math.inf):
    """Mua dần từ người bán rẻ nhất, không trả quá gia_toi_da."""
    da_khop = []
    for gia, so_luong in sorted(ben_ban):
        if can_mua == 0 or gia > gia_toi_da:
            break
        lay = min(so_luong, can_mua)
        da_khop.append((gia, lay))
        can_mua -= lay
    tien = sum(gia * n for gia, n in da_khop)
    return da_khop, tien / sum(n for _, n in da_khop), can_mua


ban = [(20_000, 300), (20_050, 500), (20_200, 1_000)]
for toi_da in (math.inf, 20_050):
    khop_duoc, trung_binh, con_thieu = khop(ban, 1_000, toi_da)
    print(khop_duoc, "trung bình", round(trung_binh), "chưa mua được", con_thieu)

mua = [(20_100, 500), (20_000, 400), (19_900, 600)]
ban = [(19_900, 300), (20_000, 500), (20_100, 700)]
for gia in (19_900, 20_000, 20_100):  # phiên định kỳ: thử từng giá
    cau = sum(n for g, n in mua if g >= gia)
    cung = sum(n for g, n in ban if g <= gia)
    print(gia, "đổi chủ được", min(cau, cung))
```

Thử mua 300, rồi 1.800 cổ phiếu, giá nào cũng mua. Mỗi lần bạn trả đắt hơn giá rẻ nhất bao nhiêu phần trăm?

??? proof "Đáp án"
    Mua 300 thì trả đúng 20.000, đắt thêm 0%. Mua 1.800 thì trung bình 20.125, đắt thêm 0,63%. Khoản đó lớn hơn cả bốn lần phí mua 0,15%.

---

Tiếp theo: [Bài C2. Những ai đang ở trên thị trường](02-ai-tren-thi-truong.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
