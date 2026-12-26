# A5. Đa dạng hóa

!!! abstract "Học xong bài này"
    - Hiểu vì sao chia tiền ra nhiều chỗ làm giảm rủi ro, và khi nào thì không.
    - Biết đa dạng hóa làm được gì và **không** làm được gì, qua thí nghiệm trên 404 cổ phiếu thật.
    - Nhận ra những cách chia trông thì nhiều mà thực ra vẫn là một chỗ.

    **Phần A:** bài 5 trong 6. **Thời gian đọc:** khoảng 14 phút. **Cần biết trước:** [bài A4](04-rui-ro.md).

*Nhắc lại: [bài A4](04-rui-ro.md) có quán kem và tiệm áo mưa. Mỗi quán đều có năm lỗ, góp cả hai thì năm nào cũng lãi. Bài này tính xem ngoài đời chia ra giúp được bao nhiêu.*

## 1. Một câu hay nghe

> "Đừng bỏ hết trứng vào một giỏ."

Ai cũng biết câu này. Nhưng nó chưa trả lời hai câu quan trọng hơn: bao nhiêu giỏ thì đủ, và các giỏ có đang nằm trên cùng một chiếc xe không.

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Một trò tung đồng xu: ngửa lãi 30%, sấp lỗ 10%. Bỏ hết tiền vào một đồng xu thì khả năng lỗ là 1/2. Chia đôi cho hai đồng xu thì còn bao nhiêu?
    2. Cuối năm 2021, bạn nhắm mắt chọn bừa một cổ phiếu trên sàn HOSE rồi giữ năm năm. Khả năng mất hơn nửa số tiền là khoảng 5%, 20% hay 40%?

## 2. Hai đồng xu

*(Ví dụ giả định.)* Mỗi đồng xu ngửa thì lãi 30%, sấp thì lỗ 10%. Tính trung bình là lãi 10%.

**Bỏ hết 100 triệu vào một đồng xu.** Được 130 hoặc còn 90, mỗi khả năng một nửa.

**Chia đôi, mỗi đồng xu 50 triệu.** Có bốn trường hợp, khả năng như nhau:

| Đồng xu 1 | Đồng xu 2 | Tổng cộng có |
|---|---|---:|
| ngửa | ngửa | 130 triệu |
| ngửa | sấp | 110 triệu |
| sấp | ngửa | 110 triệu |
| sấp | sấp | 90 triệu |

Chỉ còn một trường hợp lỗ trong bốn. Khả năng lỗ giảm từ 1/2 xuống **1/4**, và đó là đáp án cho câu đoán thứ nhất. Trung bình vẫn là 110 triệu. Chia cho mười đồng xu thì khả năng lỗ chỉ còn khoảng 5%.

Cái giá phải trả: khả năng được trọn 130 triệu cũng giảm, từ 1/2 xuống 1/4. **Chia ra làm kết quả tệ nhất và kết quả đẹp nhất cùng hiếm đi.**

## 3. Tương quan

Ví dụ trên chỉ đúng khi hai đồng xu không liên quan gì tới nhau. Thử dán chúng lại, một đồng ngửa thì đồng kia cũng ngửa. Lúc này chia đôi hay không cũng y như nhau: được 130 hoặc 90.

Mức độ "dính" này là **tương quan** (*correlation*), con số từ $-1$ tới $+1$.

Ở mục 2, cả $+30\%$ lẫn $-10\%$ đều cách mức trung bình $+10\%$ đúng 20 điểm, nên một đồng xu dao động **20%** (độ lệch chuẩn, đã gặp ở bài A4). Chia đôi cho hai đồng xu thì nhân con số đó với $\sqrt{(1+\rho)/2}$, trong đó $\rho$ là tương quan:

| Tương quan | Nghĩa là | Mức dao động khi chia đôi |
|---:|---|---:|
| $+1$ | luôn cùng lên cùng xuống | 20% |
| $+0{,}5$ | hay đi cùng nhau | 17,3% |
| $0$ | không liên quan | 14,1% |
| $-1$ | luôn ngược nhau, như quán kem và tiệm áo mưa | 0% |

Vậy có hai câu phải hỏi khi chia tiền: chia ra **mấy phần**, và các phần **dính vào nhau tới mức nào**. Câu sau thường quan trọng hơn.

