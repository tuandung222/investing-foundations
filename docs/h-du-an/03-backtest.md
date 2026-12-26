# H3. Một backtest trung thực

!!! abstract "Học xong bài này"
    - Có một backtest chọn tham số ở phần đầu, chấm **một lần** ở phần sau, có phí và thuế.
    - Thấy một quy tắc đẹp trên dữ liệu cũ thua việc để yên trên dữ liệu mới.
    - Biết viết một báo cáo mà người khác tin được, kể cả khi kết quả không đẹp.

    **Phần H:** dự án 3 trong 5. **Thời gian:** một hai buổi. **Dùng kiến thức từ:** [bài C1](../c-thi-truong/01-mua-mot-co-phieu.md) và [bài G6](../g-bai-toan/06-backtest.md).

## 1. Một câu hay nghe

> "Quy tắc này em test rồi, lãi gần gấp đôi mua để yên."

!!! predict "Đoán thử trước khi đọc tiếp"
    Thử 15 quy tắc trên VN-Index từ 2017 tới 2022, lấy cái tốt nhất, rồi đem dùng từ 2023 tới nay. Nó sẽ hơn hay kém việc mua một lần rồi để yên?

## 2. Đề bài

Quy tắc đường trung bình như ở [bài G6](../g-bai-toan/06-backtest.md): khi trung bình ngắn nằm trên trung bình dài thì giữ, không thì đứng ngoài. Có 15 cặp để chọn, từ (2, 20) tới (20, 200).

Bốn yêu cầu, thiếu một cái là không tính:

1. Quyết định cuối phiên hôm nay, tới phiên sau mới có tác dụng.
2. Trừ phí và thuế 0,2% **mỗi chiều**.
3. Chọn cặp tốt nhất chỉ bằng dữ liệu **trước 2023**. Từ 2023 trở đi mở ra đúng một lần.
4. So với để yên, và so với **may rủi**.

## 3. Kết quả

```bash
uv run python scripts/tai_du_lieu.py
uv run python du-an/h3_backtest.py
```

Lệnh đầu tải giá về máy bạn, chạy một lần là đủ. Dòng đầu tiên của lệnh sau cho biết đang dùng VN-Index thật hay chuỗi ngẫu nhiên.

Phần đầu chọn cặp (2, 20), là cặp có Sharpe cao nhất. *(VN-Index theo ngày, tới 24/12/2026, chưa tính cổ tức.)*

| | Tới hết 2022, dùng để chọn | Từ 2023, không dùng để chọn |
|---|---:|---:|
| Quy tắc (2, 20), sau phí | $+57\%$ | $\mathbf{+21\%}$ |
| Mua rồi để yên | $+31\%$ | $\mathbf{+56\%}$ |
| Sharpe của quy tắc | 0,34 | 0,03 |
| Sharpe của để yên | 0,10 | 0,44 |

Trên phần đầu, quy tắc lãi gần gấp đôi để yên, đúng như câu mở bài. Trên phần sau, nó **thua xa**. Đó là đáp án cho câu đoán.

Trước phí, quy tắc lãi 40% trên phần sau. Qua 38 lượt mua bán, phí và thuế lấy mất khoảng một nửa.

*Sharpe ở đây đã trừ lãi tiết kiệm 5% một năm, như [bài G6](../g-bai-toan/06-backtest.md). Bảng coi tiền nằm chờ là không có lãi. Nếu lúc đứng ngoài vẫn được 5% một năm thì quy tắc lên khoảng 30%, Sharpe 0,21, vẫn thua để yên.*

## 4. So với may rủi

Thua để yên thì đã rõ. Nhưng quy tắc này có biết gì không? Để trả lời, giữ nguyên hình dạng các lần mua bán, cũng 38 lần, cũng 60% thời gian giữ, chỉ **dời cả khối sang chỗ khác trong lịch**. Phần sau có 990 phiên nên có 989 cách dời. Thử hết.

Quy tắc thật hơn được **71%** số cách dời. Một quy tắc vô dụng cũng đạt mức đó hoặc cao hơn trong gần ba trên mười lần, nên chưa đủ để nói nó biết gì. Mốc hay dùng là 95%.

Ở đây chỉ một cặp được chấm trên phần sau, nên giữ mốc 95% là được. Nếu đem cả 15 cặp ra chấm trên phần sau rồi khoe cặp đẹp nhất thì mốc phải cao hơn nhiều, vì có 15 lần để gặp may.

## 5. Nội dung của bản báo cáo

