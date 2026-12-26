# G2. Dữ liệu giá

!!! abstract "Học xong bài này"
    - Phân biệt được cổ phiếu rơi giá thật với cổ phiếu vừa được chia tách.
    - Biết vì sao người ta đưa vào model mức thay đổi mỗi ngày, không đưa giá.
    - Kể được ba điểm khiến dữ liệu giá khó hơn dữ liệu bảng thông thường.

    **Phần G:** bài 2 trong 15. **Thời gian đọc:** khoảng 15 phút. **Cần biết trước:** [bài A4](../a-nen-tang/04-rui-ro.md), [bài B4](../b-cac-kenh/04-co-phieu.md).

*Nhắc lại: bài G1 nói đoán thị trường là nhóm khó nhất. Bài này xem dữ liệu của nhóm đó, trước khi viết bất kỳ model nào.*

## 1. Một câu hay nghe

> "VIC rơi 46% trong một ngày kìa, sao không thấy ai hoảng?"

Ngày 4/12/2025, cổ phiếu VIC của Vingroup đóng cửa ở 267.000 đồng. Ngày 5/12, nó đóng cửa ở 142.800 đồng. Theo báo chí, một bảng xếp hạng tài sản hôm đó cũng ghi tài sản của một cổ đông lớn giảm 10,1 tỷ USD.

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Người đang giữ VIC lãi hay lỗ trong ngày 5/12/2025?
    2. Nếu VN-Index lên xuống theo phân phối chuẩn, thì bao lâu mới có một ngày lệch hơn bốn lần độ lệch chuẩn?

## 2. Chia tách cổ phiếu

*(Ví dụ giả định.)* A có một cái bánh, cắt làm 10 miếng. Giờ A cắt đôi từng miếng, thành 20 miếng. Số miếng gấp đôi, mỗi miếng nhỏ đi một nửa, còn cái bánh vẫn vậy.

Vingroup làm đúng việc đó. Ngày 5/12/2025 là ngày VIC được **thưởng cổ phiếu tỷ lệ 1:1**: ai có 1 cổ phiếu thì được thêm 1 cổ phiếu mới. Tính cho một người có 10 cổ phiếu:

| | 4/12 | 5/12 |
|---|---:|---:|
| Số cổ phiếu | 10 | 20 |
| Giá đóng cửa | 267.000 | 142.800 |
| Tổng tiền | 2.670.000 | **2.856.000** |

*(10 cổ phiếu mới về tài khoản sau đó, nhưng quyền nhận đã thuộc về người này.)*

Người này **lãi 7%** trong ngày. Đó là đáp án cho câu đoán thứ nhất, và 7% cũng là mức tăng tối đa mà sàn HOSE cho phép trong một phiên.

Cắt đôi cái bánh là **chia tách**, còn VIC là **thưởng cổ phiếu**. Tên khác nhau, nhưng với người đang giữ thì kết quả như nhau: số cổ phiếu gấp đôi, giá còn một nửa.

Sàn biết việc này, nên sáng 5/12 họ đặt **giá tham chiếu** (giá gốc để tính tăng giảm trong ngày) là 133.500, đúng một nửa của 267.000. Từ 133.500 lên 142.800 là tăng 7%.

Còn bảng xếp hạng tài sản thì sao? Theo các báo trong nước, nhiều khả năng họ lấy giá mới mà chưa cập nhật số cổ phiếu mới. Nếu đúng vậy thì đó cũng là cái lỗi mà bài này nói tới.

## 3. Giá điều chỉnh

Muốn dữ liệu không có cú rơi giả đó, người ta sửa **quá khứ**: chia mọi giá trước ngày 5/12 cho 2.

| Ngày | Giá trên sàn | Giá điều chỉnh |
|---|---:|---:|
| 3/12/2025 | 269.400 | 134.700 |
| 4/12/2025 | 267.000 | 133.500 |
| 5/12/2025 | 142.800 | 142.800 |
| 8/12/2025 | 152.700 | 152.700 |

Cột bên phải gọi là **giá điều chỉnh** (*adjusted price*). So hai ngày liền nhau ở cột này thì ra đúng mức lãi lỗ của người giữ cổ phiếu.

**Cổ tức tiền mặt cũng phải điều chỉnh.** *(Ví dụ giả định.)* Cổ phiếu giá 100 nghìn, trả cổ tức 5 nghìn. Vào ngày giao dịch không hưởng quyền ([bài F1](../f-theo-kip/01-tu-dien.md)), giá tham chiếu hạ xuống 95 nghìn, vì 5 nghìn kia thuộc về người đang giữ cổ phiếu. Không điều chỉnh thì dữ liệu ghi là lỗ 5%, trong khi người giữ không mất gì. Cách sửa: nhân mọi giá trước ngày đó với $95:100=0{,}95$.

