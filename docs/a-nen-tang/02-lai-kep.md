# A2. Lãi suất và lãi kép

!!! abstract "Học xong bài này"
    - Tính được 100 triệu lãi 7% một năm thì sau 10 năm thành bao nhiêu, và vì sao không phải 170 triệu.
    - Đổi được mọi kiểu nói về lãi, như "1% một tháng" hay "3 nghìn một ngày", ra cùng một đơn vị để so.
    - Biết hỏi đúng một câu trước khi ký giấy vay trả góp.

    **Phần A:** bài 2 trong 6. **Thời gian đọc:** khoảng 14 phút. **Cần biết trước:** [bài A1](01-lam-phat.md).

*Nhắc lại: ở [bài A1](01-lam-phat.md), giá cả tăng 3% một năm thì tiền cất trong tủ mất dần giá trị qua từng năm. Bài này dùng đúng phép tính đó, nhưng cho tiền lãi.*

## 1. Một câu hay nghe

> "Lãi kép là kỳ quan thứ tám của thế giới, Einstein nói đó!"

Câu này xuất hiện trong rất nhiều bài quảng cáo đầu tư. Ta tính thử xem lãi kép mạnh tới đâu, rồi cuối bài quay lại xem Einstein có nói vậy không.

!!! predict "Đoán thử trước khi đọc tiếp"
    1. 100 triệu, lãi 7% một năm, để yên 10 năm. Bạn có 170 triệu, 197 triệu hay 270 triệu?
    2. Vay 12 triệu, trả góp 12 tháng, "lãi chỉ 1% một tháng". Tính ra một năm là 12%, hay cao hơn?

## 2. Lãi của lãi

*(Ví dụ giả định.)* Bạn có 100 triệu, lãi 7% một năm. Có hai cách nhận lãi:

- **Rút lãi ra.** Năm nào cũng lấy 7 triệu tiền lãi về tiêu, trong sổ còn đúng 100 triệu.
- **Để lãi lại.** Cuối năm, 7 triệu tiền lãi nhập vào sổ và cũng bắt đầu sinh lãi.

Đi từng năm với cách thứ hai:

1. Hết năm 1: $100\times1{,}07=$ **107 triệu**.
2. Hết năm 2: $107\times1{,}07=$ **114,49 triệu**. Tiền lãi năm nay là 7,49 triệu, không phải 7. Phần 0,49 triệu dư ra là 7% của 7 triệu lãi năm ngoái.
3. Hết năm 3: $114{,}49\times1{,}07\approx$ **122,5 triệu**.

0,49 triệu trông không đáng kể. Nhưng nó lớn dần:

| Sau | Rút lãi ra tiêu, cộng cả tiền đã rút | Để lãi lại | Chênh |
|---:|---:|---:|---:|
| 1 năm | 107 | 107 | 0 |
| 5 năm | 135 | 140 | 5 |
| 10 năm | 170 | **197** | 27 |
| 20 năm | 240 | **387** | 147 |
| 30 năm | 310 | **761** | 451 |

*(Đơn vị: triệu đồng.)*

Đáp án cho câu đoán thứ nhất là **197 triệu**. 27 triệu chênh lệch là **lãi của lãi**.

![Lãi 7% một năm: đường thẳng khi rút lãi ra, đường cong khi để lãi lại](../assets/a2-lai-kep.svg)

## 3. Các thuật ngữ

- **Lãi đơn** (*simple interest*): lãi chỉ tính trên số tiền ban đầu. Cột thứ hai của bảng.
- **Lãi kép** (*compound interest*): lãi tính trên cả tiền ban đầu lẫn lãi đã có. Cột thứ ba.
- Công thức lãi kép: sau $n$ năm với lãi suất $r$, tiền được nhân với $(1+r)^n$. Ở đây là $1{,}07^{10}\approx1{,}97$.

Bạn đã gặp công thức này ở bài A1. Lạm phát 3% trong 10 năm chia sức mua của tiền cho $1{,}03^{10}$. Đó cũng là phép nhân dồn, chỉ là theo chiều có hại.

**Quy tắc 72** cũng dùng lại được: lấy 72 chia cho lãi suất là ra số năm để tiền gấp đôi. Lãi 7% thì khoảng $72:7\approx10$ năm. Khớp với con số 197 triệu ở trên.