| Mục | Viết gì |
|---|---|
| Câu hỏi | Một câu. "Quy tắc trung bình động có hơn để yên trên VN-Index không?" |
| Dữ liệu | Nguồn, từ ngày nào tới ngày nào, đã điều chỉnh chưa, thiếu gì |
| Đã thử bao nhiêu cách | **15.** Con số này hay bị giấu nhất |
| Chi phí | 0,2% mỗi chiều, chưa tính giá bị đẩy |
| Kết quả ngoài mẫu | Bảng ở mục 3 |
| So với may rủi | 71% |
| **Hạn chế** | Giai đoạn từ 2023 đã được xem ở [bài G6](../g-bai-toan/06-backtest.md), nên không hẳn là "chưa từng thấy". Chỉ một chỉ số, chỉ bốn năm, không mua được VN-Index trực tiếp mà phải qua quỹ hoặc phái sinh, chưa tính cổ tức nên để yên còn bị thiệt |
| Kết luận | "Chưa thấy bằng chứng quy tắc này có ích" |

Kết luận đó không phải là thất bại. Một dự án nói "không" có bằng chứng đáng tin hơn rất nhiều so với một dự án khoe 300%.

## 6. Khi chưa tải dữ liệu

Chương trình tự chuyển sang một chuỗi giá **ngẫu nhiên**. Trên đó không quy tắc nào giỏi thật được. Muốn thử nhiều chuỗi khác nhau, kể cả khi đã có dữ liệu thật, thì thêm một con số ở cuối:

```bash
uv run python du-an/h3_backtest.py 7
```

Repo đã thử 300 chuỗi như vậy. Ở phần đầu, cặp được chọn hơn để yên trong **47%** số chuỗi. Sang phần sau chỉ còn **30%**. Không ở đâu có tài năng cả: phần đầu đẹp là vì được chọn từ 15 cặp, phần sau kém là vì vẫn phải trả phí.

## 7. Pháp lý ở Việt Nam

Chạy thử trên dữ liệu thì được. Bán kết quả như một "tín hiệu", hoặc nối vào tài khoản để máy tự đặt lệnh, thì vướng quy định ở [bài G13](../g-bai-toan/13-khop-lenh.md) và [trang Pháp lý](../phap-ly.md).

## 8. Liên hệ với data science

- **Tập test chỉ mở một lần.** Mở lần hai để "chỉnh thêm chút" thì nó đã thành tập validation.
- **Kiểm định bằng cách xáo trộn** (*permutation test*) dùng được ở mọi nơi: giữ nguyên hình dạng, phá mối liên hệ, xem kết quả thật có nổi bật không. Ở đây phải dời cả khối chứ không xáo từng ngày, vì các ngày giữ nằm liền nhau.
- **Phần lớn ý tưởng thua một baseline tốt**, nên so với baseline ngay từ đầu.

## 9. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Chọn ở phần đầu, chấm một lần ở phần sau.
    2. So với để yên và so với may rủi, sau khi đã trừ phí.
    3. Ghi rõ đã thử bao nhiêu cách, và phần hạn chế.

**Một câu để góp chuyện:** "Quy tắc tốt nhất trong 15 cái, đem qua giai đoạn sau thì lãi 21%, còn để yên lãi 56%."

## 10. Tự kiểm tra

**Câu 1.** Một quy tắc mua và bán 38 lượt, mỗi lượt 0,4%. Phí ăn mất khoảng bao nhiêu, nếu cộng thẳng?

??? proof "Đáp án"
    $38\times0{,}4\%\approx15\%$. Con số thật tùy vào lúc nào thì mất phí, nhưng cỡ đó.

**Câu 2.** Bạn chấm trên phần sau, thấy kém, bèn thử thêm cặp (3, 30) và nó đẹp. Báo cáo con số đẹp đó có được không?

??? proof "Đáp án"
    Không. Phần sau đã bị dùng để chọn. Muốn báo cáo thì phải chờ dữ liệu mới, hoặc nói rõ đây là kết quả sau khi đã nhìn tập test.

**Câu 3.** Quy tắc hơn 71% số cách dời lịch. Nói "có 71% khả năng quy tắc này tốt" thì sai ở đâu?

??? proof "Đáp án"
    71% là tỷ lệ các lịch đã dời kém hơn nó, không phải xác suất quy tắc tốt. Nếu quy tắc vô dụng thì con số này rơi vào đâu cũng được, từ 0 tới 100%.

## 11. Bài tập mở rộng

```python
import sys

sys.path.insert(0, "du-an")
import h3_backtest as h3

ngay, gia = h3.prices()
loi = [0.0, *(gia[1:] / gia[:-1] - 1)]
print("dữ liệu thật" if h3.DATA.exists() else "chuỗi ngẫu nhiên", len(gia), "phiên")
for phi in (0.0, 0.001, 0.002, 0.004):
    r = h3.result(h3.signal(gia, 2, 20), h3.np.array(loi), phi)
    print(f"phí mỗi chiều {phi:.1%}: lãi {r['lai']:+.0%}, Sharpe {r['sharpe']:.2f}")
```

---

Tiếp theo: [Bài H4. Chấm điểm tín dụng từ đầu tới cuối](04-tin-dung.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