## 4. Thí nghiệm trên 404 cổ phiếu thật

Lấy toàn bộ 404 cổ phiếu có mặt trên HOSE, sàn chứng khoán lớn nhất Việt Nam, ngày 31/12/2021, kể cả những mã sau này rời sàn. Chọn bừa $N$ mã, chia đều tiền, rồi giữ nguyên tới 24/12/2026. Lặp lại 100.000 lần cho mỗi $N$. Giá đã tính cả cổ tức.

| Số mã | 10% số lần xui nhất, từ mức này trở xuống | Kết quả ở giữa (trung vị) | 10% số lần may nhất, từ mức này trở lên | Mất hơn nửa số tiền |
|---:|---:|---:|---:|---:|
| 1 | $-84\%$ | $-35\%$ | $+63\%$ | **40%** số lần |
| 5 | $-54\%$ | $-23\%$ | $+19\%$ | 13% |
| 20 | $-38\%$ | $-21\%$ | $-1\%$ | dưới 1% |
| 50 | $-31\%$ | $-20\%$ | $-8\%$ | gần như 0 |
| cả 404 | $-20\%$ | $-20\%$ | $-20\%$ | 0 |

![Chọn càng nhiều mã, kết quả càng tụ lại quanh mức trung bình của cả sàn](../assets/a5-so-ma.svg)

*Chấm tròn là trung vị. Dải xanh đi từ mức của 10% số lần xui nhất tới mức của 10% số lần may nhất.*

Chọn bừa một mã thì 40% số lần mất hơn nửa. Đó là đáp án cho câu đoán thứ hai.

Đọc bảng theo từng ý:

1. **Đa dạng hóa tránh được thảm họa.** Khả năng mất hơn nửa đi từ 40% xuống dưới 1% khi có 20 mã.
2. **Cơ hội lãi đậm cũng mất theo.** Với một mã, 1 trong 10 lần được lãi 63% trở lên. Với 20 mã, hơn 9 trên 10 lần là lỗ.
3. **Nó không biến lỗ thành lãi.** Mua cả sàn vẫn lỗ 20%. Càng chia, bạn càng nhận đúng kết quả trung bình của cả nhóm, dù trung bình đó tốt hay xấu.

!!! warning "Đừng rút ra từ bảng này rằng cổ phiếu luôn lỗ"
    Ngày bắt đầu là cuối năm 2021, gần sát đỉnh của thị trường. Đổi ngày bắt đầu thì cột "kết quả ở giữa" sẽ khác hẳn. Thứ đáng nhớ là hình dạng của bảng: càng nhiều mã thì kết quả càng tụ lại.

    Cùng năm năm đó VN-Index **tăng** 5%, còn mua đều 404 mã lại lỗ 20%. Vì VN-Index tính công ty lớn nặng hơn, và vài công ty lớn, nhất là nhóm Vingroup, tăng rất mạnh. Chuyện này có ở [bài B4](../b-cac-kenh/04-co-phieu.md).

## 5. Số mã cần có

Cũng thí nghiệm đó, giờ xem mức dao động từng tháng:

| Số mã | 1 | 5 | 20 | 50 | cả 404 |
|---|---:|---:|---:|---:|---:|
| Một tháng thường lệch khoảng | 10,5% | 6,5% | 5,3% | 5,0% | 4,8% |

Từ 1 lên 20 mã giảm được một nửa. Từ 20 lên 404 mã gần như không giảm thêm.

Nếu các cổ phiếu không liên quan gì tới nhau thì 20 mã phải kéo dao động xuống còn khoảng 2,4%. Thực tế dừng ở 5%, vì các cổ phiếu có dính vào nhau. Tương quan trung bình giữa hai mã bất kỳ ở đây là **0,23**. Nghe thì thấp, nhưng đủ để có một cái sàn mà mua thêm bao nhiêu mã cũng không xuống dưới được.

Từ đó người ta tách rủi ro ra hai loại:

- **Rủi ro riêng** (*idiosyncratic risk*): giám đốc bị bắt, nhà máy cháy, công ty làm ăn thua lỗ. Mua nhiều mã thì loại này gần như biến mất.
- **Rủi ro thị trường** (*market risk*): lãi suất tăng, nhà đầu tư nước ngoài rút tiền, dịch bệnh. Cả sàn cùng giảm, mua bao nhiêu mã cũng không tránh được.