Chuyện này không hiếm. Repo đếm trên HOSE từ đầu năm 2026 tới 24/12:

| | Số lần |
|---|---:|
| Sàn phải đặt lại giá tham chiếu | 400 lần, ở 289 mã |
| Giá trên sàn thấp hơn hôm trước quá 7,5% | 153 lần |
| Trong đó là rơi thật quá 7% | **0 lần** |
| Trong đó hôm ấy cổ phiếu thật ra tăng | 74 lần |

Đọc bảng này: 153 lần dữ liệu trông như cổ phiếu rơi quá mức sàn cho phép, và không lần nào là thật. Gần một nửa số đó, cổ phiếu hôm ấy còn tăng.

HOSE chỉ cho giá đổi tối đa 7% một phiên, nên thấy cổ phiếu ở đó rơi 20% trong một ngày thì gần như chắc là lỗi dữ liệu. *(Vài trường hợp có biên độ rộng hơn, như ngày đầu tiên lên sàn.)*

Tác hại với model thì sao? Tính cho VIC trong năm 2025:

| | Dùng giá trên sàn | Dùng giá điều chỉnh |
|---|---:|---:|
| Cả năm lãi | 318% | **736%** |
| Độ lệch chuẩn mỗi ngày | 4,3% | 3,1% |

Chỉ một dòng sai trong 249 dòng, mà lãi cả năm sai hơn một nửa và cổ phiếu trông rủi ro hơn thật. *(VIC ở đây chỉ để minh họa lỗi dữ liệu. Đây là chuyện đã qua của một cổ phiếu, không phải gợi ý mua.)*

![Giá VIC năm 2025: giá trên sàn gãy đôi ngày 5/12, còn giá điều chỉnh thì liền mạch](../assets/g2-vic.svg)

!!! note "Giá điều chỉnh cũng có bẫy"
    Mỗi lần có chia tách hay cổ tức mới, **toàn bộ quá khứ bị tính lại**. Ai tải dữ liệu VIC vào tối 4/12/2025 thì thấy giá hôm đó là 267.000. Ai tải hôm nay thì thấy 133.500. Vì vậy:

    - Đừng ghép hai file tải vào hai ngày khác nhau.
    - Ghi lại ngày tải trong tên file.
    - Lưu cả giá trên sàn lẫn giá điều chỉnh. Giá trên sàn dùng khi cần biết lúc đó mua được bao nhiêu cổ phiếu, hoặc giá trần là bao nhiêu.

## 4. Giá và mức thay đổi mỗi ngày

Đã có giá sạch, vì sao vẫn chưa đưa thẳng vào model?

*(Ví dụ giả định.)* Hôm nay cổ phiếu A từ 10 lên 11, cổ phiếu B từ 100 lên 101. Cả hai đều tăng 1 nghìn. Nhưng bỏ 100 triệu vào A thì lãi 10 triệu, vào B chỉ lãi 1 triệu. Con số cần quan tâm là **mức thay đổi tính theo phần trăm**, gọi là **lợi suất**. Đây chính là *return* ở bài 0, từ giờ repo dùng tên này:

$$
r=\frac{\text{giá hôm nay}}{\text{giá hôm trước}}-1.
$$

A có $r=10\%$, B có $r=1\%$. Trong pandas là `df["gia"].pct_change()`.

Lý do thứ hai quan trọng hơn với model. So VN-Index ở hai giai đoạn:

| | 2018 và 2019 | 2026 |
|---|---:|---:|
| Mức thấp nhất | 878 | 1.571 |
| Mức cao nhất | 1.204 | 1.928 |
| Độ lệch chuẩn của lợi suất ngày | khoảng 1,1% | 1,2% |

Hai khoảng giá **không chạm nhau**. Model học trên giá năm 2018 và 2019 thì chưa từng thấy con số 1.600. Bắt nó làm việc trên dữ liệu 2026 là bắt nó đoán ngoài vùng đã học. Còn lợi suất thì hai giai đoạn có độ lớn gần nhau.

Dân thống kê gọi một chuỗi mà tính chất không trôi theo thời gian là chuỗi **dừng** (*stationary*). Giá thì không dừng. Lợi suất thì gần với dừng hơn nhiều, dù chưa hẳn, như mục 6 sẽ cho thấy.

