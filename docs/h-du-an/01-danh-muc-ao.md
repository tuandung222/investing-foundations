# H1. Danh mục giả lập

!!! abstract "Học xong bài này"
    - Có một danh mục 100 triệu đồng **tiền ảo**, chạy trong 12 tuần, có ghi chép đàng hoàng.
    - Biết so kết quả của mình với một mốc công bằng.
    - Có thói quen viết lý do trước khi mua, là phần khó nhất của cả repo.

    **Phần H:** dự án 1 trong 5. **Thời gian:** một giờ dựng, rồi 15 phút mỗi tuần. **Dùng kiến thức từ:** phần A, phần B và [bài E1](../e-con-nguoi/01-tam-ly.md).

## 1. Một câu hay nghe

> "Chơi tiền ảo thì học được gì, có đau đâu mà nhớ."

Đúng một nửa. Tiền ảo không dạy được cảm giác mất tiền. Nhưng nó dạy ba thứ mà tiền thật dạy rất đắt: tính đúng lãi lỗ, so với mốc nào, và thấy lý do mình viết hôm trước trông ra sao sau ba tháng.

!!! predict "Đoán thử trước khi đọc tiếp"
    Sau 12 tuần, bạn đoán danh mục của mình sẽ hơn hay kém việc gửi tiết kiệm? Ghi lại **kèm xác suất**, ví dụ "hơn, 55%". Cuối dự án quay lại chấm.

## 2. Luật chơi

1. Bắt đầu với 100 triệu đồng tiền ảo. Không nạp thêm.
2. Chỉ được ghi lệnh **sau khi** đã viết lý do, và trước khi biết giá ngày hôm sau.
3. Giá lấy ở một nguồn cố định, vào một giờ cố định, ví dụ giá đóng cửa ngày thứ Hai.
4. Tính phí như thật: cổ phiếu mất khoảng 0,15% lúc mua và 0,25% lúc bán. Vàng thì mua theo giá bán ra và định giá theo giá mua vào ([bài B7](../b-cac-kenh/07-vang.md)).
5. **Không sửa quá khứ.** Ghi nhầm thì thêm một dòng đính chính, cách ghi ở mục 3.
6. Đủ 12 tuần mới được kết luận.

## 3. Hai file cần có

`so-lenh.csv` ghi việc đã làm:

| ngay | viec | mon | so_luong | gia | phi | ly_do |
|---|---|---|---:|---:|---:|---|
| 2027-01-04 | mua | quy_chi_so | 2000 | 20000 | 60000 | giữ dài hạn để so sánh |
| 2027-01-04 | mua | vang_nhan | 2 | 13500000 | 0 | thử một kênh khác cổ phiếu |
| 2027-01-11 | mua | co_phieu_XYZ | 500 | 30000 | 22500 | đọc báo cáo quý 3 thấy tiền kinh doanh dương |
| 2027-02-08 | bán | co_phieu_XYZ | 500 | 27000 | 33750 | lý do lúc mua không còn đúng |

`bang-gia.csv` ghi giá mỗi tuần của mọi thứ đang theo dõi. *(Số trong hai file mẫu là giả định.)*

Vì sao tách ra hai file? Lệnh là **sự kiện**: xảy ra một lần, không đổi. Giá trị danh mục là thứ **tính ra** từ lệnh và giá. Chỉ lưu sự kiện, còn lại để máy tính. Muốn biết danh mục hôm 25/1 thì chạy lại từ đầu tới ngày đó.

**Cách gõ.** Ngày viết kiểu `2027-01-18`. Số viết liền, `20100` chứ đừng `20.100`, vì máy đọc dấu chấm là dấu thập phân. Gõ sai một trong hai thứ này thì chương trình dừng lại và chỉ ra dòng nào.

**Bốn việc hay gặp mà không phải mua bán bình thường:**

| Việc | Ghi thành |
|---|---|
| Nhận 450.000 đồng cổ tức, đã trừ thuế | `bán`, số lượng 0, giá 0, phí **âm** 450000 |
| Được chia thêm 100 cổ phiếu thưởng | `mua` 100, giá 0, phí 0 |
| Ghi nhầm mua 500 thay vì 50 | Thêm dòng `bán` 450, cùng giá, phí 0 |
| Lệnh tính phí thừa 20.250 đồng | `bán`, số lượng 0, giá 0, phí âm 20250 |

Bỏ sót cổ tức hay cổ phiếu thưởng thì danh mục trông lỗ oan, vì giá đã giảm vào ngày chia ([bài C3](../c-thi-truong/03-co-tuc-phat-hanh-them.md)).

## 4. Chạy thử

```bash
uv run python du-an/h1_danh_muc_ao.py
```

Với dữ liệu mẫu, kết quả là:

| Ngày | Danh mục | Gửi 5% một năm |
|---|---:|---:|
| 4/1 | 99,14 | 100,00 |
| 11/1 | 100,72 | 100,09 |
| 18/1 | 98,87 | 100,19 |
| 25/1 | 96,92 | 100,28 |
| 1/2 | 98,87 | 100,37 |
| 8/2 | 99,68 | 100,47 |

