# A4. Rủi ro

!!! abstract "Học xong bài này"
    - Biết vì sao "trung bình mỗi năm lãi 5%" vẫn có thể là lỗ.
    - Biết vì sao mất 50% thì phải lãi 100% mới về lại chỗ cũ.
    - Đọc được hai con số hay dùng để nói về rủi ro: **mức dao động** và **mức giảm sâu nhất**.

    **Đường nhanh:** bài 3 trong 10. **Thời gian đọc:** khoảng 13 phút. **Cần biết trước:** [bài 0](../index.md).

*Nhắc lại: ở [bài A1](01-lam-phat.md), ta biết cất tiền trong tủ thì chắc chắn thua lạm phát. Vậy phải đem tiền đi đâu đó, và khi đó câu hỏi về rủi ro xuất hiện.*

## 1. Một câu hay nghe

> "Rủi ro cao thì lợi nhuận cao, sợ gì!"

Câu này nghe như một lời hứa: cứ chịu rủi ro thì sẽ được trả công. Ta kiểm tra bằng một ví dụ nhỏ.

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Một kênh lãi 50% năm đầu, rồi lỗ 40% năm sau. Sau hai năm bạn lãi hay lỗ?
    2. Bạn mất 50%. Phải lãi bao nhiêu phần trăm để có lại số tiền ban đầu?

## 2. Hai kênh có cùng mức lãi trung bình

*(Ví dụ giả định.)* Bạn có 100 triệu và hai lựa chọn:

| | Năm 1 | Năm 2 | Trung bình mỗi năm | Sau hai năm còn |
|---|---:|---:|---:|---:|
| Kênh Êm | $+5\%$ | $+5\%$ | $+5\%$ | 110,25 triệu |
| Kênh Xóc | $+50\%$ | $-40\%$ | $+5\%$ | **90 triệu** |

Cả hai đều có trung bình $+5\%$. Nhưng Kênh Xóc làm bạn mất 10 triệu. Đi từng bước để thấy vì sao:

1. Bắt đầu với 100 triệu. Năm 1 lãi 50%, thành **150 triệu**.
2. Năm 2 lỗ 40%. Nhưng là 40% của **150**, tức là mất 60 triệu.
3. Còn lại $150-60=$ **90 triệu**.

Lãi 50% tính trên 100, còn lỗ 40% tính trên 150. Số phần trăm nhỏ hơn, mà số tiền mất lại lớn hơn. Đó là đáp án cho câu đoán thứ nhất: sau hai năm bạn **lỗ**.

Bài học: **tiền được nhân lên qua từng năm, không phải cộng.** Vì vậy lấy trung bình cộng các phần trăm rồi kết luận "mỗi năm lãi 5%" là sai. Lên xuống càng mạnh thì phần sai càng lớn.

## 3. Lỗ và lãi để gỡ lại

Cùng lý do đó, lỗ bao nhiêu phần trăm thì phải lãi **nhiều hơn** thế mới hòa. Bạn có 100 triệu và mất 50%, còn 50 triệu. Muốn từ 50 về lại 100, tiền phải tăng gấp đôi, tức là lãi **100%**, không phải 50%. Đó là đáp án cho câu đoán thứ hai.

| Lỗ | Từ 100 triệu còn | Phải lãi bao nhiêu để về lại 100 |
|---:|---:|---:|
| $-10\%$ | 90 | $+11\%$ |
| $-20\%$ | 80 | $+25\%$ |
| $-30\%$ | 70 | $+43\%$ |
| $-50\%$ | 50 | $+100\%$ |
| $-80\%$ | 20 | $+400\%$ |

![Lỗ càng sâu thì mức lãi cần có để hòa vốn tăng càng nhanh](../assets/a4-go-lai.svg)

Lỗ 10% thì cần lãi 11%, hai số gần bằng nhau. Lỗ 50% thì cần gấp đôi, lỗ 80% thì cần gấp năm. Vì vậy tránh **một lần lỗ thật nặng** quan trọng hơn tránh vài lần lỗ nhỏ.

## 4. Mức dao động

Nói "bitcoin rủi ro hơn vàng" thì ai cũng gật. Nhưng hơn bao nhiêu? Cần một con số.

Lấy VN-Index trong năm năm ở bài 0, rồi tính trung bình cộng được khoảng $+4\%$. Ở đây trung bình cộng chỉ làm **mốc để đo độ lệch**, không phải tốc độ tăng của tiền, như mục 2 vừa nói. Xem mỗi năm cách mốc đó bao xa:

| Năm | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---:|---:|---:|---:|---:|
| VN-Index | $-33\%$ | $+12\%$ | $+12\%$ | $+41\%$ | $-12\%$ |
| Cách mức $+4\%$ | 37 | 8 | 8 | 37 | 16 |

Trung bình của hàng cuối là 21. Vậy một năm "bình thường" của VN-Index lệch khoảng **21 điểm phần trăm** so với trung bình. (Điểm phần trăm là hiệu của hai số phần trăm: từ 4% lên 25% là 21 điểm phần trăm.) Con số $+4\%$ mà đứng một mình thì gần như không nói lên điều gì: không năm nào trong năm năm đó gần mức 4% cả.

Đó là ý của **mức dao động**. Người ta thường dùng độ lệch chuẩn, một cách tính gần giống thế. Dưới đây là độ lệch chuẩn của mức lãi lỗ **theo tháng**, tính từ tháng 9/2017 tới tháng 12/2026. Đừng so các số này với số 21 ở trên: một bên đo từng tháng, một bên đo từng năm, và trong một tháng thì giá chưa kịp đi xa. Bảng này để so ba kênh với nhau:

| Kênh | Một tháng thường lệch khoảng | Tháng tệ nhất |
|---|---:|---:|
| Vàng thế giới (USD) | 4% | $-12\%$ |
| VN-Index | 6% | $-25\%$ |
| Bitcoin (USD) | 20% | $-37\%$ |

Đọc bảng này như sau: khoảng hai phần ba số tháng, VN-Index lên hay xuống không quá 6%. Vậy một tháng lên hay xuống cỡ đó là chuyện **bình thường**. Bitcoin thì lên hay xuống 20% một tháng cũng vẫn là bình thường. Khi nghe tin "bitcoin giảm 15% trong tháng", bạn biết đó chưa phải chuyện lạ.

## 5. Mức giảm sâu nhất

Mức dao động coi lên và xuống như nhau. Nhưng không ai mất ngủ vì lãi nhiều quá. Nên có con số thứ hai, dễ hiểu hơn: **từ đỉnh, đã có lúc mất bao nhiêu?**

Giả sử bạn bỏ 100 triệu theo VN-Index đúng ngày **6/1/2022**, khi chỉ số ở 1.529 điểm:

- Ngày **15/11/2022**, chỉ số còn 912 điểm. 100 triệu còn **60 triệu**, mất 40%.
- Tới ngày **25/7/2025**, chỉ số mới về lại mức cũ. Bạn đã chờ hơn **ba năm rưỡi** chỉ để hòa.

![VN-Index theo tháng từ 2017 tới 2026 và ba lần giảm mạnh](../assets/a4-vn-index.svg)

*Đường xanh nối giá cuối mỗi tháng, còn mũi tên đi từ đỉnh tới đáy tính theo ngày, nên hai đầu mũi tên có thể lệch khỏi đường xanh một chút.*

Những lần giảm lớn nhất từ năm 2017 tới nay:

| Kênh | Từ đỉnh | Tới đáy | Giảm | Về lại đỉnh cũ, tính từ ngày lập đỉnh |
|---|---|---|---:|---|
| VN-Index | 4/2018 | 3/2020 | $-45\%$ | khoảng 3 năm |
| VN-Index | 1/2022 | 11/2022 | $-40\%$ | hơn 3 năm rưỡi |
| VN-Index | 5/2026 | 12/2026 | $-19\%$ | chưa về lại |
| Vàng thế giới | 8/2020 | 11/2022 | $-21\%$ | hơn 3 năm |
| Vàng thế giới | 1/2026 | 11/2026 | $-34\%$ | chưa về lại |
| Bitcoin | 12/2017 | 12/2018 | $-84\%$ | gần 3 năm |
| Bitcoin | 11/2021 | 11/2022 | $-77\%$ | hơn 2 năm |
| Bitcoin | 10/2025 | 12/2026 | $-66\%$ | chưa về lại |

Trước khi mua gì, thử tự hỏi: *nếu 100 triệu này còn 60 triệu và nằm im ở đó ba năm, mình có chịu được không?*

!!! warning "Đã từng về lại không có nghĩa là lần nào cũng về"
    Bảng trên nói về cả thị trường, về vàng và bitcoin. Với cổ phiếu của **một công ty**, công ty đó có thể phá sản và giá không bao giờ quay lại.