Vậy bao nhiêu mã thì đủ? Không có một con số chung. Một nghiên cứu nổi tiếng năm 1987 trên cổ phiếu Mỹ kết luận cần ít nhất 30 tới 40 mã. Bảng của ta cho thấy phần lớn lợi ích đã có ở khoảng 20 mã, nhưng từ 20 lên 50 thì trường hợp xui vẫn đỡ thêm được 7 điểm phần trăm.

Tự mua và theo dõi 20 tới 50 mã tốn rất nhiều công. Đó là lý do tồn tại của quỹ mở và ETF ở [bài B6](../b-cac-kenh/06-quy-mo-etf.md): mua một chứng chỉ quỹ là đã có vài chục mã.

## 6. Ảnh hưởng của vài mã tăng mạnh

Trong 404 mã ở trên:

- 281 mã lỗ, 123 mã có lãi. Trong đó chỉ **18 mã** tăng hơn gấp đôi.
- Mã tốt nhất lãi 396%, mã tệ nhất mất 98%.
- Trung bình cả nhóm lỗ 20%. Bỏ 20 mã tốt nhất ra thì trung bình tụt xuống lỗ **30%**.

Tức là kết quả chung phụ thuộc rất nhiều vào một nhóm nhỏ. Ở Mỹ cũng vậy. Một nghiên cứu trên gần 26.000 cổ phiếu từ năm 1926 thấy rằng hơn một nửa có kết quả cả đời thua cả tín phiếu kho bạc, tức khoản cho chính phủ Mỹ vay ngắn hạn, được coi là gần như không có rủi ro. Còn toàn bộ phần của cải mà thị trường tạo ra, tính trên mức của tín phiếu, đến từ khoảng **4% số công ty**.

Điều này giải thích vì sao với một mã, kết quả ở giữa ($-35\%$) lại tệ hơn trung bình ($-20\%$). Chọn bừa ít mã thì nhiều khả năng bạn **không có** những mã kéo cả nhóm đi lên. Có thể nghĩ là "vậy chỉ cần chọn đúng 4% đó". Đúng, nhưng phải biết trước chúng là mã nào, và [bài G4](../g-bai-toan/04-du-bao-gia.md) cho thấy việc đó khó tới đâu.

## 7. Chia giữa các kênh

Cổ phiếu dính vào nhau, vậy chia giữa cổ phiếu và thứ khác thì sao? Dùng giá cuối mỗi tháng từ tháng 8/2017 tới 24/12/2026, coi như đầu mỗi tháng lại chia đôi cho đều:

| | Một tháng thường lệch khoảng | Mức giảm sâu nhất |
|---|---:|---:|
| VN-Index | 6,2% | $-44\%$ |
| Vàng thế giới (USD) | 4,4% | $-31\%$ |
| Nửa này nửa kia | **4,1%** | **$-24\%$** |

*(Ở đây chỉ dùng giá cuối tháng nên mức giảm nông hơn một chút so với bảng tính theo ngày ở bài A4.)*

Nửa này nửa kia êm hơn cả hai thứ đứng riêng. Vì tương quan giữa chúng chỉ là 0,16.

Nhưng đừng coi 0,16 là hằng số. Tách ra hai giai đoạn thì được hai con số khác hẳn:

- Từ tháng 9/2017 tới hết 2021: 0,00.
- Từ 2022 tới nay: **0,31**.

Tương quan đã thay đổi, hay chỉ là nhiễu? Mỗi giai đoạn chỉ có 52 và 60 tháng, nên chưa kết luận chắc được. Khoảng tin cậy 95% rất rộng: từ $-0{,}27$ tới $0{,}28$ cho giai đoạn đầu, từ $0{,}06$ tới $0{,}52$ cho giai đoạn sau.

Và lúc cần nhất thì sao? Trong 112 tháng đó, có 8 tháng VN-Index mất hơn 8%. Vàng tăng trong 3 tháng, giảm trong 5 tháng. Phần lớn chỉ giảm nhẹ nên vẫn đỡ được phần nào. Riêng tháng 3/2026, VN-Index mất 10,9% còn vàng mất **11,4%**.

