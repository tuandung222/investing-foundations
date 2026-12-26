# G5. Dự báo độ dao động

!!! abstract "Học xong bài này"
    - Hiểu vì sao đoán "mai động hay êm" dễ hơn so với đoán "mai lên hay xuống".
    - So được ba cách đoán độ dao động trên VN-Index.
    - Kể được người ta dùng dự báo này để làm gì.

    **Phần G:** bài 5 trong 15. **Thời gian đọc:** khoảng 16 phút. **Cần biết trước:** [bài A4](../a-nen-tang/04-rui-ro.md), [bài G4](04-du-bao-gia.md).

*Nhắc lại: bài G4 cho thấy chiều của ngày mai gần như không đoán được. Bài này đổi câu hỏi, và lần này dữ liệu có trả lời.*

## 1. Một câu hay nghe

> "Thị trường đang giật dữ lắm, mấy hôm tới chắc còn giật."

Người nói câu này không đoán lên hay xuống. Họ chỉ đoán là **còn động**. Nghe mơ hồ hơn, nhưng đây lại là câu có cơ sở hơn.

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Sau một ngày VN-Index lên hoặc xuống hơn 2%, ngày hôm sau có động hơn bình thường không?
    2. Muốn đoán độ dao động của 20 phiên tới, dùng cách nào tốt hơn: chép lại đúng 20 phiên vừa qua, hay lấy trung bình của nhiều năm?

## 2. Khái niệm độ dao động

*(Ví dụ giả định.)* Hai cổ phiếu, bốn ngày:

| | Ngày 1 | Ngày 2 | Ngày 3 | Ngày 4 | Độ lệch chuẩn |
|---|---:|---:|---:|---:|---:|
| Cổ phiếu Êm | +1% | −1% | +1% | −1% | 1% |
| Cổ phiếu Động | +4% | −4% | +4% | −4% | **4%** |

Trung bình cả hai đều bằng 0. Nhưng cầm cổ phiếu Động thì tim đập nhanh hơn. Con số ở cột cuối, độ lệch chuẩn của lợi suất, chính là **độ dao động** (*volatility*, dân trong nghề hay gọi tắt là "vol"). Bài A4 gọi nó là "mức dao động", vẫn là một thứ.

Báo chí hay viết độ dao động **theo năm**. Một năm có khoảng 250 phiên. Phương sai của 250 ngày cộng lại thì gấp 250 lần, nên độ lệch chuẩn chỉ gấp $\sqrt{250}\approx15{,}8$ lần. VN-Index dao động 1,22% một ngày, tức khoảng $1{,}22\times15{,}8\approx19\%$ một năm. *(Phép đổi này coi các ngày độc lập với nhau, nên chỉ là gần đúng.)*

## 3. Ngày động kéo theo ngày động

Đây là VN-Index đầu tháng 4/2025:

| 3/4 | 4/4 | 8/4 | 9/4 | 10/4 | 11/4 |
|---:|---:|---:|---:|---:|---:|
| −6,7% | −1,6% | −6,4% | −3,4% | +6,8% | +4,6% |

Nhìn dấu thì không đoán được: bốn phiên liền rơi rồi bật mạnh. Nhìn **độ lớn** thì khác: ngày lớn đứng cạnh ngày lớn.

Đếm trên toàn bộ dữ liệu từ 2017:

| Hôm nay | Số ngày | Hôm sau lệch trung bình | Hôm sau tăng |
|---|---:|---:|---:|
| Lên hoặc xuống hơn 2% | 195 | **1,5%** | 60% số ngày |
| Lên hoặc xuống dưới 0,5% | 1.047 | 0,7% | 53% số ngày |

Sau một ngày động, hôm sau lệch gấp đôi so với sau một ngày êm. Đó là đáp án cho câu đoán thứ nhất. Đừng đọc con số 60% ở cột cuối là tín hiệu mua. Chỉ có 195 ngày như vậy, nên lệch 4 điểm so với mức chung 56% vẫn nằm trong khoảng tình cờ (khoảng 7 điểm mỗi phía).