## 5. Những ngày cực đoan

Giờ có 2.329 mức lợi suất ngày của VN-Index, từ tháng 8/2017 tới 24/12/2026. Độ lệch chuẩn là **1,22%**. Nếu lợi suất theo **phân phối chuẩn** (đường cong hình chuông), ta tính được sẽ có bao nhiêu ngày lệch xa:

| Lệch hơn | Phân phối chuẩn dự đoán | Thật |
|---|---:|---:|
| 3 lần độ lệch chuẩn (khoảng 3,7%) | 6 ngày | 44 ngày |
| 4 lần độ lệch chuẩn (khoảng 4,9%) | 0,15 ngày | **14 ngày** |

![Số ngày VN-Index lệch xa: thực tế nhiều hơn hẳn mức mà phân phối chuẩn dự đoán](../assets/g2-ngay-cuc-doan.svg)

0,15 ngày trong hơn chín năm nghĩa là khoảng **63 năm mới có một ngày**. Đó là đáp án cho câu đoán thứ hai. Thực tế thì trong hơn chín năm đã có 14 ngày.

Người ta gọi đây là **đuôi dày** (*fat tails*): phần rìa của phân phối dày hơn hình chuông nhiều. Hậu quả rất cụ thể:

- Công thức nào giả định phân phối chuẩn cũng sẽ nói "chuyện này gần như không thể xảy ra", rồi nó xảy ra một, hai lần mỗi năm.
- Lọc bỏ điểm lệch quá 3 lần độ lệch chuẩn vì coi là lỗi dữ liệu, như thói quen ở nhiều bài toán khác, thì ở đây là vứt đi đúng những ngày quan trọng nhất.

## 6. Độ dao động đổi theo năm

Độ lệch chuẩn 1,22% ở trên là trung bình của cả giai đoạn. Tách ra từng năm:

| Năm | Độ lệch chuẩn một ngày |
|---|---:|
| 2018 | 1,4% |
| 2019 | **0,7%** |
| 2020 | 1,4% |
| 2021 | 1,3% |
| 2022 | **1,6%** |
| 2023 | 1,1% |
| 2024 | 0,9% |
| 2025 | 1,3% |
| 2026 | 1,2% |

Năm 2022 dao động gấp hơn hai lần năm 2019. Tệ hơn, những ngày động không rải đều mà dồn lại thành từng đợt. [Bài G5](05-dao-dong.md) dùng chính đặc điểm này để dự báo.

## 7. Số mẫu thật

Bảng giá của HOSE trong một năm có khoảng 250 phiên nhân 400 mã, tức 100.000 dòng. Nghe rất nhiều. Nhưng nhìn riêng ngày 9/3/2026, khi VN-Index mất 6,5%:

| Trong 403 mã | Số mã |
|---|---:|
| Giảm | 366 |
| Tăng | 11 |
| Đứng giá | 26 |

403 dòng, nhưng gần như chỉ kể **một** câu chuyện: hôm đó cả thị trường sập. Các dòng cùng ngày không độc lập với nhau.

Theo chiều thời gian cũng vậy. Có 2.329 ngày, nhưng nếu muốn đoán lợi suất của **năm tới** thì chỉ có chín năm, tức chín mẫu. Trước khi chọn một model có hàng triệu tham số, hãy đếm xem mình có bao nhiêu mẫu độc lập.

## 8. Lịch giao dịch

Những chuyện nhỏ làm hỏng nhiều bảng dữ liệu:

- **Nghỉ Tết.** Năm 2026, sàn nghỉ từ sau phiên 13/2 tới 23/2, cách nhau mười ngày. "Phiên trước" không phải lúc nào cũng là "hôm qua".
- **Bitcoin không nghỉ.** Một năm VN-Index có khoảng 250 dòng, bitcoin có 365 dòng. Phải chọn cách ghép trước khi tính tương quan.
- **Múi giờ.** Sàn New York đóng cửa lúc 16 giờ, tức 4 giờ sáng hôm **sau** ở Việt Nam (mùa hè là 3 giờ). Ghép theo cột ngày rồi dùng giá Mỹ ngày 9/12 để đoán VN-Index ngày 9/12 là dùng tương lai.

## 9. Liên hệ với data science