## 4. Thời gian và lãi suất

Nhìn lại cột "Để lãi lại". 10 năm đầu, 100 triệu lãi được 97 triệu. 10 năm cuối, từ năm 20 tới năm 30, nó lãi thêm **374 triệu**. Cùng một lãi suất, cùng 10 năm. Khác nhau vì mười năm cuối bắt đầu từ một số tiền lớn hơn nhiều.

Vì vậy người ta hay khuyên "bắt đầu sớm". Thử kiểm tra bằng hai người. *(Ví dụ giả định, lãi 7% một năm, góp vào cuối mỗi năm.)*

- **M** góp 24 triệu một năm từ năm 25 tuổi, góp đúng 10 năm rồi ngừng hẳn. Tổng tiền góp là 240 triệu.
- **N** bắt đầu từ năm 35 tuổi, góp 24 triệu một năm trong 25 năm liền. Tổng tiền góp là 600 triệu.

Với lãi 7%, sau 10 năm góp M có khoảng 332 triệu. Để yên thêm 25 năm thì thành $332\times1{,}07^{25}\approx1.800$ triệu. Làm tương tự cho N, và cho mức lãi 5%, ta được số tiền lúc 60 tuổi:

| | Tiền đã góp | Nếu lãi 7% một năm | Nếu lãi 5% một năm |
|---|---:|---:|---:|
| M | 240 triệu | **1.800 triệu** | 1.022 triệu |
| N | 600 triệu | 1.518 triệu | **1.145 triệu** |

Với lãi 7%, M góp chưa bằng một nửa mà có nhiều hơn. Đây là ví dụ mà quảng cáo hay dùng.

Nhưng nhìn cột cuối. Chỉ đổi lãi từ 7% xuống 5%, N lại hơn. Vậy ví dụ này đúng hay sai là tùy con số lãi suất mà người viết chọn. Có ba điều quảng cáo thường không nói:

1. **Không ai bảo đảm được 7% một năm trong 35 năm.** Lãi tiết kiệm mỗi năm một khác. Cổ phiếu thì có năm tăng 41%, có năm giảm 33%, như [bài A4](04-rui-ro.md) sẽ cho thấy.
2. **1.800 triệu của 35 năm sau không phải 1.800 triệu hôm nay.** Nếu giá cả tăng 3% một năm, nó chỉ mua được lượng hàng bằng **640 triệu** bây giờ.
3. **Phí cũng nhân dồn.** [Bài B6](../b-cac-kenh/06-quy-mo-etf.md) tính rằng mất 2% phí mỗi năm thì sau 20 năm nhận ít hơn 31%.

Kết luận vừa phải hơn là: bắt đầu sớm có lợi, lãi suất càng cao thì lợi càng rõ, và không con số nào trong bảng là lời hứa.

## 5. Mức tăng trung bình mỗi năm

Vàng SJC từ cuối 2021 tới 24/12/2026 biến 100 triệu thành 213 triệu. Trung bình mỗi năm lãi bao nhiêu?

Cách hay bị làm sai là lấy 113% chia cho 5 năm, ra 22,6%. Thử lại sẽ thấy sai ngay: lãi 22,6% trong 5 năm liền thì 100 triệu phải thành 277 triệu.

Phải tìm con số mà **nhân dồn** 5 lần ra đúng 2,13. Đó là căn bậc 5. Lấy giá tiệm mua vào hôm nay chia cho giá tiệm bán ra cuối 2021, rồi gõ trong Excel `=(131.5/61.65)^(1/5)`, ra khoảng 1,164. Vậy vàng SJC tăng trung bình **16,4% một năm**.

Con số này gọi là **CAGR** (*compound annual growth rate*, tốc độ tăng trưởng kép hằng năm). Tính lại cả bảng năm năm của [bài 0](../index.md):

| Bỏ 100 triệu vào cuối 2021 | Bây giờ có | CAGR |
|---|---:|---:|
| Vàng miếng SJC | 213 triệu | 16,4% |
| Tiết kiệm, giả sử 5% mỗi năm | 128 triệu | 5,0% |
| Bitcoin | 114 triệu | 2,7% |
| Cổ phiếu, theo VN-Index, chưa tính cổ tức | 105 triệu | 1,0% |

