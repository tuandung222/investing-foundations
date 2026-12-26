# A3. Tiền hôm nay và tiền ngày mai

!!! abstract "Học xong bài này"
    - Đổi được một khoản tiền trong tương lai ra giá trị hôm nay.
    - So được "trả góp 0%" với "trả ngay được giảm giá" bằng một phép tính.
    - Hiểu vì sao lãi suất tăng thì trái phiếu, cổ phiếu, nhà đất thường bị kéo giá xuống.

    **Phần A:** bài 3 trong 6. **Thời gian đọc:** khoảng 13 phút. **Cần biết trước:** [bài A2](02-lai-kep.md).

*Nhắc lại: ở [bài A2](02-lai-kep.md), ta đi tới: 100 triệu hôm nay, lãi 7%, thành 107 triệu sau một năm. Bài này đi lùi: 107 triệu của năm sau đáng giá bao nhiêu hôm nay?*

## 1. Một câu hay nghe

> "Trả góp 0% mà, dại gì trả ngay!"

Nghe rất hợp lý. Vẫn từng ấy tiền, được trả chậm mà không mất lãi. Nhưng cũng cửa hàng đó, trả ngay thì được giảm một triệu. Vậy cách nào rẻ hơn?

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Bạn gửi tiết kiệm được 7% một năm. Có người chắc chắn trả bạn 100 triệu, nhưng là 10 năm nữa. Lời hứa đó đáng giá khoảng bao nhiêu hôm nay: 90, 70 hay 50 triệu?
    2. Lãi tiết kiệm đang là 6,8% một năm. Điện thoại giá 24 triệu. Góp 0% trong 12 tháng, mỗi tháng 2 triệu. Hoặc trả ngay thì còn 23 triệu. Cách nào có lợi hơn?

## 2. Đi tới và đi lùi

*(Ví dụ giả định, gửi tiết kiệm được 7% một năm.)* Có hai phong bì, bạn được chọn một:

- Phong bì A: **100 triệu, nhận hôm nay**.
- Phong bì B: **107 triệu, nhận đúng một năm nữa**, chắc chắn có.

Đem phong bì A đi gửi tiết kiệm, một năm sau bạn có $100\times1{,}07=107$ triệu. Bằng đúng phong bì B. Vậy với bạn hai phong bì **đáng giá như nhau**.

Từ đó suy ra cách đi lùi. Muốn biết một khoản tiền năm sau đáng giá bao nhiêu hôm nay thì chia cho 1,07:

$$
\frac{107}{1{,}07}=100 .
$$

Phong bì C ghi 105 triệu, nhận sau một năm? $105:1{,}07\approx98$ triệu. Vậy C kém hơn A, dù con số ghi trên phong bì lớn hơn.

Cách nghĩ gọn lại: **tiền của hai thời điểm khác nhau là hai đơn vị khác nhau**, như USD và tiền Việt. Phải đổi về cùng một thời điểm rồi mới cộng trừ hay so sánh được. Lãi suất chính là tỷ giá để đổi.

## 3. Các thuật ngữ

- **Giá trị hiện tại** (*present value*, PV): số tiền hôm nay đáng giá bằng khoản tiền trong tương lai. PV của 107 triệu năm sau là 100 triệu.
- **Giá trị tương lai** (*future value*, FV): chiều ngược lại.
- **Chiết khấu** (*discounting*): việc chia lùi về hôm nay. Khác với "chiết khấu" ở cửa hàng, vốn chỉ là giảm giá.
- **Lãi suất chiết khấu** (*discount rate*): con số dùng để chia, ở đây là 7%.

Với khoản tiền của $n$ năm nữa thì chia cho $(1+r)$ đúng $n$ lần:

| 100 triệu nhận sau | Lãi suất 5% | Lãi suất 7% | Lãi suất 10% |
|---:|---:|---:|---:|
| 1 năm | 95 | 93 | 91 |
| 5 năm | 78 | 71 | 62 |
| 10 năm | 61 | **51** | 39 |
| 20 năm | 38 | 26 | 15 |

*(Giá trị hôm nay, triệu đồng.)*

Đáp án cho câu đoán thứ nhất là khoảng **50 triệu**. Hai điều nên nhớ từ bảng này: tiền càng xa thì càng ít giá trị, và lãi suất càng cao thì nó mất giá trị càng nhanh.

!!! note "Đây không phải là lạm phát"
    Bảng này trông giống bảng sức mua ở [bài A1](01-lam-phat.md) vì cùng một phép chia. Nhưng lý do khác nhau. Lạm phát là **giá cả tăng**. Còn ở đây, kể cả giá cả đứng yên, 100 triệu hôm nay vẫn hơn 100 triệu năm sau, vì trong năm đó nó sinh lãi được.

