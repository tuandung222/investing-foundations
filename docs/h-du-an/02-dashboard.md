# H2. Dashboard so sánh các kênh

!!! abstract "Học xong bài này"
    - Có một trang web nhỏ trên máy mình, so năm kênh trên cùng một thước đo.
    - Hiểu một "dashboard tự cập nhật" thật ra gồm những mảnh nào.
    - Có phần tự kiểm tra dữ liệu, thứ rất dễ bị bỏ quên.

    **Phần H:** dự án 2 trong 5. **Thời gian:** một buổi. **Dùng kiến thức từ:** [bài B14](../b-cac-kenh/14-so-sanh-cac-kenh.md) và [bài G3](../g-bai-toan/03-nguon-du-lieu.md).

## 1. Một câu hay nghe

> "Có cái bảng nào nhìn phát biết kênh nào đang ngon không?"

!!! predict "Đoán thử trước khi đọc tiếp"
    Đặt vàng, bitcoin, VN-Index, USD và tiết kiệm lên cùng một hình, bắt đầu từ cuối 2021. Con số nào dưới hình quan trọng không kém đường đi lên?

## 2. Các mảnh của một dashboard

Một trang web đơn giản là **một file chữ** có đuôi `.html`. Trình duyệt đọc file đó rồi vẽ ra màn hình, giống như Excel đọc file `.xlsx`. Không cần máy chủ, không cần mạng.

"Tự cập nhật" cũng không có gì bí ẩn. Đó là bốn việc nối nhau:

| Việc | Làm bằng gì | Nếu so với pandas |
|---|---|---|
| Lấy số mới | Tự gõ mỗi tuần, hoặc một hàm gọi nguồn dữ liệu | `read_csv` |
| Kiểm tra số | Vài câu `if` | `assert` |
| Vẽ lại **toàn bộ** trang | Một hàm trả về chuỗi HTML | `to_html` |
| Chạy theo giờ | Bộ hẹn giờ của máy tính | |

Mỗi lần chạy, chương trình làm lại từ đầu chứ không sửa trang cũ. Cách đó chậm hơn một chút nhưng không bao giờ để lại một mẩu số liệu cũ.

## 3. Chạy thử

```bash
uv run python du-an/h2_dashboard.py
```

Rồi mở file `du-an/ra/dashboard.html` bằng trình duyệt. Với giá cuối năm có sẵn trong repo:

| Kênh | 100 đồng cuối 2021 thành | Mỗi năm | Lần rơi sâu nhất |
|---|---:|---:|---:|
| VN-Index | 105 | $+1{,}0\%$ | $-33\%$ |
| Vàng SJC | 216 | $+16{,}7\%$ | $-13\%$ |
| Bitcoin, đổi ra tiền Việt | 116 | $+3{,}0\%$ | $-63\%$ |
| USD tiền mặt | 114 | $+2{,}6\%$ | $-1\%$ |
| Tiết kiệm 5% | 128 | $+5{,}0\%$ | 0% |

Đáp án cho câu đoán: cột cuối, **lần rơi sâu nhất**. Không có cột đó thì người xem chỉ nhìn thấy phần thưởng.

*(VN-Index chưa gồm cổ tức. Giá vàng tính theo giá mua vào ở cả hai đầu, chưa trừ phần chênh lúc mua. Dữ liệu chỉ có sáu mốc cuối năm nên lần rơi thật giữa năm sâu hơn. Quá khứ không cho biết năm sau kênh nào hơn.)*

## 4. Phần kiểm tra dữ liệu

Có hai loại lỗi, xử lý khác nhau.

**Chắc chắn sai thì dừng, không vẽ:** ô để trống, ô không phải là số, giá bằng 0 hoặc âm, ngày viết sai kiểu.

**Đáng ngờ thì vẫn vẽ, nhưng ghi ở cuối trang:**

- Ngày bị lặp, hoặc nằm ở tương lai.
- Số liệu cũ quá 10 ngày.
- Giá gấp hơn 2,5 lần, hoặc còn dưới 40%, so với lần ghi trước. Gõ thừa hay thiếu một số 0 đều rơi vào đây.

Với dữ liệu mẫu, mục cuối sẽ báo hai dòng về bitcoin: **−63%** năm 2022 và **+163%** năm 2023. Cả hai là số thật. Bộ kiểm tra không biết đúng sai. Nó chỉ nói "nhìn lại chỗ này".

## 5. Dùng số của chính mình

Lấy các dòng **giá** trong bảng ở [bài F3](../f-theo-kip/03-thoi-quen-15-phut.md), lưu thành CSV với cột đầu là `ngay`. Bỏ hai dòng lãi suất (tiết kiệm và Fed), vì chia lãi suất hôm nay cho lãi suất hôm đầu không ra lãi lỗ của ai cả.

```text
ngay,vn_index,vang_sjc,bitcoin
2027-01-03,1580,131.5,1290
2027-01-10,1602,133.0,1255
```

Rồi chạy `uv run python du-an/h2_dashboard.py ten-file.csv`. Mỗi Chủ nhật thêm một dòng.

- Viết `1580`, đừng viết `1.580`. Bỏ các số 0 thừa ở cuối.
- Vàng có hai giá. Chọn một loại rồi dùng cho mọi dòng. Bảng ở mục 3 dùng giá mua vào, là giá mình bán được.
- Khi chưa đủ một năm, cột "mỗi năm" ghi "chưa đủ 1 năm". Lãi 2% trong một tuần mà nhân ra cả năm thì thành 180%, một con số vô nghĩa.

