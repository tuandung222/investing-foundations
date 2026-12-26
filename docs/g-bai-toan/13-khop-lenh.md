# G13. Khớp lệnh và tạo lập thị trường

!!! abstract "Học xong bài này"
    - Hiểu vì sao lệnh lớn tự làm giá xấu đi, và ước lượng được bao nhiêu.
    - Thấy hai phía của việc chia nhỏ lệnh: đỡ đẩy giá, nhưng phải chờ lâu hơn.
    - Hiểu người tạo lập thị trường kiếm tiền ở đâu và sợ điều gì.

    **Phần G:** bài 13 trong 15. **Thời gian đọc:** khoảng 14 phút. **Cần biết trước:** [bài C1](../c-thi-truong/01-mua-mot-co-phieu.md).

*Nhắc lại: ở C1, mua 1.000 cổ phiếu thì phải leo từng bậc trên sổ lệnh. Bài này là chuyện đó khi lệnh to gấp nghìn lần.*

## 1. Một câu hay nghe

> "Model báo mua, mua xong thì giá đã lên 2% rồi, lãi đâu nữa."

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Một cổ phiếu mỗi ngày mua bán 50 tỷ đồng. Quỹ muốn mua 12,5 tỷ, tức một phần tư. Riêng lệnh của quỹ đẩy giá lên cỡ nào: 0,01%, 1% hay 10%?
    2. Người tạo lập thị trường mua ở 19.950 và bán ở 20.000 cả ngày. Khi nào họ lỗ?

## 2. Giá lúc quyết định và giá lúc mua xong

*(Ví dụ giả định.)* Model báo mua lúc giá 20.000. Quỹ mua 100.000 cổ phiếu, leo dần lên sổ lệnh:

| Mua | Giá |
|---:|---:|
| 30.000 | 20.000 |
| 40.000 | 20.100 |
| 30.000 | 20.250 |

Giá trung bình là $(30\times20.000+40\times20.100+30\times20.250):100=20.115$ đồng. Đắt hơn lúc quyết định 115 đồng, tức **0,58%**.

Khoản này có tên là **implementation shortfall**: chênh lệch giữa giá lúc quyết định và giá thật sự trả. Backtest dùng giá đóng cửa thì không bao giờ thấy nó. Chiến lược lãi 0,5% mỗi lượt trên giấy sẽ lỗ ngoài đời.

## 3. Quy tắc căn bậc hai

Lệnh càng to so với khối lượng thường ngày thì đẩy giá càng nhiều. Nhiều nghiên cứu trên các thị trường khác nhau tìm ra một quy tắc gần giống nhau:

$$
\text{giá bị đẩy}\approx\text{dao động một ngày}\times\sqrt{\frac{\text{lệnh của mình}}{\text{khối lượng cả ngày}}}
$$

Tóth và cộng sự (2011) thấy quy tắc này khớp trên gần nửa triệu lệnh của một quỹ ở Pháp: mua bằng **1%** khối lượng ngày thì giá bị đẩy bằng khoảng **một phần mười** dao động ngày.

Áp vào câu đoán thứ nhất, với cổ phiếu dao động 2% một ngày và khối lượng 50 tỷ:

| Lệnh | So với cả ngày | Giá bị đẩy khoảng |
|---:|---:|---:|
| 0,5 tỷ | 1% | 0,2% |
| 5 tỷ | 10% | 0,6% |
| **12,5 tỷ** | 25% | **1%** |
| 50 tỷ | 100% | 2% |

Đáp án là khoảng **1%**. Để ý dòng đầu: lệnh nửa tỷ, tức chỉ 1% khối lượng, đã đẩy giá 0,2%. Lệnh nhỏ mà không hề miễn phí. Và vì là căn bậc hai, lệnh to gấp 100 lần chỉ đẩy giá gấp 10 lần.

Quy tắc này cho một **ước lượng thô**. Nó được kiểm chứng trên hợp đồng tương lai và cổ phiếu ở các thị trường lớn, repo này chưa thấy nghiên cứu nào kiểm cho HOSE.

## 4. Chia nhỏ lệnh

Mua một lần thì đẩy giá. Vậy chia ra nhiều ngày? Lúc chờ thì giá có thể tự chạy mất. Hai bên kéo nhau.

*(Ví dụ giả định: lệnh bằng nửa khối lượng một ngày, dao động 2% một ngày, và coi như qua đêm thì phần giá bị đẩy tan hết. Thực tế nó chỉ tan một phần, nên lợi ích của chia nhỏ ít hơn bảng này.)*

| Chia ra | Giá bị đẩy lúc mua xong mỗi ngày | Giá trung bình có thể lệch do chờ |
|---:|---:|---:|
| 1 ngày | 1,4% | $\pm1{,}2\%$ |
| 2 ngày | 1,0% | $\pm1{,}6\%$ |
| 5 ngày | 0,6% | $\pm2{,}6\%$ |
| 10 ngày | 0,4% | $\pm3{,}7\%$ |