CAGR làm mọi thứ trông như một đường đi êm. Thật ra không năm nào vàng tăng đúng 16,4%. Theo bảng từng năm ở bài 0, năm 2025 lãi 79%, năm 2026 lỗ 14%. CAGR trả lời "tới nơi thì được bao nhiêu", không trả lời "đường đi có xóc không". Và nó nói về năm năm đã qua, không nói gì về năm năm tới.

## 6. Lãi suất thật của khoản trả góp

Tới đây ta là người nhận lãi. Khi đi vay thì ngược lại, và có thêm một chỗ dễ nhầm: con số lãi suất người bán nói ra chưa chắc là lãi suất bạn thật sự trả.

*(Ví dụ giả định.)* Bạn vay 12 triệu, trả góp 12 tháng. Người bán nói "lãi 1% một tháng, tính trên số tiền vay". Mỗi tháng bạn trả:

- 1 triệu tiền gốc,
- 1% của 12 triệu, tức **120 nghìn** tiền lãi.

Cả năm trả $12\times120$ nghìn $=$ **1,44 triệu** tiền lãi. Lấy 1,44 chia cho 12 ra 12%. Nghe có vẻ đúng.

Nhưng bạn có được giữ 12 triệu suốt cả năm đâu. Tháng đầu bạn nợ 12 triệu, tháng sau còn 11, rồi 10, và tháng cuối chỉ còn nợ 1 triệu. **Trung bình bạn chỉ nợ 6,5 triệu.** Vậy mà tháng nào cũng trả lãi như đang nợ đủ 12:

$$
\frac{1{,}44}{6{,}5}\approx22\% .
$$

![Số tiền thật sự đang nợ giảm dần mỗi tháng, trong khi lãi vẫn tính trên 12 triệu](../assets/a2-lai-phang.svg)

22% là tính nhẩm. Tính chính xác thì là **21,5% một năm** (cách tính nằm ở phần code cuối bài). Đáp án cho câu đoán thứ hai: cao hơn 12% nhiều, gần gấp đôi.

Hai cách tính này có tên:

| Cách tính | Lãi tính trên | Vay 12 triệu, 1% một tháng, trả lãi tổng cộng |
|---|---|---:|
| **Lãi phẳng** (*flat rate*) | số tiền vay lúc đầu, tháng nào cũng vậy | $1\%\times12\times12=1{,}44$ triệu |
| **Dư nợ giảm dần** (*reducing balance*) | số tiền còn nợ | $1\%\times(12+11+\dots+1)=0{,}78$ triệu |

Cùng nói "1% một tháng", mà tiền lãi khác nhau gần hai lần. Lãi phẳng còn hay được gọi là "tính trên dư nợ gốc". Tên này dễ gây nhầm, vì nghe như là gốc còn nợ, trong khi ý của nó là gốc **ban đầu**.

Đây là con số có thật. Công ty tài chính Home Credit ghi trên trang của họ: lãi suất tối đa khi vay tiền mặt là 49,5% một năm theo dư nợ giảm dần, **tương đương lãi phẳng 2,4% một tháng**. Người nghe "2,4% một tháng" khó mà đoán ra gần 50% một năm.

**Câu cần hỏi trước khi ký:** "Quy ra phần trăm một năm trên dư nợ thực tế là bao nhiêu, và cộng hết lại thì phải trả bao nhiêu tiền?" Bạn có quyền hỏi vế đầu: khi ngân hàng hay công ty tài chính tính lãi theo kiểu khác, quy định bắt họ phải ghi mức quy đổi đó trong thỏa thuận cho vay. Còn vế sau thì chắc ăn nhất, vì tổng số tiền không có cách nói nào làm nhỏ đi được.

## 7. Đổi mọi lãi suất ra một năm

Người cho vay thường chọn đơn vị thời gian nào nghe nhỏ nhất. Muốn so thì đổi tất cả ra một năm:

| Bạn nghe | Đổi ra một năm |
|---|---:|
| Tiết kiệm 12 tháng ở Vietcombank, 21/12/2026: "6,8% một năm" | 6,8% |
| Trả góp: "1% một tháng, tính trên số tiền vay ban đầu" | khoảng 21,5% |
| Thẻ tín dụng Techcombank Visa hạng chuẩn: "39,8% một năm" | 39,8% |
| Thẻ tín dụng VPBank: "3,99%", là lãi **một tháng** (biểu phí không ghi đơn vị, đơn vị lấy từ Báo Đầu tư 12/2025) | 47,9% |
| Vay nóng: "3 nghìn một ngày cho mỗi triệu" | **109,5%** |