## 4. So sánh trả góp 0% và trả ngay

Quay lại chiếc điện thoại 24 triệu. Coi như bạn có sẵn tiền, gửi được 6,8% một năm, tức khoảng 0,567% một tháng. *(Giả định cho dễ tính: rút lúc nào cũng được đúng lãi này. Ngoài đời rút từng tháng thì lãi thấp hơn, nên trả góp còn kém lợi hơn một chút.)*

**Cách 1, trả ngay:** mất 23 triệu.

**Cách 2, trả góp:** 12 lần, mỗi lần 2 triệu, lần đầu sau một tháng. Đổi từng lần về hôm nay. Lần đầu là $2:1{,}00567\approx1{,}989$ triệu, lần hai thì chia hai lần, cứ thế:

| Lần trả | Số tiền | Đáng giá hôm nay |
|---:|---:|---:|
| 1 | 2 triệu | 1,989 |
| 2 | 2 triệu | 1,978 |
| … | … | … |
| 12 | 2 triệu | 1,869 |
| **Cộng** | 24 triệu | **23,14** |

23,14 so với 23. Trả ngay **rẻ hơn khoảng 140 nghìn**. Đó là đáp án cho câu đoán thứ hai, và hai cách gần như ngang nhau.

Phép tính này cho ra một con số tiện dùng. Được trả chậm trong 12 tháng, với lãi 6,8%, đáng giá $24-23{,}14=0{,}86$ triệu, tức khoảng **3,6% giá món hàng**. Vậy:

- Trả ngay được giảm **nhiều hơn** 3,6%: trả ngay lợi hơn.
- Trả ngay được giảm **ít hơn** 3,6%, hoặc không giảm: trả góp 0% lợi hơn, nếu thật sự không mất phí.

Chữ "nếu" cuối cùng rất quan trọng. Nhiều chương trình lãi 0% nhưng có **phí chuyển đổi trả góp**. Có nơi miễn phí, có nơi thu. Ví dụ biểu phí của Techcombank ghi 4,2% cho kỳ hạn 12 tháng khi trả góp học phí ở một hệ thống giáo dục. Mất 4,2% để được một thứ đáng giá 3,6% thì không còn lời.

Và còn một điều phép tính không thấy: trễ một kỳ là có thể bị tính lãi và phí phạt như ở [bài A2](02-lai-kep.md). Được trả chậm chỉ có lợi khi số tiền kia thật sự nằm yên trong tài khoản, không bị tiêu vào việc khác.

## 5. Nhiều khoản tiền trong nhiều năm

*(Ví dụ giả định.)* Một lời mời: "Đóng 100 triệu hôm nay, mỗi năm nhận về 10 triệu trong 20 năm. Tổng cộng nhận **200 triệu, gấp đôi!**"

Cộng 20 lần 10 triệu ra 200 triệu là cộng 20 đơn vị khác nhau. Phải đổi từng khoản về hôm nay trước. Với lãi suất 7%:

- Khoản đầu tiên, sau 1 năm: $10:1{,}07\approx9{,}3$ triệu.
- Khoản thứ mười: $10:1{,}07^{10}\approx5{,}1$ triệu.
- Khoản cuối cùng: $10:1{,}07^{20}\approx2{,}6$ triệu.

![20 khoản tiền bằng nhau, đổi về hôm nay thì khoản càng xa càng nhỏ](../assets/a3-dong-tien.svg)

Cộng cả 20 khoản đã đổi lại được **106 triệu**. Vậy lời mời này không phải gấp đôi. Với người gửi được 7%, nó hơn việc gửi tiết kiệm một chút, khoảng 6 triệu.

Đổi lãi suất thì kết luận đổi theo. *(Bảng này coi như chắc chắn nhận đủ cả 20 năm và không cần rút ra giữa chừng. Lời mời ngoài đời hiếm khi được như vậy.)*

| Lãi suất chiết khấu | 20 khoản tiền đáng giá hôm nay | So với 100 triệu phải đóng |
|---:|---:|---|
| 5% | 125 triệu | đáng giá hơn |
| 7% | 106 triệu | đáng giá hơn một chút |
| 7,75% | 100 triệu | hòa |
| 10% | 85 triệu | kém hơn |