Hiện tượng này có tên là **dao động dồn cụm** (*volatility clustering*).

![Độ lớn thay đổi mỗi ngày của VN-Index: những ngày động dồn thành từng cụm](../assets/g5-don-cum.svg)

So sánh trực tiếp hai bài toán. Cắt dữ liệu thành 115 đoạn, mỗi đoạn 20 phiên không chồng lên nhau, rồi xem đoạn trước có liên quan gì tới đoạn sau:

| | Tương quan giữa đoạn trước và đoạn sau |
|---|---:|
| Tổng lợi suất (chiều) | −0,01 |
| Độ dao động (độ lớn) | **0,38** |

Đoán chiều thì gần như bằng không. Đoán độ lớn thì có tín hiệu. *(Con số 0,38 còn tùy chỗ bắt đầu cắt đoạn. Cắt lệch đi vài phiên thì nó nằm trong khoảng 0,20 tới 0,39, còn của chiều thì từ −0,06 tới 0,09.)*

## 4. Kéo về mức bình thường

Dồn cụm mới là một nửa câu chuyện. Xếp 115 đoạn đó theo độ dao động rồi chia làm ba nhóm:

| Nhóm | 20 phiên trước | 20 phiên sau |
|---|---:|---:|
| Êm nhất | 0,59% | 0,78% |
| Ở giữa | 0,95% | 1,18% |
| Động nhất | 1,68% | 1,27% |

Đọc theo hai chiều:

- **Đọc dọc cột cuối:** sau đoạn êm thì đoạn tới vẫn êm hơn. Đây là dồn cụm.
- **Đọc ngang hàng cuối:** đoạn động nhất dịu bớt, từ 1,68% còn 1,27%. Đoạn êm nhất thì tăng lên. Cả hai cùng đi về phía mức bình thường, khoảng 1,07% cho một đoạn 20 phiên. Đây là **kéo về trung bình** (*mean reversion*).

Vậy câu "đang giật dữ thì còn giật" đúng một nửa. Đúng hơn: **còn động hơn bình thường, nhưng nhiều khả năng bớt động so với bây giờ.**

![Độ dao động 20 phiên trước và 20 phiên sau: có liên quan, nhưng bị kéo về mức bình thường](../assets/g5-keo-ve.svg)

## 5. Ba cách đoán

Đoán độ dao động của 20 phiên tới, chỉ dùng dữ liệu tới hôm nay. Để dễ so, lấy một ngày mà 20 phiên vừa qua dao động **2%**, còn các đoạn 20 phiên trong nhiều năm dao động trung bình **1,1%**.

| Cách | Làm thế nào | Đoán cho ví dụ này |
|---|---|---:|
| 1. Trung bình dài hạn | Lấy trung bình độ dao động của mọi đoạn 20 phiên đã qua. Đây là baseline | 1,1% |
| 2. Chép lại | Lấy đúng độ dao động của 20 phiên vừa qua | 2% |
| 3. Trộn | Pha 20 phiên vừa qua với một mức chung, tỷ lệ pha do hồi quy tự học | 1,36% |

Cách 3 là một hồi quy tuyến tính bình thường, mỗi ngày học lại. Tới cuối năm 2026, công thức nó học được là

$$
\text{đoán}=0{,}74+0{,}31\times\text{20 phiên vừa qua}.
$$

Với ví dụ trên: $0{,}74+0{,}31\times2=1{,}36\%$. Nếu 20 phiên vừa qua chỉ dao động 0,5% thì nó đoán $0{,}74+0{,}31\times0{,}5\approx0{,}90\%$. Vừa rồi động thì đoán cao hơn, đó là dồn cụm. Nhưng không cao bằng vừa rồi, đó là kéo về trung bình. Công thức tự học được cả hai ý ở mục 3 và mục 4.

