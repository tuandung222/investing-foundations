# H4. Chấm điểm tín dụng từ đầu tới cuối

!!! abstract "Học xong bài này"
    - Có một model tín dụng đi đủ các bước: chia dữ liệu, train, hiệu chỉnh xác suất, đặt ngưỡng theo tiền, kiểm tra theo nhóm khách.
    - Viết được một tờ thuyết minh model dài một trang.
    - Biết vì sao "AUC bao nhiêu" chỉ là một dòng trong tờ đó.

    **Phần H:** dự án 4 trong 5. **Thời gian:** hai ba buổi. **Dùng kiến thức từ:** [bài G10](../g-bai-toan/10-tin-dung.md).

## 1. Một câu hay nghe

> "Model xong rồi anh, AUC 0,78. Giờ deploy được chưa?"

!!! predict "Đoán thử trước khi đọc tiếp"
    Người duyệt model ở ngân hàng sẽ hỏi lại câu nào đầu tiên?

## 2. Đề bài

Dữ liệu là 30.000 khách dùng thẻ tín dụng ở Đài Loan năm 2005, giống [bài G10](../g-bai-toan/10-tin-dung.md). Cần dự đoán ai sẽ không trả được khoản đến hạn tháng sau.

Đây là chấm điểm **khách đang có thẻ** (*behavioral scoring*), vì các cột là lịch sử dùng thẻ sáu tháng gần nhất. Khách mới nộp đơn thì chưa có những cột đó. Bài mượn dữ liệu này và gọi là "duyệt" cho dễ hình dung. Ngoài đời, việc giống nhất là quyết định có cho một khách cũ vay thêm hay không.

Giả định về tiền: khách trả được thì lãi **5 triệu**, khách không trả được thì mất **40 triệu**.

Khác với G10 ở ba chỗ:

1. Chia thành **ba** phần: 18.000 để train, 6.000 để chọn ngưỡng, 6.000 chỉ mở một lần ở cuối.
2. **Hiệu chỉnh xác suất**, để "20%" đúng nghĩa là 20 trên 100 người.
3. Kiểm tra kết quả theo từng nhóm khách, dù model không dùng giới tính, tuổi, học vấn hay hôn nhân.

## 3. Chạy thử

```bash
uv run python du-an/h4_tin_dung.py
```

**Xếp hạng khách:**

| Model | AUC trên test |
|---|---:|
| Logistic regression | 0,72 |
| Gradient boosting, đã hiệu chỉnh | 0,78 |

**Xác suất có đúng nghĩa không?** Chia 6.000 khách thành năm nhóm theo điểm:

| Nhóm | Model đoán | Thật |
|---|---:|---:|
| 1, an toàn nhất | 6% | 5% |
| 2 | 11% | 11% |
| 3 | 15% | 15% |
| 4 | 22% | 22% |
| 5, rủi ro nhất | 57% | 57% |

Hai cột gần như trùng nhau. Chỉ khi đó mới được lấy xác suất nhân với tiền.

Logistic chưa hiệu chỉnh thì không được vậy: nhóm 1 đoán 7% mà thật 12%, nhóm 3 đoán 20% mà thật 11%.

**Đặt ngưỡng.** Công thức ở [bài G1](../g-bai-toan/01-ban-do.md) cho $5/(5+40)\approx11{,}1\%$. Thử từng ngưỡng trên phần validation thì được **13%**, gần với công thức. Chia dữ liệu kiểu khác thì ngưỡng tìm được chạy từ 10% tới 13%, nên đừng coi con số lẻ là quan trọng. Dùng ngưỡng 13% cho phần test:

| Cách làm | Lãi trung bình mỗi đơn |
|---|---:|
| Duyệt hết | $-4{,}95$ triệu |
| Logistic, cũng hiệu chỉnh và chọn ngưỡng trên validation | $+0{,}14$ triệu |
| Model cuối, ngưỡng 13% | $\mathbf{+0{,}53}$ triệu |

Model cuối duyệt 39% số đơn. Trong số được duyệt có 8,1% không trả, so với 22% của tất cả.

## 4. Kiểm tra theo nhóm khách

| Nhóm | Được duyệt | Không trả, cả nhóm | Không trả, trong số đã duyệt |
|---|---:|---:|---:|
| Nam | 35% | 24% | 9% |
| Nữ | 41% | 21% | 8% |
| Dưới 30 tuổi | **34%** | 22% | **7%** |
| Từ 30 tuổi | **41%** | 22% | **9%** |

Nhìn hai dòng cuối. Hai nhóm tuổi có tỷ lệ không trả **bằng nhau**, nhưng người trẻ được duyệt ít hơn 7 điểm phần trăm, dù model không hề thấy cột tuổi. Chia dữ liệu lại 15 kiểu khác nhau thì cả 15 lần người trẻ đều được duyệt ít hơn, từ 4 tới 10 điểm.

Cột cuối thì khác. Trong số đã duyệt, 7% của 668 người trẻ không trả, so với 9% của 1.656 người còn lại. Chênh có hơn một điểm, cỡ sai số, và 6 trong 15 kiểu chia cho kết quả ngược lại. Nên **chưa thể** nói model quá khắt với người trẻ. Chỉ nói được là hai nhóm được duyệt không đều, và cần tìm hiểu vì sao.

Một lý do có thể có: hạn mức thẻ của người trẻ thấp hơn, và model dùng hạn mức. Bỏ cột tuổi đi không làm mất thông tin về tuổi.

Bảng này không tự trả lời "có công bằng không". Nó cho người có trách nhiệm một con số cụ thể để bàn, thay vì câu "model không dùng tuổi nên công bằng".