*(Cột phải là $2\%\times\sqrt{n/3}$, với $n$ là số ngày, khi mua đều tay.)*

Cột giữa là chi phí gần như **chắc chắn** có. Giá trung bình phải trả đắt hơn khoảng **hai phần ba** con số đó, vì những cổ phiếu mua lúc đầu còn rẻ. Cột phải là **may rủi**: có khi lợi, có khi hại. Chọn chỗ nào là tùy người đó sợ may rủi tới đâu. Almgren và Chriss đã viết bài toán này thành công thức, và vẽ ra cả một đường các cách chia: mỗi mức chịu đựng may rủi có một cách tốt nhất.

Vài tên bạn sẽ gặp:

| Tên | Cách chia |
|---|---|
| **TWAP** | Đều theo thời gian: mỗi 5 phút mua một ít |
| **VWAP** | Theo khối lượng thường ngày: lúc đông thì mua nhiều, giữa trưa thì mua ít |
| **POV** | Luôn chiếm đúng một phần, ví dụ 10% khối lượng đang diễn ra |

VWAP còn là **thước đo**: giá trung bình của cả thị trường trong ngày. Mua rẻ hơn VWAP thì người đặt lệnh được khen.

## 5. Tạo lập thị trường

Người tạo lập (*market maker*) luôn đứng sẵn ở cả hai bên: ai muốn bán thì họ mua ở 19.950, ai muốn mua thì họ bán ở 20.000. Mua rồi bán được một vòng thì họ lời 50 đồng. Đổi lại, thị trường lúc nào cũng có người để giao dịch.

Khi nào họ lỗ? Khi người đối diện **biết nhiều hơn** họ.

*(Ví dụ giả định.)* Có 10 người tới bán. Ai cũng để lại cho nhà tạo lập nửa khoảng chênh, tức 25 đồng mỗi cổ phiếu.

- 9 người bán vì cần tiền. Giá sau đó lên xuống ngẫu nhiên, trung bình không đi đâu.
- 1 người bán vì đã biết công ty sắp báo lỗ. Giá rơi 300 đồng ngay sau đó.

Cộng lại: $10\times25-300=-50$ đồng. **Lỗ**, dù chín trên mười người khách là bình thường. Đó là đáp án cho câu đoán thứ hai. Hiện tượng này gọi là **adverse selection**: phần thiệt đến từ người biết nhiều hơn mình.

Muốn sống được, họ phải nới khoảng chênh. Ở đây nửa khoảng chênh phải trên $300:10=30$ đồng. Vì vậy trước giờ ra tin lớn, khoảng chênh ở đâu cũng rộng ra.

Rủi ro thứ hai là **hàng tồn**. Ai cũng bán thì họ ôm một đống cổ phiếu đang rơi. Lúc đó họ hạ cả hai giá xuống để bớt người bán, thêm người mua.

## 6. Thị trường Việt Nam

*Tra ngày 26/12/2026.*

- Từ 5/5/2025, HOSE dùng hệ thống giao dịch mới, thường gọi là **KRX**. Vài thay đổi về lệnh: lệnh ATO, ATC không còn được ưu tiên hơn các lệnh giới hạn đã đặt trước, và sửa lệnh thì được giảm khối lượng mà không mất chỗ trong hàng.
- Biên độ 7% mỗi ngày trên HOSE khiến có lúc **không ai ở phía bên kia**. Cổ phiếu giảm sàn trắng bên mua thì công thức nào cũng vô dụng.
- Vai trò tạo lập gặp nhiều nhất ở **quỹ ETF** và **chứng quyền**, nơi có đơn vị đứng ra báo giá hai chiều.
- **Để máy tự đặt lệnh.** Tháng 9/2023, Ủy ban Chứng khoán Nhà nước yêu cầu các công ty chứng khoán không cung cấp việc đặt lệnh tự động bằng robot cho khách, và cho biết việc này **chưa được phép**. Ngày 13/11/2026, Quốc hội sửa Luật Chứng khoán, thêm cơ chế **thử nghiệm có kiểm soát**, có hiệu lực từ 1/3/2027. Dự thảo nghị định đi kèm đề xuất cho tối đa 1.000 nhà đầu tư **chuyên nghiệp** thử đầu tư bằng AI. Tới 26/12/2026, repo này chưa thấy nghị định được ban hành, nên với nhà đầu tư cá nhân thì vẫn chưa được phép.

Vì dòng cuối, các bài thực hành trong repo chỉ dừng ở **mô phỏng trên dữ liệu**, không nối vào tài khoản thật.

## 7. Năm câu hỏi cho bài toán này