Cho ba cách thi đấu, mỗi ngày từ đầu 2021 đoán một lần, tổng cộng 1.470 lần:

| Cách | Sai trung bình | R² so với cách 1 |
|---|---:|---:|
| 1. Trung bình dài hạn | 0,400 | 0 |
| 2. Chép lại | 0,440 | −0,48 |
| 3. Trộn | **0,379** | **+0,04** |

*(Sai trung bình tính bằng điểm phần trăm một ngày.)*

Đáp án cho câu đoán thứ hai: **trung bình nhiều năm tốt hơn** chép lại 20 phiên vừa qua. Chép lại phản ứng quá mạnh sau mỗi đợt động, mà R² thì phạt nặng những lần sai lớn. Trộn hai cách thì tốt nhất.

Nhưng đọc kỹ con số cuối: cách trộn chỉ hơn baseline **một chút**, R² được 0,04. Độ dao động dễ đoán hơn chiều, chứ không phải là dễ đoán.

!!! note "Baseline yếu làm model trông giỏi"
    Lần đầu làm bảng này, repo dùng baseline là độ lệch chuẩn của mọi ngày gộp lại, khoảng 1,2%. Con số đó thường cao hơn độ dao động của một đoạn 20 phiên bình thường, nên baseline bị thiệt, và cách trộn được R² tới 0,09. Đổi sang baseline công bằng hơn thì chỉ còn 0,04. Model không đổi gì cả, chỉ đổi thứ để so.

*(1.470 lần đoán chồng lên nhau rất nhiều. Số đoạn 20 phiên thật sự tách rời chỉ khoảng 74, nên đừng coi các con số này là chính xác tới từng phần nghìn.)*

??? note "Đọc thêm: EWMA, ARCH và GARCH"
    **EWMA** là cách người trong nghề hay dùng, giống `ewm` trong pandas: ngày càng gần thì càng nặng ký. Mỗi ngày giữ 94% con số cũ, thêm 6% của hôm nay, tính trên bình phương:

    $$
    \text{mới}^2=0{,}94\times\text{cũ}^2+0{,}06\times\text{hôm nay}^2.
    $$

    *(Ví dụ giả định.)* Đang ước lượng 1%, hôm nay thị trường rơi 3%. Con số mới là $\sqrt{0{,}94\times1+0{,}06\times9}=\sqrt{1{,}48}\approx1{,}22\%$. Số 0,94 là do RiskMetrics, bộ tài liệu đo rủi ro của ngân hàng J.P. Morgan, chọn cho dữ liệu ngày, theo tài liệu năm 1996.

    Trong cuộc thi ở trên, EWMA sai trung bình 0,435, R² là −0,30. Nó đỡ hơn chép lại, nhưng vẫn thua baseline, vì nó cũng không có phần kéo về.

    **ARCH** là model cho độ dao động thay đổi theo thời gian. Robert Engle nhận giải Nobel Kinh tế 2003 nhờ nó (cùng năm với Clive Granger, về một chủ đề khác). Bản mở rộng hay gặp nhất là **GARCH**, có sẵn cả phần dồn cụm lẫn phần kéo về.

## 6. Các ứng dụng

**Chọn số tiền bỏ vào.** *(Ví dụ giả định.)* Một quỹ đặt quy tắc: mỗi ngày bình thường chỉ lên xuống khoảng 1 triệu.

| Dự báo độ dao động | Giữ bao nhiêu cổ phiếu |
|---:|---:|
| 1% một ngày | 100 triệu |
| 2% một ngày | 50 triệu |

Họ không cần biết mai lên hay xuống. Họ chỉ cần biết mai động cỡ nào.

**Định giá quyền chọn.** **Quyền chọn mua** là hợp đồng cho bạn quyền mua một thứ ở giá định trước, không bắt buộc. *(Ví dụ giả định.)* Bạn có quyền mua ở giá 100:

| Thị trường | Giá cuối cùng có thể là | Quyền này đáng |
|---|---|---|
| Êm | 99 hoặc 101 | 0 hoặc 1 |
| Động | 80 hoặc 120 | 0 hoặc 20 |

Giá rơi sâu thì bạn bỏ quyền, chỉ mất tiền mua quyền. Giá tăng mạnh thì bạn được nhiều. Vì vậy thị trường càng động thì quyền này càng đáng giá, và người bán phải đoán độ dao động để ra giá. Cuộc thi của Optiver ở [bài G1](01-ban-do.md) là bài toán này.

**Đặt mức cảnh báo.** Câu hỏi "ngày xấu thì mất bao nhiêu" cũng bắt đầu từ độ dao động. Có một chỗ dễ vấp.

??? note "Đọc thêm: mức cảnh báo 1% số ngày"
    Tìm một mức mà chỉ 1% số ngày rơi quá. Nếu lợi suất theo hình chuông thì mức đó là 2,33 lần độ lệch chuẩn. Với VN-Index: $2{,}33\times1{,}22\%\approx2{,}8\%$. Thử từ 2021, 1.489 phiên:

    | | Số ngày rơi quá mức |
    |---|---:|
    | Kỳ vọng | 15 |
    | Dùng trung bình dài hạn | 43 |
    | Dùng EWMA, cập nhật mỗi ngày | 37 |

    Cập nhật mỗi ngày đỡ hơn một chút, nhưng vẫn gấp hơn hai lần kỳ vọng. Một phần lý do là đuôi dày ở bài G2: biết độ dao động rồi, ngày cực đoan vẫn nhiều hơn hình chuông nói. Lý do nữa là VN-Index có nhiều ngày rơi rất mạnh hơn ngày tăng rất mạnh. Bài G8 sẽ xử lý chuyện này.

## 7. Cách chấm điểm

Bài toán này có một điểm lạ: **không ai nhìn thấy nhãn thật**. Giá đóng cửa thì đọc được trên bảng. Còn độ dao động "thật" của hôm nay thì chỉ ước lượng được từ các lợi suất, nên bản thân nhãn cũng có sai số. Người có dữ liệu từng phút thì tính được nhãn tốt hơn.

Hai metric hay dùng:

- **MAE:** sai trung bình bao nhiêu điểm phần trăm. Dễ giải thích. Bảng ở mục 5 dùng cái này.
- **RMSPE:** sai tính theo phần trăm của số thật, để cổ phiếu êm và cổ phiếu động được chấm công bằng. Optiver dùng cái này.

## 8. Năm câu hỏi cho bài toán này

| Câu hỏi | Trả lời |
|---|---|
| Ai cần? | Quỹ, bộ phận quản trị rủi ro, người bán quyền chọn |
| Dữ liệu gì? | Lợi suất ngày, tốt hơn nữa là giá từng phút |
| Nhãn là gì? | Độ lệch chuẩn của lợi suất trong kỳ tới, tự ước lượng |
| Đo bằng gì? | MAE hoặc RMSPE, so với trung bình dài hạn |
| Người mới hay sai ở đâu? | Đếm các đoạn chồng lên nhau như mẫu độc lập; để đoạn chưa kết thúc lọt vào tập train |

Lỗi cuối cần một ví dụ. Hôm nay là 30/6, bạn muốn train model. Mẫu của ngày 20/6 có nhãn là độ dao động từ 21/6 tới giữa tháng 7. Nhãn đó **chưa tồn tại** vào ngày 30/6. Đưa nó vào tập train là dùng tương lai. Phải bỏ 20 phiên gần nhất ra.

## 9. Liên hệ với data science

