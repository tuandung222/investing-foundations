# P1. Công thức trong một trang

Trang này để tra nhanh, không phải để học. Mỗi dòng có một ví dụ bằng số và link về bài giải thích. Các ví dụ là số giả định, trừ khi có ghi khác.

## 1. Tiền và thời gian

| Cần tính | Công thức | Ví dụ | Bài |
|---|---|---|---|
| Lãi thực | $\frac{1+\text{lãi}}{1+\text{lạm phát}}-1$ | lãi 5,2%, lạm phát 4%: **1,15%** | [A1](../a-nen-tang/01-lam-phat.md) |
| Lãi kép | $\text{vốn}\times(1+r)^n$ | 100 triệu, 7%, 10 năm: **197 triệu** | [A2](../a-nen-tang/02-lai-kep.md) |
| Số năm để tiền gấp đôi | $72:\text{lãi suất}$ | 6%: khoảng **12 năm** | [A2](../a-nen-tang/02-lai-kep.md) |
| Lãi trung bình mỗi năm (CAGR) | $\left(\frac{\text{cuối}}{\text{đầu}}\right)^{1/n}-1$ | 100 thành 150 sau 5 năm: **8,4%** | [A2](../a-nen-tang/02-lai-kep.md) |
| Giá trị hôm nay | $\frac{\text{tiền năm }n}{(1+r)^n}$ | 100 triệu sau 5 năm, 7%: **71 triệu** | [A3](../a-nen-tang/03-gia-tri-hien-tai.md) |
| Lãi gửi dưới một năm | $\text{vốn}\times r\times\frac{\text{số tháng}}{12}$ | 100 triệu, 6%, 6 tháng: **3 triệu** | [B1](../b-cac-kenh/01-tiet-kiem.md) |

## 2. Rủi ro

| Cần tính | Công thức | Ví dụ | Bài |
|---|---|---|---|
| Lần giảm sâu nhất | $\frac{\text{đáy}}{\text{đỉnh trước đó}}-1$ | 140 xuống 90: **−36%** | [A4](../a-nen-tang/04-rui-ro.md) |
| Phải tăng bao nhiêu để hòa vốn | $\frac{1}{1-\text{mức lỗ}}-1$ | lỗ 50%: **+100%** | [A4](../a-nen-tang/04-rui-ro.md) |
| Dao động của hai món | $\sqrt{w_1^2\sigma_1^2+w_2^2\sigma_2^2+2w_1w_2\sigma_1\sigma_2\rho}$ | mỗi món một nửa, 20% và 20%, tương quan 0: **14,1%** | [A5](../a-nen-tang/05-da-dang-hoa.md) |
| Dao động một năm từ một ngày | $\sigma_{\text{ngày}}\times\sqrt{250}$ | 1,2%: **19%** | [G5](../g-bai-toan/05-dao-dong.md) |
| Sharpe | $\frac{\text{lãi}-\text{lãi tiết kiệm}}{\text{độ dao động}}$ | lãi 12%, tiết kiệm 5%, dao động 20%: **0,35** | [G6](../g-bai-toan/06-backtest.md) |
| VaR 95% | mức lỗ mà 95% số ngày không vượt qua | xếp 100 ngày từ tệ tới tốt, lấy khoảng ngày thứ năm | [G8](../g-bai-toan/08-do-rui-ro.md) |

## 3. Cổ phiếu