Mức 7,75% là chỗ hai bên bằng nhau. Con số đó gọi là **IRR** (*internal rate of return*, tỷ suất hoàn vốn nội bộ). Nó trả lời gọn câu hỏi cần nhất: lời mời này **tương đương một khoản gửi tiết kiệm lãi bao nhiêu phần trăm**. Excel và Google Sheets có sẵn hàm `IRR`: ghi $-100$ ở ô đầu, hai mươi số 10 ở các ô sau, là ra.

Vì vậy khi nghe "tổng quyền lợi nhận được là…", hãy hỏi lại hai câu: tiền về vào **những năm nào**, và **IRR là bao nhiêu**. Cách này dùng được cho bảo hiểm liên kết đầu tư ([bài B13](../b-cac-kenh/13-huu-tri-bao-hiem.md)), trái phiếu, và cả lời mời góp vốn của người quen.

## 6. Cách chọn lãi suất chiết khấu

Không có một con số đúng cho tất cả mọi người. Câu hỏi để chọn là: *nếu không bỏ tiền vào đây thì số tiền này đang làm gì?*

- **Tiền đang nằm trong sổ tiết kiệm lãi 6,8%:** dùng 6,8%.
- **Đang nợ thẻ tín dụng lãi 34,8%:** dùng 34,8%, vì mỗi đồng không đem trả nợ đang làm bạn mất từng ấy.

Thứ phải bỏ qua khi chọn một việc gọi là **chi phí cơ hội** (*opportunity cost*).

Còn một chuyện nữa: lời hứa có **chắc** không? *(Ví dụ giả định.)* Bạn thân mượn 100 triệu, hứa năm sau trả 107. Bạn nghĩ có 10% khả năng mất trắng. Tính trung bình thì nhận về $90\%\times107=96{,}3$ triệu, đổi về hôm nay chỉ còn $96{,}3:1{,}07=90$ triệu. Lời hứa kém chắc chắn thì đáng giá ít hơn.

Trên thị trường, người ta thường gộp luôn sự kém chắc chắn vào lãi suất: thứ gì rủi ro hơn thì chiết khấu bằng con số cao hơn. Vì vậy cùng hứa trả 10 triệu mỗi năm, trái phiếu của một công ty yếu bán rẻ hơn trái phiếu chính phủ.

## 7. Quan hệ giữa lãi suất và giá

Bảng ở mục 5 có một điều dễ bỏ qua. 20 khoản tiền không đổi một đồng nào. Chỉ có lãi suất đi từ 5% lên 10%, mà giá trị rơi từ 125 xuống 85 triệu, mất gần một phần ba.

Đây là ý quan trọng nhất của bài. Rất nhiều thứ người ta mua bán thực ra là **một chuỗi tiền trong tương lai**:

| Thứ được mua bán | Chuỗi tiền tương lai | Học kỹ ở |
|---|---|---|
| Trái phiếu | lãi định kỳ, cuối cùng trả lại gốc | [bài B2](../b-cac-kenh/02-trai-phieu-chinh-phu.md), [B3](../b-cac-kenh/03-trai-phieu-doanh-nghiep.md) |
| Cổ phiếu | lợi nhuận và cổ tức của công ty | [bài B4](../b-cac-kenh/04-co-phieu.md), D3 |
| Nhà cho thuê | tiền thuê nhà | [bài B8](../b-cac-kenh/08-bat-dong-san.md) |

Lãi suất tăng thì các chuỗi tiền này bị chia cho một số lớn hơn. Nếu bản thân tiền nhận về không tăng theo, giá trị hôm nay giảm xuống. 

Thử với một thứ trả 10 triệu mỗi năm **mãi mãi**. Lãi suất 5% thì phải gửi 200 triệu mới có 10 triệu tiền lãi mỗi năm mà gốc còn nguyên. Vậy thứ đó đáng giá $10:5\%=200$ triệu. Lãi suất lên 8% thì chỉ cần gửi $10:8\%=125$ triệu là đủ. Đó là phép tính ở [bài C5](../c-thi-truong/05-lai-suat-fed.md), dùng để giải thích một phần chuyện vì sao một cuộc họp của Fed kéo theo cả chứng khoán Việt Nam.

Vàng và bitcoin không trả đồng nào định kỳ, nên không tính được theo cách này. Đó là một lý do người ta cãi nhau mãi về giá "đúng" của chúng.

??? note "Vì sao cộng mãi mãi mà không ra vô tận"
    Vì các khoản càng xa càng nhỏ đi. Với 5%: khoản đầu 9,5 triệu, khoản thứ 50 chỉ còn 0,87 triệu, khoản thứ 100 còn 0,08 triệu. Cộng tới vô tận thì dừng ở 200.

## 8. Liên hệ với data science