Hàng cuối: 3 nghìn trên 1 triệu là 0,3% một ngày, nhân 365 ngày ra 109,5% một năm. "3 nghìn" nghe như tiền gửi xe. *(Lãi tiết kiệm cuối năm 2026 đã cao hơn mức 5,2% của đầu năm ở bài 0. Các hàng trong bảng chỉ nhân với số kỳ trong năm, chưa tính lãi của lãi. Nếu không trả mà để lãi nhập vào nợ thì còn cao hơn.)*

Thẻ tín dụng chỉ tính lãi khi bạn không trả hết số tiền trong sao kê. Trả đủ và đúng hạn thì các khoản mua sắm thường được miễn lãi. [Bài A6](06-truoc-khi-dau-tu.md) sẽ tính chuyện gì xảy ra khi mỗi tháng chỉ trả mức tối thiểu.

## 8. Pháp lý ở Việt Nam

*Tra ngày 25/12/2026.*

- **Bên cho vay không phải ngân hàng hay công ty tài chính:** lãi thỏa thuận không được vượt **20% một năm** (Điều 468 Bộ luật Dân sự 2015). Mức này áp dụng cho cá nhân, và cho cả công ty hay app không có giấy phép của tổ chức tín dụng. Phần vượt quá không có hiệu lực, tức là người vay không phải trả phần đó.
- **Cho vay lãi nặng** có thể bị xử lý hình sự khi lãi từ gấp 5 lần mức trên, tức từ **100% một năm**, và thu lợi bất chính từ 30 triệu đồng (Điều 201 Bộ luật Hình sự). Thu lợi dưới 30 triệu vẫn có thể bị xử lý, nếu trước đó đã bị phạt hành chính hoặc kết án về việc này mà còn tái phạm. Tháng 10/2026, công an Hưng Yên khởi tố một người bị cho là đã cho vay 500 triệu với giá đúng "3.000 đồng một triệu một ngày". Khởi tố chưa phải là kết luận có tội. Từ 1/3/2027, bộ luật mới (Điều 184) phạt nặng hơn: ngay từ mức 30 triệu đã có thể bị phạt tù.
- **Ngân hàng và công ty tài chính** theo luật riêng, nên mức trần 20% không áp dụng cho họ. Nếu họ tính lãi kiểu phẳng thì thỏa thuận cho vay phải ghi thêm mức lãi quy đổi theo năm trên dư nợ thực tế (Điều 13 Thông tư 39/2016/TT-NHNN). Vì vậy thẻ tín dụng lãi gần 40% và khoản vay lãi 49,5% vẫn được phép. Được phép không có nghĩa là rẻ.

## 9. Đọc lại câu ban đầu

Trang Quote Investigator, chuyên truy tìm nguồn gốc các câu trích dẫn, **không tìm thấy bằng chứng đáng kể nào** cho thấy Einstein từng nói câu đó. Bản in gần giống nhất mà họ tìm được là một mẩu **quảng cáo** của một công ty tiết kiệm và cho vay ở Mỹ năm 1925, không ghi tên ai. Lần sớm nhất họ thấy câu này được gán cho Einstein là năm 1988, hơn 30 năm sau khi ông mất.

Phép tính lãi kép thì đúng, ai cũng tự kiểm tra được. Khi một lời mời đầu tư phải mượn tên người nổi tiếng thay vì đưa ra phép tính, hãy xem kỹ phần còn lại.

## 10. Liên hệ với data science

- **Churn cũng là lãi kép, theo chiều âm.** Mỗi tháng mất 5% khách nghe ít. Sau 12 tháng còn $0{,}95^{12}\approx54\%$, tức mất gần một nửa.
- **Muốn nhìn tăng trưởng kép thì dùng trục log.** Trên trục thường, đường cong ở mục 2 trông như bùng nổ ở cuối. Trên trục log nó là một đường thẳng, vì tốc độ tăng không hề đổi. Trước khi kết luận "gần đây tăng tốc", hãy thử vẽ lại bằng trục log.
- **Trung bình cộng và trung bình nhân.** CAGR là trung bình nhân: `np.prod(1 + r) ** (1 / n) - 1`. Lấy `r.mean()` cho dữ liệu lãi lỗ sẽ ra con số đẹp hơn thật.
- **Sai số nhỏ cũng nhân dồn.** Lãi suất đoán lệch 2 điểm phần trăm đã đổi người thắng ở mục 4. Mọi dự báo dài hạn có phép nhân dồn đều nhạy như vậy với con số đầu vào.