| Cần tính | Công thức | Ví dụ | Bài |
|---|---|---|---|
| Vốn hóa | $\text{giá}\times\text{số cổ phiếu}$ | 25.000 đồng, 200 triệu cổ phiếu: **5.000 tỷ** | [B4](../b-cac-kenh/04-co-phieu.md) |
| EPS | $\frac{\text{lợi nhuận}}{\text{số cổ phiếu}}$ | 500 tỷ, 200 triệu cổ phiếu: **2.500 đồng** | [D2](../d-dat-hay-re/02-pe-pb-roe.md) |
| P/E | $\frac{\text{giá}}{\text{EPS}}$ | 25.000 và 2.500: **10** | [D2](../d-dat-hay-re/02-pe-pb-roe.md) |
| P/B | $\frac{\text{vốn hóa}}{\text{vốn chủ}}$ | 5.000 tỷ và 2.500 tỷ: **2** | [D2](../d-dat-hay-re/02-pe-pb-roe.md) |
| ROE | $\frac{\text{lợi nhuận}}{\text{vốn chủ}}$ | 500 tỷ và 2.500 tỷ: **20%** | [D2](../d-dat-hay-re/02-pe-pb-roe.md) |
| Nối ba số trên | $\text{P/B}=\text{P/E}\times\text{ROE}$ | $10\times20\%$: **2** | [D2](../d-dat-hay-re/02-pe-pb-roe.md) |
| Dòng tiền đều mãi mãi | $\frac{\text{tiền mỗi năm}}{r}$ | 10 triệu, 10%: **100 triệu** | [D3](../d-dat-hay-re/03-dong-tien.md) |
| Dòng tiền tăng đều | $\frac{\text{tiền năm đầu}}{r-g}$, chỉ khi $r>g$ | 10 triệu, 10%, tăng 3%: **143 triệu** | [D3](../d-dat-hay-re/03-dong-tien.md) |
| Giá sau khi chia | $\frac{\text{giá cũ}-\text{cổ tức}+\text{tiền nộp thêm}}{1+\text{tỷ lệ cổ phiếu mới}}$, mọi khoản tính trên **một cổ phiếu cũ** | 30.000 đồng, trả 1.000 đồng và thưởng 20%: **24.167 đồng** | [C3](../c-thi-truong/03-co-tuc-phat-hanh-them.md) |
| Tỷ lệ ký quỹ | $\frac{\text{phần của mình}}{\text{giá trị cổ phiếu}}$ | cổ phiếu 150 triệu, nợ 100 triệu: **33%** | [C4](../c-thi-truong/04-margin-ban-khong.md) |
| Beta và alpha | $\text{lãi}=\text{tiết kiệm}+\beta(\text{thị trường}-\text{tiết kiệm})+\alpha$ | tiết kiệm 5%, thị trường 15%, beta 1,2, lãi 16%: alpha **−1%** | [D6](../d-dat-hay-re/06-alpha-beta-factor.md) |

## 4. Model và quyết định

| Cần tính | Công thức | Ví dụ | Bài |
|---|---|---|---|
| Ngưỡng hòa vốn khi duyệt vay | $\frac{\text{lãi}}{\text{lãi}+\text{lỗ}}$ | lãi 5, lỗ 40: duyệt khi $p$ dưới **11,1%** | [G10](../g-bai-toan/10-tin-dung.md) |
| Uplift | tỷ lệ của nhóm có tác động trừ nhóm không | 72% và 68%: **4 điểm** | [G14](../g-bai-toan/14-san-pham.md) |
| Giá bị lệnh của mình đẩy | $\approx\sigma_{\text{ngày}}\sqrt{\frac{\text{lệnh}}{\text{khối lượng ngày}}}$ | 2%, lệnh bằng 9% khối lượng: **0,6%** | [G13](../g-bai-toan/13-khop-lenh.md) |
| Phí mất trong một năm | $\text{số lượt}\times\text{phí mỗi lượt}$ | 24 lượt, 0,4%: **9,6%** | [B4](../b-cac-kenh/04-co-phieu.md) |

## 5. Tính lại bằng code

Các ví dụ ở trên được kiểm tra bằng đoạn này mỗi lần repo thay đổi.

```python
from math import sqrt


def gan(x, y, sai=0.005):
    assert abs(x / y - 1) < sai, (x, y)


gan(1.052 / 1.04 - 1, 0.0115)
gan(100 * 1.07**10, 197)
gan(1.06**12, 2, 0.01)
gan(1.5 ** (1 / 5) - 1, 0.084, 0.01)
gan(100 / 1.07**5, 71, 0.01)
gan(100 * 0.06 * 6 / 12, 3)
gan(90 / 140 - 1, -0.36, 0.01)
gan(1 / (1 - 0.5) - 1, 1)
gan(sqrt(2 * (0.5 * 0.2) ** 2), 0.141)
gan(0.012 * sqrt(250), 0.19)
gan((0.12 - 0.05) / 0.2, 0.35)
gan(25_000 * 200e6, 5_000e9)
gan(25_000 / (500e9 / 200e6), 10)
gan(10 * 500 / 2_500, 5_000 / 2_500)
gan(10 / 0.10, 100)
gan(10 / (0.10 - 0.03), 143)
gan((30_000 - 1_000) / 1.2, 24_167)
gan((150 - 100) / 150, 0.333)
gan(0.16 - (0.05 + 1.2 * (0.15 - 0.05)), -0.01)
gan(5 / 45, 0.111)
gan(0.72 - 0.68, 0.04)
gan(0.02 * sqrt(0.09), 0.006)
gan(24 * 0.004, 0.096)
print("mọi ví dụ đều khớp")
```

---

Repo này để học, không phải lời khuyên mua bán.