## 6. Thời điểm cần tiền

Hai người cùng mua theo VN-Index ngày 6/1/2022, cùng 100 triệu:

- **Người thứ nhất** phải đóng học phí vào tháng 11/2022. Người này buộc phải bán lúc còn 60 triệu, và mất **thật** 40 triệu.
- **Người thứ hai** chưa cần tới tiền. Ba năm rưỡi sau, tài khoản về lại 100 triệu.

Cùng một thứ, cùng ngày mua, cùng giá. Kết quả khác nhau vì **lúc cần tiền** khác nhau. Vậy rủi ro không chỉ nằm ở món đầu tư, nó còn nằm ở chỗ bạn cần tiền khi nào. Vì vậy người ta thường tách riêng số tiền sắp phải dùng, không đem đi đầu tư ([bài A6](06-truoc-khi-dau-tu.md) nói kỹ).

## 7. Chia tiền ra nhiều chỗ

*(Ví dụ giả định.)* Có hai cửa hàng. Quán kem lãi khi trời nắng, tiệm áo mưa lãi khi trời mưa:

| | Năm nắng nhiều | Năm mưa nhiều |
|---|---:|---:|
| Quán kem | $+30\%$ | $-10\%$ |
| Tiệm áo mưa | $-10\%$ | $+30\%$ |
| Góp mỗi nơi một nửa | $+10\%$ | $+10\%$ |

Mỗi cửa hàng đều có năm lỗ. Góp cả hai thì năm nào cũng lãi 10%. Mức lãi trung bình vẫn vậy, chỉ có sự hồi hộp là mất đi. Đó là **đa dạng hóa**.

Ngoài đời thì không đẹp như thế. Thử chia đôi tiền giữa cổ phiếu và vàng:

| | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---:|---:|---:|---:|---:|
| Cổ phiếu (VN-Index) | $-33\%$ | $+12\%$ | $+12\%$ | $+41\%$ | $-12\%$ |
| Vàng miếng SJC | $+7\%$ | $+6\%$ | $+11\%$ | $+79\%$ | $-14\%$ |
| Mỗi thứ một nửa | $-13\%$ | $+9\%$ | $+12\%$ | $+60\%$ | $-13\%$ |

Năm 2022, vàng đỡ được cho cổ phiếu: thay vì mất 33% thì chỉ mất 13%. Nhưng năm 2026 cả hai cùng giảm, và chia đôi cũng không giúp gì.

Bài học: chia ra chỉ có ích khi các phần **không cùng lên cùng xuống**. Mua mười cổ phiếu ngân hàng không phải là chia ra, vì tin xấu của ngành sẽ làm cả mười cùng giảm.

## 8. Đọc lại câu ban đầu

"Rủi ro cao thì lợi nhuận cao" đúng một nửa.

- **Phần đúng:** muốn có *cơ hội* lãi nhiều hơn tiết kiệm thì phải chịu khả năng lỗ. Ai hứa lãi cao mà không có rủi ro thì nên nghi ngờ.
- **Phần sai:** chịu rủi ro không **bảo đảm** được lãi. *(Ví dụ giả định.)* Một trò chơi bắt bạn bỏ 100 nghìn, có 1% cơ hội nhận 5 triệu. Chơi 100 lần tốn 10 triệu, trúng khoảng một lần được 5 triệu. Rủi ro rất cao, mà tính ra vẫn mất một nửa số tiền.

Nói cho đúng thì: *rủi ro cao nghĩa là kết quả có thể rất khác nhau, theo cả hai chiều.*

## 9. Các thuật ngữ

| Bạn vừa thấy | Tên gọi | Tiếng Anh |
|---|---|---|
| Mỗi năm lệch bao xa so với trung bình | mức dao động, độ biến động | volatility |
| Từ đỉnh đã có lúc mất bao nhiêu | mức giảm sâu nhất | maximum drawdown (MDD) |
| Chia tiền ra nhiều chỗ không cùng lên cùng xuống | đa dạng hóa | diversification |
| Hai thứ cùng lên cùng xuống tới mức nào | tương quan | correlation |

## 10. Liên hệ với data science