- **Đổi câu hỏi có khi có ích hơn đổi model.** Không đoán được doanh số chính xác thì có thể đoán khoảng dao động của nó, và chừng đó đã đủ để quyết định lượng hàng dự trữ.
- **Phương sai không cố định** (*heteroskedasticity*) là tên thống kê của chuyện này. Bất cứ khi nào sai số lúc to lúc nhỏ theo đợt, bạn có thể dự báo độ lớn của sai số.
- **Kéo về trung bình** giống *shrinkage*: pha con số vừa quan sát với con số chung thì thường tốt hơn tin hẳn vào một bên.

## 10. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Chiều gần như không đoán được, độ lớn thì đoán được một phần.
    2. Đang động thì còn động hơn bình thường, nhưng nhiều khả năng dịu bớt so với bây giờ.
    3. Chép lại giai đoạn vừa qua là phản ứng quá mạnh. Trộn nó với mức trung bình dài hạn thì tốt hơn, nhưng cũng chỉ hơn một chút.

**Một câu để góp chuyện:** "Mai lên hay xuống thì chịu, nhưng vừa có một ngày hơn 2% xong thì hôm sau VN-Index thường lệch gấp đôi so với sau một ngày êm."

## 11. Tự kiểm tra

**Câu 1.** Một cổ phiếu dao động 2% một ngày. Đổi ra năm là khoảng bao nhiêu?

??? proof "Đáp án"
    $2\%\times\sqrt{250}\approx2\%\times15{,}8\approx32\%$ một năm. Không nhân với 250, vì các ngày lên xuống bù trừ bớt cho nhau.

**Câu 2.** Dùng công thức ở mục 5. 20 phiên vừa qua VN-Index dao động 3% một ngày. Model đoán 20 phiên tới bao nhiêu? Vì sao không đoán 3%?

??? proof "Đáp án"
    $0{,}74+0{,}31\times3=1{,}67\%$. Vì trong quá khứ, sau những đoạn rất động, thị trường thường dịu bớt. Con số 1,67% vẫn cao hơn mức chung 1,22%, nên model vẫn nói "còn động hơn bình thường".

**Câu 3.** Bạn đoán được chắc chắn tuần tới sẽ rất động. Có nên mua không?

??? proof "Đáp án"
    Dự báo này không trả lời được câu đó. Động có thể là lên mạnh hoặc xuống mạnh. Nó chỉ giúp quyết định **bao nhiêu**: giữ ít hơn để mức lời lỗ mỗi ngày không vượt quá sức chịu của mình.

## 12. Phần thêm cho ai muốn chạy code

Chạy từ thư mục gốc của repo. Lần đầu cần tải dữ liệu về máy bằng `uv run python scripts/tai_du_lieu.py`, mất khoảng một phút.

```python
import csv

import numpy as np

gia = np.array(
    [float(d["vn_index"]) for d in csv.DictReader(open("du-lieu/tai-ve/vn-index-theo-ngay.csv"))]
)
r = 100 * (gia[1:] / gia[:-1] - 1)  # phần trăm một ngày

moc = range(20, len(r) - 19, 20)  # các đoạn 20 phiên không chồng nhau
truoc = np.array([r[i - 20 : i].std() for i in moc])
sau = np.array([r[i : i + 20].std() for i in moc])
chieu_truoc = np.array([r[i - 20 : i].sum() for i in moc])
chieu_sau = np.array([r[i : i + 20].sum() for i in moc])
print("tương quan độ dao động:", round(np.corrcoef(truoc, sau)[0, 1], 2))
print("tương quan chiều:      ", round(np.corrcoef(chieu_truoc, chieu_sau)[0, 1], 2))

for ten, nhom in zip(("êm", "giữa", "động"), np.array_split(np.argsort(truoc), 3)):
    print(f"{ten}: trước {truoc[nhom].mean():.2f}%, sau {sau[nhom].mean():.2f}%")
```

Các cách đoán ở mục 5 nằm trong hàm `volatility` của file `scripts/thi_nghiem.py`.

---

Tiếp theo: [Bài G6. Backtest](06-backtest.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