**Muốn máy tự lấy số?** Viết thêm một hàm đọc nguồn bạn chọn rồi thêm dòng vào CSV. Trước khi viết, đọc **điều khoản sử dụng** của nguồn đó: nhiều trang cho xem nhưng không cho máy lấy tự động, hoặc không cho đăng lại. Tự gõ bảy con số mỗi tuần mất ba phút và không vướng gì.

**Hẹn giờ.** Trên macOS và Linux, `cron` chạy một lệnh theo lịch. Trên Windows có Task Scheduler. Dòng cron dưới đây nghĩa là 8 giờ sáng Chủ nhật hằng tuần:

```text
0 8 * * 0  cd /duong/dan/toi/repo && /duong/dan/toi/uv run python du-an/h2_dashboard.py so-cua-minh.csv >> du-an/ra/log.txt 2>&1
```

Mở bảng lịch bằng lệnh `crontab -e`, dán dòng đó vào. Ba điều hay làm người mới mất cả buổi:

- `cron` không biết `uv` nằm ở đâu, nên phải ghi đường dẫn đầy đủ. Gõ `which uv` để xem.
- Lỗi không hiện ra màn hình. Phần `>> ... 2>&1` ghi mọi thứ vào một file để đọc lại.
- Máy đang ngủ thì không chạy. Và nó chỉ **vẽ lại từ CSV**, không tự lấy số mới.

## 6. Các bước mở rộng

Từ dễ tới khó:

1. Thêm cột "sau lạm phát" ([bài A1](../a-nen-tang/01-lam-phat.md)).
2. Vẽ riêng đường "đang thấp hơn đỉnh bao nhiêu".
3. Tính tương quan giữa các kênh ([bài A5](../a-nen-tang/05-da-dang-hoa.md)), khi có ít nhất vài chục dòng.

Đừng thêm: ô "kênh nên mua tháng này". Dữ liệu trên trang không trả lời được câu đó.

## 7. Pháp lý ở Việt Nam

Trang này để mình xem. Nếu đưa lên mạng thì thêm hai việc: kiểm tra xem nguồn dữ liệu có cho đăng lại không, và đừng viết thành khuyến nghị mua bán. Bitcoin nằm trong bảng để so sánh. Tình trạng pháp lý của nó ở [trang Pháp lý](../phap-ly.md).

## 8. Liên hệ với data science

- **Dữ liệu cũ mà trông như mới** là lỗi rất hay gặp của dashboard. Luôn in ngày của dòng cuối cùng, không chỉ ngày chạy chương trình.
- **Làm lại từ đầu mỗi lần** (*idempotent*): chạy một lần hay mười lần cũng ra cùng một kết quả.
- **Chọn mốc bắt đầu là chọn câu chuyện.** Đổi năm bắt đầu từ 2021 sang 2022, bitcoin từ đứng thứ ba thành đứng đầu. Vì vậy trang phải ghi rõ mốc.

## 9. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Trang web là một file chữ. Tự cập nhật là lấy số, kiểm tra, vẽ lại, hẹn giờ.
    2. Có cột lãi thì phải có cột rơi sâu nhất.
    3. In ngày của dữ liệu, và để chương trình tự kiểm tra số liệu.

**Một câu để góp chuyện:** "Nhìn từ 2021 thì bitcoin thua gửi tiết kiệm, nhìn từ 2022 thì nó đứng đầu. Xem bảng nào cũng phải hỏi mốc."

## 10. Tự kiểm tra

**Câu 1.** Một kênh có các giá 100, 140, 90, 120. Lần rơi sâu nhất là bao nhiêu?

??? proof "Đáp án"
    Từ 140 xuống 90: $90:140-1\approx-36\%$.

**Câu 2.** Dashboard hiện "cập nhật lúc 8 giờ sáng nay", nhưng nguồn dữ liệu hỏng từ tuần trước. Vì sao người xem không biết?

??? proof "Đáp án"
    Vì trang in giờ chạy chương trình, không in ngày của dòng dữ liệu cuối. Phải in cả hai, và báo khi chúng cách nhau quá xa.

**Câu 3.** Vì sao không vẽ VN-Index và giá vàng bằng hai trục khác nhau trên cùng một hình?

??? proof "Đáp án"
    Chỉnh hai trục là tạo ra được bất kỳ câu chuyện nào về việc chúng đi cùng hay ngược nhau. Đưa cả hai về mốc 100 thì chỉ cần một trục.

## 11. Bài tập mở rộng

```python
import sys

sys.path.insert(0, "du-an")
from h2_dashboard import from_repo, summary

ngay, gia = from_repo()
for bat_dau in (0, 1, 2):  # đổi năm bắt đầu, xem thứ tự đảo lộn ra sao
    xep = {k: summary(ngay[bat_dau:], v[bat_dau:])["thanh"] for k, v in gia.items()}
    thu_tu = sorted(xep, key=xep.get, reverse=True)
    print(ngay[bat_dau].year, " > ".join(f"{k} {xep[k]:.0f}" for k in thu_tu))
```

---

Tiếp theo: [Bài H3. Một backtest trung thực](03-backtest.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