- **Lãi lỗ thì nhân, log của nó thì cộng.** Vì vậy dữ liệu tài chính hay dùng log return: `np.log1p(r)`. Cộng dồn log return rồi đổi ngược lại thì ra đúng 90 triệu của Kênh Xóc.
- **Mức giảm sâu nhất phụ thuộc vào thứ tự.** Xáo trộn các dòng thì trung bình và độ lệch chuẩn giữ nguyên, còn mức giảm sâu nhất thay đổi. Vì vậy phải tính nó trên đúng thứ tự thời gian. (Khi đánh giá model cũng không được xáo trộn, nhưng vì lý do khác: tránh dùng dữ liệu tương lai để đoán quá khứ.)
- **Đuôi dày.** Từ 2017 tới nay, VN-Index thường lên xuống quanh 1,2% một ngày, nhưng có sáu ngày mất hơn 6%. Nếu giá theo phân phối chuẩn thì phải hàng nghìn năm mới gặp một ngày như vậy. Model giả định phân phối chuẩn sẽ đánh giá quá thấp những ngày tệ.

## 11. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Lỗ 50% thì phải lãi 100% mới hòa. Tránh lỗ nặng quan trọng hơn là tìm lãi cao.
    2. Hỏi hai con số: bình thường lên xuống bao nhiêu, và đã có lúc mất bao nhiêu từ đỉnh.
    3. Rủi ro còn tùy lúc bạn cần tiền. Tiền sắp phải dùng thì không nên để ở chỗ có thể mất 40%.

**Một câu để góp chuyện:** "VN-Index từng mất 40% trong mười tháng của năm 2022, và phải tới giữa 2025 mới về lại. Nên hỏi lãi bao nhiêu thì cũng phải hỏi chịu được bao lâu."

## 12. Tự kiểm tra

**Câu 1.** Một cổ phiếu giảm 20% rồi tăng 20%. Bạn hòa vốn chưa?

??? proof "Đáp án"
    Chưa. 100 giảm 20% còn 80. Tăng 20% của 80 là 16, thành 96. Vẫn lỗ 4%. Muốn hòa phải tăng 25%.

**Câu 2.** Hai quỹ đều quảng cáo "trung bình 10% một năm". Bạn hỏi thêm câu gì?

??? proof "Đáp án"
    Hỏi hai câu: đó là trung bình cộng hay là mức tăng thật của số tiền sau từng ấy năm, và mức giảm sâu nhất của quỹ là bao nhiêu. Có thể thêm câu quen thuộc từ bài 0: tính từ khi nào?

**Câu 3.** Một người giữ cổ phiếu của 20 công ty, đều là công ty bất động sản. Người đó nói mình đã đa dạng hóa. Bạn nghĩ sao?

??? proof "Đáp án"
    Chưa hẳn. 20 công ty cùng ngành thường cùng lên cùng xuống. Nếu cả ngành gặp khó, cả 20 cổ phiếu cùng giảm. Cách này chỉ tránh được chuyện một công ty riêng lẻ phá sản.

## 13. Phần thêm cho ai muốn chạy code

```python
import numpy as np

xoc = np.array([0.50, -0.40])
print("trung bình cộng:", xoc.mean(), "| tiền còn:", 100 * np.prod(1 + xoc))
print("qua log return:", 100 * np.exp(np.log1p(xoc).sum()))

vn_index = np.array([1498.28, 1007.09, 1129.93, 1266.78, 1784.49, 1571.11])
lai = vn_index[1:] / vn_index[:-1] - 1
print("từng năm:", (100 * lai).round(1), "| độ lệch chuẩn:", (100 * lai.std(ddof=1)).round(1))

dinh = np.maximum.accumulate(vn_index)  # đỉnh cao nhất tính tới lúc đó
print("giảm sâu nhất, chỉ nhìn cuối năm:", (100 * (vn_index / dinh - 1).min()).round(1))
```

Đoạn code cho mức giảm sâu nhất là $-32{,}8\%$, không phải $-40\%$ như ở mục 5. Vì sao?

??? proof "Đáp án"
    Vì ở đây chỉ có giá cuối năm. Đỉnh ngày 6/1/2022 và đáy ngày 15/11/2022 đều nằm giữa năm nên không có trong dữ liệu. Lấy mẫu càng thưa thì rủi ro trông càng nhỏ. Muốn thử với giá theo tháng thì chạy `uv run python scripts/tai_du_lieu.py`, rồi mở `du-lieu/tai-ve/gia-cuoi-thang.csv`.

---

Tiếp theo trong đường nhanh: [Bài B1. Tiết kiệm](../b-cac-kenh/01-tiet-kiem.md). Nếu đi đường đầy đủ: [Bài A5. Đa dạng hóa](05-da-dang-hoa.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