## 5. Tờ thuyết minh model

Đáp án cho câu đoán ở đầu bài thường là: **"Dữ liệu này lấy từ đâu, và có giống khách sắp tới không?"** Tờ thuyết minh trả lời sẵn những câu như vậy:

| Mục | Ví dụ cho dự án này |
|---|---|
| Dùng để làm gì | Báo sớm khách **đang có thẻ** dễ trễ hạn tháng sau. Không dùng cho người mới nộp đơn, không dùng để đòi nợ |
| Dữ liệu | 30.000 khách, Đài Loan, 2005. **Không đại diện cho Việt Nam hôm nay** |
| Nhãn | Không trả khoản đến hạn của đúng một tháng sau |
| Không dùng cột nào, vì sao | Giới tính, học vấn, hôn nhân, tuổi |
| Kết quả | AUC, độ khớp xác suất, lãi mỗi đơn |
| Ngưỡng và cách chọn | 13%, chọn trên validation, theo giả định lãi 5 và lỗ 40 |
| Nhóm khách | Bảng ở mục 4 |
| Khi nào phải làm lại | Tỷ lệ không trả lệch quá 3 điểm so với dự đoán, hoặc PSI vượt 0,25 |
| **Hạn chế** | Chỉ có người **đã được cấp thẻ**. Không biết người từng bị từ chối sẽ ra sao |

**PSI** (*population stability index*) đo khách hôm nay khác khách lúc train bao nhiêu. Thói quen trong ngành: dưới 0,1 là ổn, trên 0,25 là phải xem lại. Ở đây nó là 0,002, vì train và test cắt ra từ cùng một bảng. Ngoài đời sẽ không đẹp như vậy.

## 6. Chấm bài của mình

- [ ] Ba phần dữ liệu tách nhau, test chỉ mở một lần.
- [ ] Có baseline logistic.
- [ ] Bảng "đoán và thật" theo nhóm điểm.
- [ ] Ngưỡng tính ra từ tiền, có ghi giả định.
- [ ] Bảng theo nhóm khách, kèm một câu nhận xét thành thật.
- [ ] Tờ thuyết minh có mục hạn chế, ít nhất ba dòng.
- [ ] Người khác tải về chạy lại được bằng một lệnh.

## 7. Pháp lý ở Việt Nam

Bộ dữ liệu này công khai, đã bỏ tên khách. Đừng lấy dữ liệu khách hàng ở công ty để làm dự án cá nhân, kể cả khi đã xóa tên. Dùng dữ liệu cá nhân thật để chấm điểm thì phải theo Luật Bảo vệ dữ liệu cá nhân, xem [bài G10](../g-bai-toan/10-tin-dung.md).

## 8. Liên hệ với data science

- **Hiệu chỉnh xác suất** (*calibration*) là bước hay bị bỏ. Phải **kiểm tra** trước, lệch thì mới cần chỉnh. Ở đây logistic lệch nhiều, còn cây chưa hiệu chỉnh đã khớp sẵn khá tốt.
- **Bỏ một cột không xóa được thông tin trong cột đó.** Các cột khác thường đoán được nó.
- **Tờ thuyết minh** (*model card*) giúp chính mình sau sáu tháng nữa, khi đã quên hết.

## 9. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Train để học, validation để chọn ngưỡng, test để báo cáo một lần.
    2. Xác suất phải khớp với thực tế trước khi nhân với tiền.
    3. Không dùng cột tuổi thì kết quả vẫn có thể khác nhau theo tuổi. Phải đo mới biết.

**Một câu để góp chuyện:** "Model không có cột tuổi mà người dưới 30 vẫn được duyệt ít hơn 7 điểm, dù tỷ lệ không trả của hai nhóm bằng nhau."

## 10. Tự kiểm tra

**Câu 1.** Lãi 3 triệu, lỗ 27 triệu. Ngưỡng theo công thức là bao nhiêu?

??? proof "Đáp án"
    $3:(3+27)=10\%$.

**Câu 2.** Chọn ngưỡng ngay trên tập test rồi báo cáo lãi của ngưỡng đó. Con số bị lệch về phía nào?

??? proof "Đáp án"
    Đẹp hơn thật, vì ngưỡng đã được chọn cho đúng nhóm người đó.

**Câu 3.** Model đoán nhóm 5 có 57% không trả, nhưng tháng này thực tế là 70%. AUC vẫn 0,78. Có sao không?

??? proof "Đáp án"
    Có. Xếp hạng vẫn đúng nhưng xác suất đã lệch, nên ngưỡng 13% không còn đúng với tiền nữa. Cần hiệu chỉnh lại.

## 11. Bài tập mở rộng

Lãi và lỗ là giả định. Đổi thử xem quyết định thay đổi ra sao.

```python
import sys

sys.path.insert(0, "du-an")
import h4_tin_dung as h4

r = h4.run()
print("ngưỡng", round(r["nguong"], 3), "duyệt", round(r["duyet"], 2))
for lo in (20, 40, 80):  # mất bao nhiêu triệu khi khách không trả
    print(f"mất {lo} triệu thì theo công thức chỉ duyệt khi p dưới {5 / (5 + lo):.1%}")
for nhom, (duyet, ca_nhom, da_duyet, _) in r["nhom"].items():
    print(f"{nhom:13} duyệt {duyet:.0%}, không trả {ca_nhom:.0%}, sau duyệt {da_duyet:.0%}")
```

---

Tiếp theo: [Bài H5. Hỏi đáp trên báo cáo tài chính](05-hoi-dap-bao-cao.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