*(Triệu đồng.)* Ngay ngày đầu đã mất 0,86 triệu, dù giá chưa đổi. Đó là phí mua quỹ, và phần chênh giữa giá mua và giá bán của vàng.

## 5. Mốc để so

So với "gửi 5%" mới là một mốc. Có ba mốc nên có:

| Mốc | Trả lời câu hỏi |
|---|---|
| Gửi tiết kiệm | Chịu rủi ro có được trả công không? |
| Mua một quỹ chỉ số rồi để yên | Tự chọn có hơn mua cả thị trường không? |
| **Danh mục của chính mình, nếu không làm lệnh nào sau tuần đầu** | Những lần mua bán sau đó giúp hay hại? |

Mốc thứ ba thường gây bất ngờ nhất. Chạy lại chương trình với file lệnh chỉ còn các dòng của tuần đầu là có ngay.

## 6. Sau 12 tuần

Mở cột `ly_do`, đọc lại từng dòng, và phân loại:

- Lý do kiểm tra được, và đúng.
- Lý do kiểm tra được, và sai.
- Lý do không kiểm tra được, kiểu "cảm thấy sẽ lên".

Tỷ lệ của loại thứ ba quan trọng hơn con số lãi lỗ. Mười hai tuần quá ngắn để biết mình giỏi hay may ([bài G6](../g-bai-toan/06-backtest.md)), nhưng đủ dài để biết mình có đang ra quyết định bằng lý do hay không.

## 7. Pháp lý ở Việt Nam

Danh mục giả lập tự ghi trong file thì không liên quan tới giấy phép nào. Cẩn thận với các "sàn demo" mời chơi thử rồi rủ nạp tiền thật: đó là một cách mở đầu quen thuộc của app giả ([bài E2](../e-con-nguoi/02-nhan-dien-lua-dao.md)).

## 8. Liên hệ với data science

- **Đây là *event sourcing* thu nhỏ:** lưu sự kiện, tính lại trạng thái. Sổ kế toán và blockchain cũng làm như vậy.
- **Ghi lý do trước khi biết kết quả** giống đăng ký trước giả thuyết trong nghiên cứu. Nó chặn việc kể lại câu chuyện cho khớp với kết quả.

## 9. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Lưu lệnh và giá, để máy tính phần còn lại.
    2. So với ba mốc, trong đó có chính mình nếu không làm gì thêm.
    3. Chấm lý do, đừng chỉ chấm lãi lỗ.

**Một câu để góp chuyện:** "Mình chạy thử danh mục ảo ba tháng, bán mua lung tung hóa ra thua chính mình của tuần đầu."

## 10. Tự kiểm tra

**Câu 1.** Mua 500 cổ phiếu giá 30.000, phí 22.500. Bán hết ở 27.000, phí và thuế 33.750. Lãi lỗ bao nhiêu?

??? proof "Đáp án"
    $500\times(27.000-30.000)-22.500-33.750=-1.556.250$ đồng.

**Câu 2.** Danh mục lãi 3% trong 12 tuần, quỹ chỉ số lãi 7%. Bạn có "thắng" không?

??? proof "Đáp án"
    Có lãi, nhưng kém việc mua quỹ rồi để yên. Trước khi buồn, xem mình có giữ nhiều tiền mặt không: danh mục rủi ro ít hơn thì lãi ít hơn khi thị trường tăng là bình thường.

**Câu 3.** Bạn quên ghi giá tuần 6. Có nên lấy trung bình tuần 5 và tuần 7 điền vào không?

??? proof "Đáp án"
    Không nên, vì tuần 7 là tương lai của tuần 6. Tra lại giá thật của ngày đó. Không tra được thì xóa hẳn ngày đó khỏi `bang-gia.csv`, tức là tuần đó không định giá. Để trống một ô thì chương trình dừng lại và báo ngày nào thiếu giá món nào.

## 11. Bài tập mở rộng

Thêm một cột vào kết quả: danh mục nếu không làm lệnh nào sau tuần đầu.

```python
import sys

sys.path.insert(0, "du-an")
from datetime import date, timedelta

from h1_danh_muc_ao import read, replay, worst_fall

lenh, gia = read("so-lenh.csv"), read("bang-gia.csv")
that = replay(lenh, gia)
het_tuan_dau = min(date.fromisoformat(x["ngay"]) for x in gia) + timedelta(days=6)
tuan_dau = replay([x for x in lenh if date.fromisoformat(x["ngay"]) <= het_tuan_dau], gia)
for a, b in zip(that, tuan_dau, strict=True):
    print(a["ngay"], f"{a['gia_tri'] / 1e6:7.2f}  để yên từ tuần đầu {b['gia_tri'] / 1e6:7.2f}")
print(f"rơi sâu nhất {worst_fall([a['gia_tri'] for a in that]):.1%}")
```

---

Tiếp theo: [Bài H2. Dashboard so sánh các kênh](02-dashboard.md). Repo này để học, không phải lời khuyên mua bán.