Bài học: vàng từng đỡ được cho cổ phiếu, nhưng không có luật nào bắt nó phải đỡ. Tương quan là số đo của quá khứ. Có những lúc nhiều người cùng cần tiền mặt và bán mọi thứ bán được, khi đó những thứ vốn không liên quan có thể rơi cùng nhau.

Thứ duy nhất trong các bài đã học gần như không giảm theo là **tiền gửi tiết kiệm**. Giữ một phần tiền ở đó cũng là đa dạng hóa, dù nghe không hay bằng.

## 8. Đa dạng hóa giả

Bốn cách chia trông thì nhiều mà vẫn là một chỗ:

**Mười cổ phiếu cùng ngành.** 17 ngân hàng có trên HOSE cuối 2021 có tương quan trung bình với nhau là 0,48, gấp đôi mức 0,23 của cả sàn. Mua 10 ngân hàng thay vì một thì dao động giảm 28%. Mua 10 mã bất kỳ thay vì một thì giảm 45%. Đã vậy, kết quả cuối cùng còn phụ thuộc vào chuyện ngành đó gặp may hay gặp hạn.

**Ba quỹ ETF cùng theo VN30.** VN30 là chỉ số của 30 cổ phiếu lớn trên HOSE. Ba quỹ, ba công ty quản lý, nhưng bên trong là cùng 30 cổ phiếu. Mua quỹ thứ hai và thứ ba gần như không thêm được gì.

**Quỹ chỉ số nghiêng về một nhóm.** Mua theo chỉ số là mua nhiều mã, nhưng tiền không chia đều. Khi vài mã chiếm phần lớn chỉ số thì bạn vẫn đang đặt cược vào vài mã đó.

**Cổ phiếu của chính công ty mình.** Lương, thưởng và tiền đầu tư cùng nằm ở một nơi. Công ty gặp chuyện thì mất cả ba cùng lúc. Vụ Enron ở Mỹ là ví dụ hay được nhắc: cuối năm 2000, hơn 60% tiền trong quỹ hưu trí 401(k) của nhân viên là cổ phiếu Enron. Một năm sau công ty phá sản. Nhận cổ phiếu thưởng (ESOP) là chuyện bình thường, chỉ cần đếm nó vào phần "cùng một giỏ" với lương.

## 9. Cái giá của đa dạng hóa

- **Phí.** Càng nhiều món thì càng nhiều lần mua bán, và quỹ thu phí quản lý hằng năm.
- **Không bao giờ có kết quả đẹp nhất.** Trong năm món luôn có một món làm bạn tiếc vì không bỏ hết vào đó. Đó là dấu hiệu chia đúng, không phải chia sai.
- **Tỷ lệ tự trôi.** *(Ví dụ từ bảng năm năm ở [bài 0](../index.md).)* Cuối 2021 chia đôi: 50 triệu theo VN-Index, 50 triệu vàng SJC. Tới 24/12/2026 thành khoảng 52 và 107 triệu. Không làm gì cả mà vàng đã chiếm **67%**. Muốn quay về một nửa thì phải bán bớt vàng và mua thêm cổ phiếu, việc này gọi là **tái cân bằng** (*rebalancing*). Mỗi lần làm đều tốn phí và phần chênh giữa giá mua với giá bán, nên người ta thường chỉ làm thưa thớt.

## 10. Các thuật ngữ

| Bạn vừa thấy | Tên gọi | Tiếng Anh |
|---|---|---|
| Toàn bộ những thứ bạn đang giữ | danh mục đầu tư | portfolio |
| Mức độ hai thứ đi cùng nhau, từ $-1$ tới $+1$ | tương quan | correlation |
| Rủi ro của một công ty, chia ra thì giảm | rủi ro riêng | idiosyncratic risk |
| Rủi ro của cả sàn, chia ra không giảm | rủi ro thị trường | market risk |
| Đưa tỷ lệ về như ban đầu | tái cân bằng | rebalancing |

## 11. Liên hệ với data science