| Câu hỏi | Trả lời |
|---|---|
| **Ai cần?** | Bàn giao dịch của quỹ, công ty chứng khoán, đơn vị tạo lập |
| **Dữ liệu gì?** | Từng lệnh đặt, hủy, khớp, tính tới phần nghìn giây |
| **Nhãn là gì?** | Giá đi đâu trong vài giây tới vài phút sau, hoặc chi phí thật của lệnh |
| **Đo bằng gì?** | Implementation shortfall, so với VWAP, và lãi trừ rủi ro hàng tồn |
| **Hay sai ở đâu?** | Coi như lệnh của mình không làm giá thay đổi. Coi như lệnh chờ luôn được khớp |

Dòng cuối có một cái bẫy tinh vi: lệnh chờ mua ở 19.950 hay được khớp nhất đúng lúc giá **sắp rơi qua** 19.950. Backtest ghi "mua được giá rẻ", ngoài đời là mua ngay trước khi lỗ.

## 8. Pháp lý ở Việt Nam

Đặt lệnh rồi hủy để tạo cảm giác có người mua, hoặc tự mua tự bán giữa các tài khoản, là **thao túng thị trường**, có thể bị phạt tiền hoặc xử lý hình sự, kể cả khi do máy làm. Xem [bài E4](../e-con-nguoi/04-kenh-trai-phep-va-an-tu.md) và [bài G11](11-gian-lan.md).

## 9. Liên hệ với data science

- **Hành động của mình thay đổi dữ liệu.** Backtest giả định thế giới đứng yên khi mình đặt lệnh. Đây là khác biệt giữa dự báo và ra quyết định, và là lý do người ta dùng mô phỏng hoặc học tăng cường ở bài toán này.
- **Lệnh nào được khớp là một mẫu bị chọn.** Chỉ nhìn các lệnh đã khớp thì kết luận sẽ lệch.
- **Sức chứa của chiến lược.** Lãi 1% với 100 triệu không có nghĩa là lãi 1% với 100 tỷ. Báo cáo một chiến lược thì phải kèm số tiền tối đa nó chịu được.

## 10. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Lệnh của mình đẩy giá, theo căn bậc hai của phần khối lượng mình chiếm.
    2. Mua nhanh thì đẩy giá, mua chậm thì chịu may rủi. Không có cách nào miễn phí cả hai.
    3. Người tạo lập sống nhờ khoảng chênh, và thua khi gặp người biết nhiều hơn.

**Một câu để góp chuyện:** "Quỹ lớn muốn mua một phần tư khối lượng ngày thì tự nó đã đẩy giá lên cả phần trăm rồi, đâu có dễ như mình."

## 11. Tự kiểm tra

**Câu 1.** Cổ phiếu dao động 3% một ngày. Lệnh của bạn bằng 4% khối lượng ngày. Giá bị đẩy khoảng bao nhiêu?

??? proof "Đáp án"
    $3\%\times\sqrt{0{,}04}=3\%\times0{,}2=0{,}6\%$.

**Câu 2.** Chiến lược lãi 0,8% mỗi lượt mua và bán, trước chi phí. Phí và thuế 0,4%. Mỗi chiều bị đẩy giá 0,3%. Còn lại bao nhiêu?

??? proof "Đáp án"
    $0{,}8-0{,}4-2\times0{,}3=-0{,}2\%$. Lỗ.

**Câu 3.** Vì sao khoảng chênh của cổ phiếu ít người mua bán thường rộng hơn?

??? proof "Đáp án"
    Mua vào rồi phải ôm lâu mới có người mua lại, nên rủi ro hàng tồn lớn. Và khi ít người giao dịch, phần người biết tin trong số đó có thể cao hơn. Cả hai làm nhà tạo lập đòi khoảng chênh lớn hơn.

## 12. Phần thêm cho ai muốn chạy code

Mô phỏng một nhà tạo lập gặp khách bình thường và khách biết tin.

```python
import numpy as np

rng = np.random.default_rng(0)
so_khach = 200_000
for nua_chenh in (15, 25, 35, 50):
    for biet_tin in (0.0, 0.1, 0.2):
        gioi = rng.random(so_khach) < biet_tin
        # khách thường: giá sau đó đi ngẫu nhiên. Khách biết tin: giá đi ngược nhà tạo lập 300 đồng
        gia_di = np.where(gioi, -300, rng.normal(0, 100, so_khach))
        lai = nua_chenh + gia_di
        dau = "lãi" if lai.mean() > 0 else "lỗ"
        print(f"nửa chênh {nua_chenh}, khách biết tin {biet_tin:.0%}: {dau} {lai.mean():+.0f} đồng")
```

---

Tiếp theo: [Bài G14. Dữ liệu trong app chứng khoán, ngân hàng](14-san-pham.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