- **Discount factor trong reinforcement learning** chính là phép chia này. $\gamma=\frac{1}{1+r}$. Lãi suất 7% tương ứng $\gamma\approx0{,}93$. Khi chọn $\gamma=0{,}99$ cho mỗi bước, bạn đang nói phần thưởng sau 100 bước chỉ còn đáng giá $0{,}99^{100}\approx37\%$.
- **Giá trị vòng đời khách hàng** (*customer lifetime value*, CLV): khách mang về 1 triệu một năm trong 5 năm không đáng giá 5 triệu hôm nay. Với 10% thì là 3,8 triệu. Bỏ quên bước này thì đội marketing sẽ chi quá tay để có khách mới.
- **Coi chừng đơn vị thời gian.** Lãi 6,8% một năm chia 12 ra 0,567% một tháng, nhưng nhân dồn 12 tháng lại ra 7,0%. Cách đổi khớp hoàn toàn là $1{,}068^{1/12}-1\approx0{,}55\%$. Sai khác nhỏ trong một năm, lớn dần trong 20 năm.

## 9. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Tiền của hai thời điểm là hai đơn vị khác nhau. Đổi về cùng một ngày rồi mới so.
    2. "Tổng cộng nhận được" không nói lên điều gì. Hỏi tiền về năm nào, và IRR bao nhiêu.
    3. Lãi suất tăng thì giá trị hôm nay của những khoản tiền cố định trong tương lai giảm.

**Một câu để góp chuyện:** "Góp 0% một năm đáng giá cỡ 3 tới 4% giá món hàng thôi. Trả ngay mà được giảm nhiều hơn thì trả ngay."

## 10. Tự kiểm tra

**Câu 1.** Thưởng Tết: nhận 50 triệu ngay, hoặc 52 triệu sau một năm. Bạn gửi tiết kiệm được 6,8%. Chọn cái nào?

??? proof "Đáp án"
    $52:1{,}068\approx48{,}7$ triệu, ít hơn 50. Nhận ngay lợi hơn. Tính theo chiều kia cũng vậy: 50 triệu gửi một năm thành 53,4 triệu, nhiều hơn 52.

**Câu 2.** Một gói bảo hiểm ghi: "Đóng tổng cộng 200 triệu, năm thứ 20 nhận 400 triệu". Biết vậy đã đủ để đánh giá chưa?

??? proof "Đáp án"
    Chưa. Cần biết 200 triệu đó đóng vào những năm nào. *(Ví dụ.)* Đóng hết ngay hôm nay thì IRR khoảng 3,5% một năm, vì $1{,}035^{20}\approx2$. Đóng rải ra 10 năm đầu, mỗi đầu năm 20 triệu, thì IRR khoảng 4,5% (tính bằng hàm `IRR` của Excel). Tiền đóng muộn hơn nên cùng 400 triệu mà lãi suất cao hơn. Cũng cần tách phần nào là tiền bảo hiểm, phần nào là đầu tư, và phần nào được cam kết chắc chắn.

**Câu 3.** Lãi suất giảm mạnh. Theo riêng phép tính trong bài, giá trái phiếu đang bán trên thị trường sẽ thế nào?

??? proof "Đáp án"
    Tăng. Các khoản tiền trái phiếu sẽ trả không đổi, nhưng được chia cho số nhỏ hơn nên giá trị hôm nay lớn hơn.

## 11. Phần thêm cho ai muốn chạy code

```python
import numpy as np


def gia_tri_hom_nay(tien, lai):
    """tien[k] là số tiền nhận sau k + 1 kỳ, lai là lãi suất mỗi kỳ."""
    ky = np.arange(1, len(tien) + 1)
    return (np.array(tien) / (1 + lai) ** ky).sum()


print("góp 12 tháng:", gia_tri_hom_nay([2] * 12, 0.068 / 12).round(2), "triệu")
for lai in (0.05, 0.07, 0.10):
    print(f"20 năm, lãi {lai:.0%}:", gia_tri_hom_nay([10] * 20, lai).round(1), "triệu")


def irr(bo_ra, nhan_ve):
    """Lãi suất làm hai bên bằng nhau. Chia đôi khoảng tìm kiếm cho tới khi đủ sát."""
    thap, cao = 0.0, 1.0
    for _ in range(60):
        giua = (thap + cao) / 2
        if gia_tri_hom_nay(nhan_ve, giua) > bo_ra:
            thap = giua
        else:
            cao = giua
    return giua


print("IRR của lời mời ở mục 5:", round(100 * irr(100, [10] * 20), 2), "% một năm")
```

---

Tiếp theo: [Bài A4. Rủi ro](04-rui-ro.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