## 11. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Lãi kép là lãi của lãi. 7% một năm trong 10 năm là gần gấp đôi, không phải thêm 70%.
    2. Muốn so các mức lãi thì đổi hết ra một năm, tính trên số tiền thật sự còn nợ.
    3. Bảng tính lãi kép 30 năm chỉ đúng khi lãi suất đứng yên 30 năm. Không ai hứa được điều đó.

**Một câu để góp chuyện:** "Trả góp lãi phẳng 1% một tháng thì tính ra hơn 21% một năm đấy, vì mình trả dần gốc mà lãi vẫn tính trên số vay ban đầu."

## 12. Tự kiểm tra

**Câu 1.** Một quỹ quảng cáo: "5 năm lãi 50%, tức trung bình 10% một năm". Sai ở đâu?

??? proof "Đáp án"
    Nếu lãi 10% một năm nhân dồn 5 năm thì được $1{,}1^5\approx1{,}61$, tức lãi 61%. Lãi 50% trong 5 năm thì CAGR là căn bậc 5 của 1,5, tức `1.5^(1/5)`, ra khoảng 1,084. Vậy là 8,4% một năm.

**Câu 2.** App cho vay ghi "chỉ 2 nghìn một ngày cho mỗi triệu". Một năm là bao nhiêu phần trăm?

??? proof "Đáp án"
    2 nghìn trên 1 triệu là 0,2% một ngày. $0{,}2\%\times365=73\%$ một năm, chưa tính lãi của lãi. Nếu app đó không phải của ngân hàng hay công ty tài chính được cấp phép thì mức này đã vượt xa trần 20% ở mục 8.

**Câu 3.** Cửa hàng A bán trả góp lãi phẳng 1% một tháng. Cửa hàng B lãi 1,5% một tháng trên dư nợ giảm dần. Cùng vay 12 triệu trong 12 tháng, mỗi tháng trả 1 triệu tiền gốc. Bên nào trả lãi ít hơn?

??? proof "Đáp án"
    A: $12\times0{,}12=1{,}44$ triệu. B: lãi tính trên 12, rồi 11, tới 1. Cộng lại là 78, nhân 1,5% ra 1,17 triệu. B ít hơn, dù con số nghe lớn hơn.

## 13. Phần thêm cho ai muốn chạy code

```python
import numpy as np

nam = np.array([1, 5, 10, 20, 30])
print("rút lãi ra:", 100 + 7 * nam)
print("để lãi lại:", (100 * 1.07**nam).round(1))

cagr = (131.5 / 61.65) ** (1 / 5) - 1  # vàng SJC: giá tiệm mua lại hôm nay / giá bán ra cuối 2021
print("CAGR của vàng SJC:", round(100 * cagr, 1))


def lai_that(lai_phang, so_thang=12):
    """Tìm lãi suất tháng để các khoản trả góp vừa đủ trả hết nợ, bằng cách thử dần."""
    tra = 1 / so_thang + lai_phang
    thap, cao = 0.0, 1.0
    for _ in range(60):
        r = (thap + cao) / 2
        no = 1.0
        for _ in range(so_thang):
            no = no * (1 + r) - tra
        thap, cao = (thap, r) if no > 0 else (r, cao)  # còn nợ nghĩa là r đang quá cao
    return 12 * r


print("lãi phẳng 1% một tháng:", round(100 * lai_that(0.01), 1), "% một năm")
print("lãi phẳng 2,4% một tháng:", round(100 * lai_that(0.024), 1), "% một năm")
```

Dòng cuối in ra 49,5 khi lấy kỳ hạn 12 tháng, khớp với con số Home Credit công bố (trang của họ không ghi kỳ hạn). Thử đổi `so_thang` thành 24 hay 36 xem lãi thật thay đổi ra sao.

---

Tiếp theo: [Bài A3. Tiền hôm nay và tiền ngày mai](03-gia-tri-hien-tai.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