- **Đổi đơn vị đo giữa chừng** có ở mọi ngành: đổi từ thùng sang chai, đổi tiền tệ, đổi cách đếm người dùng. Thấy một cú nhảy đúng bằng 2 hay 1/2 thì nghi ngờ đơn vị trước.
- **Dữ liệu trôi** (*distribution shift*): doanh số năm nay nằm ngoài vùng của năm ngoái thì cũng nên đổi sang tỷ lệ thay đổi.
- **Mẫu không độc lập:** 10.000 đơn hàng trong cùng một ngày khuyến mãi không phải 10.000 mẫu độc lập.

## 10. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Tính lãi lỗ thì dùng giá điều chỉnh. Cổ phiếu trên HOSE rơi quá 7% trong một ngày thì nghi dữ liệu trước.
    2. Đưa lợi suất vào model, đừng đưa giá.
    3. Ngày cực đoan xảy ra thường hơn hình chuông nói rất nhiều. Đừng xóa chúng đi.

**Một câu để góp chuyện:** "Hôm VIC thưởng cổ phiếu, giá trên bảng còn một nửa mà thật ra hôm đó tăng trần. Có bảng xếp hạng tài sản hôm đó ghi một cổ đông lớn mất 10 tỷ USD, theo báo chí là vì chưa cộng số cổ phiếu mới."

## 11. Tự kiểm tra

**Câu 1.** Một cổ phiếu trên HOSE đóng cửa hôm qua 60.000. Hôm nay nó được thưởng tỷ lệ 2:1 (có 2 cổ phiếu được thêm 1). Giá tham chiếu hôm nay là bao nhiêu?

??? proof "Đáp án"
    2 cổ phiếu thành 3, tổng giá trị không đổi: $2\times60.000=120.000$, chia cho 3 là **40.000** đồng. Nếu hôm nay đóng cửa ở 40.800 thì người giữ lãi 2%, dù giá trên bảng thấp hơn hôm qua 32%.

**Câu 2.** Đồng nghiệp gửi bạn một file giá, có cột `gia` và không ghi gì thêm. Làm sao biết nhanh đó là giá trên sàn hay giá điều chỉnh?

??? proof "Đáp án"
    Tính `pct_change()` rồi xem các mã HOSE có ngày nào giảm quá 7% không. Có nhiều ngày như vậy thì đó là giá trên sàn. Cách khác: so giá ngày 4/12/2025 của VIC. Thấy 267.000 là giá trên sàn, thấy khoảng 133.500 là giá đã điều chỉnh.

**Câu 3.** Vì sao không nên bỏ những ngày lệch quá 3 lần độ lệch chuẩn khỏi dữ liệu VN-Index?

??? proof "Đáp án"
    Vì đó là ngày thật, không phải lỗi. Có 44 ngày như vậy trong hơn chín năm. Bỏ chúng đi thì model sẽ nói thị trường an toàn hơn sự thật, và sai nhiều nhất đúng vào những ngày mất tiền nhiều nhất.

## 12. Phần thêm cho ai muốn chạy code

Chạy từ thư mục gốc của repo. Lần đầu cần tải dữ liệu về máy bằng `uv run python scripts/tai_du_lieu.py`, mất khoảng một phút.

```python
import csv

import numpy as np

vic = list(csv.DictReader(open("du-lieu/tai-ve/vic-2025.csv")))
for cot in ("gia_tren_san", "gia_dieu_chinh"):
    gia = np.array([float(d[cot]) for d in vic])
    r = gia[1:] / gia[:-1] - 1
    print(
        f"{cot}: cả năm {gia[-1] / gia[0] - 1:+.0%}, ngày tệ nhất {r.min():+.1%}, "
        f"độ lệch chuẩn {r.std():.1%}"
    )

gia = np.array(
    [float(d["vn_index"]) for d in csv.DictReader(open("du-lieu/tai-ve/vn-index-theo-ngay.csv"))]
)
r = gia[1:] / gia[:-1] - 1
lech = np.abs(r - r.mean()) / r.std()
print("số phiên:", len(r), " quá 3 lần:", (lech > 3).sum(), " quá 4 lần:", (lech > 4).sum())
```

Thử thêm: mở `du-lieu/tai-ve/dieu-chinh-gia-2026.csv`, tìm dòng của VHM ngày 6/8/2026, rồi tính hôm đó người giữ lãi hay lỗ.

??? proof "Đáp án"
    Hôm trước 153 nghìn, giá tham chiếu 76,5 nghìn, đóng cửa 77,1 nghìn. So với giá hôm trước thì trông như rơi 50%. So với giá tham chiếu thì người giữ lãi $77{,}1:76{,}5-1\approx0{,}8\%$.

---

Tiếp theo: [Bài G3. Nguồn dữ liệu](03-nguon-du-lieu.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