- **Đa dạng hóa là ensemble.** Trung bình $N$ model có cùng độ dao động $\sigma$ và tương quan $\rho$ với nhau thì phương sai còn $\rho\sigma^2+\frac{1-\rho}{N}\sigma^2$. Tăng $N$ chỉ xóa được phần sau. Thay số của bài này: $\sqrt{0{,}23}\times10{,}5\%\approx5\%$, đúng mức sàn ở mục 5.
- **Vì sao random forest chọn ngẫu nhiên cột cho mỗi lần chia nhánh.** Để các cây bớt giống nhau, tức là hạ $\rho$. Thêm cây thì chỉ tăng $N$. Mười bản copy của cùng một model cũng giống mười cổ phiếu ngân hàng.
- **Ma trận tương quan rất nhiễu.** 404 mã có hơn 81 nghìn cặp, mà chỉ có 60 tháng dữ liệu. Tối ưu danh mục thẳng trên ma trận đó thì kết quả thường khớp nhiễu. Đây là bài toán của bài G7.
- **Phân phối lệch thì nhìn trung vị.** Ở mục 6, trung bình lỗ 20% mà trung vị lỗ 35%. Báo cáo chỉ ghi trung bình sẽ che mất chuyện một người bình thường nhận được gì.

## 12. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Đa dạng hóa đưa bạn về kết quả trung bình của nhóm. Thảm họa hiếm đi, lãi đậm cũng hiếm đi, và nó không tự tạo ra lãi.
    2. Quan trọng là các phần có cùng rơi hay không, chứ không phải có bao nhiêu phần.
    3. Nó tránh được rủi ro riêng của một công ty, không tránh được lúc cả thị trường giảm.

**Một câu để góp chuyện:** "Cuối 2021 nhắm mắt chọn một mã trên HOSE rồi giữ tới giờ thì 40% khả năng là mất hơn nửa. Chọn 20 mã thì gần như không, nhưng phần lớn vẫn lỗ: mua đều cả sàn là lỗ 20%, dù VN-Index tăng 5% nhờ vài công ty lớn."

## 13. Tự kiểm tra

**Câu 1.** Bạn có 5 quỹ cổ phiếu Việt Nam của 5 công ty khác nhau. Năm nay cả thị trường giảm 20%. Bạn kỳ vọng gì?

??? proof "Đáp án"
    Cả 5 quỹ nhiều khả năng đều giảm. Chia ra 5 quỹ giúp tránh chuyện một quỹ quản lý kém, không giúp tránh rủi ro thị trường, vì cả 5 cùng giữ cổ phiếu Việt Nam.

**Câu 2.** Hai món cùng dao động 20%, tương quan 0,9. Chia đôi thì dao động còn khoảng 19,5%. Có đáng để mua cả hai không?

??? proof "Đáp án"
    Xét riêng mức dao động thì gần như không giảm. Vẫn có thể có lý do khác, ví dụ sợ một trong hai công ty phá sản. Nhưng nếu mục đích là cho êm hơn thì nên tìm món có tương quan thấp hơn.

**Câu 3.** Một người nói: "Mình giữ 20 mã rồi nên không lo lỗ nặng". Sửa lại câu này cho đúng.

??? proof "Đáp án"
    20 mã thuộc nhiều ngành thì khó mất nặng vì **một** công ty. Nhưng khi cả thị trường rơi thì vẫn rơi theo. Từ đỉnh tháng 1/2022 tới đáy tháng 11/2022, chính VN-Index mất 40%, mà đó đã là mấy trăm mã.

## 14. Phần thêm cho ai muốn chạy code

```python
import numpy as np

rng = np.random.default_rng(0)
so_van, dao_dong = 100_000, 20

for tuong_quan in (0.0, 0.23, 1.0):
    # Mỗi món = phần chung của cả thị trường + phần riêng của nó.
    chung = rng.normal(size=(so_van, 1))
    ket_qua = []
    for so_mon in (1, 5, 20, 100):
        rieng = rng.normal(size=(so_van, so_mon))
        mon = tuong_quan**0.5 * chung + (1 - tuong_quan) ** 0.5 * rieng
        ket_qua.append(dao_dong * mon.mean(axis=1).std())
    print(f"tương quan {tuong_quan}:", np.round(ket_qua, 1))
```

Hàng đầu giảm mãi về gần 0. Hàng giữa dừng quanh $20\times\sqrt{0{,}23}\approx9{,}6$. Hàng cuối không giảm chút nào. Muốn chạy lại thí nghiệm trên 404 cổ phiếu thì xem `scripts/tinh_phan_a.py`.

---

Tiếp theo: [Bài A6. Việc nên làm trước khi đầu tư](06-truoc-khi-dau-tu.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
