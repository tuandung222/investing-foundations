# G3. Nguồn dữ liệu

!!! abstract "Học xong bài này"
    - Biết lấy dữ liệu giá và báo cáo tài chính của Việt Nam ở đâu.
    - Hiểu vì sao lấy danh sách cổ phiếu của hôm nay để nhìn lại quá khứ thì kết quả dễ đẹp hơn sự thật.
    - Ghép được báo cáo tài chính vào bảng giá mà không vô tình dùng thông tin của tương lai.

    **Phần G:** bài 3 trong 15. **Thời gian đọc:** khoảng 16 phút. **Cần biết trước:** [bài G2](02-du-lieu-gia.md).

*Nhắc lại: bài G2 làm sạch giá của một cổ phiếu. Bài này gom dữ liệu của nhiều cổ phiếu, và những cái bẫy chỉ hiện ra lúc đó.*

## 1. Một câu hay nghe

> "Dữ liệu chứng khoán miễn phí đầy trên mạng, tải về là chạy được model."

Vế đầu gần đúng. Vế sau thì không. Dữ liệu tải về chạy được, không báo lỗi gì, mà kết quả vẫn sai. Đó là loại sai khó thấy nhất.

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Bạn lấy danh sách cổ phiếu đang có trên HOSE hôm nay, rồi tính xem năm năm qua chúng lãi lỗ ra sao. Kết quả sẽ đẹp hơn, xấu hơn hay bằng sự thật?
    2. Quý 1 kết thúc ngày 31/3. Sáng 1/4, bạn có biết công ty lãi bao nhiêu trong quý 1 không?

## 2. Các nguồn dữ liệu

Có hai cách lấy dữ liệu: tải file bằng tay, hoặc cho code tự hỏi. Cách thứ hai dùng **API**.

Bạn quen `pd.read_sql("select ... where ma = 'FPT'", ket_noi)`: gửi một câu hỏi tới database, nhận về một bảng. API cũng vậy, chỉ khác là gửi câu hỏi tới một **địa chỉ web**, và kết quả là dữ liệu thô chứ không phải trang có hình và nút bấm. Nhiều thư viện Python đã gói sẵn bước này, nên bạn chỉ thấy một hàm trả về DataFrame.

| Cần gì | Lấy ở đâu | Lưu ý |
|---|---|---|
| Giá cổ phiếu Việt Nam | Trang của các công ty chứng khoán; thư viện `vnstock` | Bản cộng đồng của `vnstock` chỉ cho dùng cá nhân, học tập, nghiên cứu |
| Giá thế giới, bitcoin, vàng | Yahoo Finance qua thư viện `yfinance` | Không phải thư viện chính thức của Yahoo; dữ liệu Yahoo dành cho mục đích cá nhân |
| Giá trực tiếp trong phiên | API của công ty chứng khoán, ví dụ FastConnect của SSI | Cần có tài khoản và đăng ký. Việc để máy tự đặt lệnh thì xem mục 8 |
| Báo cáo tài chính, thông báo | Trang của sở giao dịch, của chính công ty | Phần lớn là file PDF |
| Lạm phát, GDP, lãi suất | Cục Thống kê, Ngân hàng Nhà nước | Số cũ có khi được sửa lại |

Dữ liệu giá của phần G lấy từ VNDIRECT. Repo không đăng lại các file đó (lý do ở mục 8), nhưng có sẵn script để bạn tự tải về máy.

Phần còn lại của bài là bốn cái bẫy hay gặp.

## 3. Bẫy thứ nhất: chỉ thấy người còn sống

*(Ví dụ giả định.)* Năm năm trước, một con phố có 10 quán cà phê. Nay còn 6 quán, lãi trung bình 20 triệu một tháng. Bạn đi hỏi 6 quán đó rồi kết luận "mở quán cà phê ở đây lãi 20 triệu". Bạn quên 4 quán đã đóng cửa, vì họ không còn ở đó để trả lời.

Cổ phiếu cũng vậy. Công ty làm ăn tệ có thể bị đưa khỏi sàn, nên biến mất khỏi danh sách hôm nay. Repo làm thử với số thật: lấy **mọi cổ phiếu có trên HOSE ngày 31/12/2021**, rồi theo dõi tới 24/12/2026.

| | Số mã | Thay đổi trung bình | Mã đứng giữa |
|---|---:|---:|---:|
| Còn trên HOSE | 356 | −14,3% | −29,8% |
| Đã rời HOSE | 48 | **−60,5%** | −80,9% |
| **Tất cả** | 404 | **−19,8%** | −35,0% |

*(Giá điều chỉnh, tính cả cổ tức. "Mã đứng giữa" là trung vị: xếp mọi mã theo thứ tự rồi lấy mã ở giữa.)*

Đổi ra tiền: chia đều 404 triệu vào 404 mã, mỗi mã 1 triệu, thì tới nay còn khoảng 324 triệu.

![Cổ phiếu đã rời HOSE giảm sâu hơn hẳn cổ phiếu còn trên sàn](../assets/g3-con-song.svg)

Rời HOSE không có nghĩa là mất trắng. 38 trong 48 mã chuyển sang UPCoM, một sàn có yêu cầu thấp hơn. Cũng có mã rời sàn mà giá vẫn cao hơn cuối 2021. Nhưng tính trung bình thì nhóm này tệ hơn hẳn.

Ai chỉ giữ những mã tới nay còn trên HOSE sẽ thấy −14,3%. Sự thật là −19,8%. Kết quả **đẹp hơn 5,5 điểm phần trăm**, mà code không hề báo lỗi. Đó là đáp án cho câu đoán thứ nhất.

Tên của lỗi này là **thiên lệch sống sót** (*survivorship bias*). Mức lệch thật có thể còn lớn hơn, vì 19 trong 48 mã không có giá tới ngày 24/12/2026. Repo phải dùng giá giao dịch cuối cùng của chúng, trong khi thực tế có thể không ai mua ở giá đó.

**Cách tránh:** với mỗi ngày trong quá khứ, dùng danh sách cổ phiếu **của đúng ngày đó**. Dân data trong ngành gọi là dữ liệu **đúng thời điểm** (*point-in-time*).

!!! note "Vì sao VN-Index vẫn tăng"
    Cùng giai đoạn này VN-Index tăng 4,9%, trong khi cổ phiếu đứng giữa mất 35%. Hai con số không mâu thuẫn. VN-Index tính theo quy mô, nên vài công ty lớn tăng mạnh là đủ kéo cả chỉ số. Trong 404 mã, chỉ có 122 mã tăng giá. [Bài B4](../b-cac-kenh/04-co-phieu.md), mục 6, nói kỹ về cách tính này.

## 4. Bẫy thứ hai: biết trước khi được công bố

Quý 1 kết thúc ngày 31/3, nhưng công ty cần thời gian để làm sổ sách. Quy định hiện hành (Thông tư 96/2020) cho thời hạn:

| Báo cáo của công ty có cổ phiếu trên sàn | Hạn công bố |
|---|---|
| Báo cáo tài chính quý | 20 ngày sau khi hết quý |
| Báo cáo quý của công ty mẹ, phải cộng cả số của các công ty con (báo cáo **hợp nhất**) | 30 ngày |
| Báo cáo năm đã **kiểm toán** (một công ty độc lập kiểm tra lại sổ sách) | không quá 90 ngày sau khi hết năm |

Và có công ty nộp trễ. Phân lân Văn Điển (mã VAF): quý 1/2026 kết thúc 31/3, sở giao dịch nhận báo cáo ngày **23/4**, và sau đó gửi công văn nhắc nhở vì chậm.

Vậy sáng 1/4 chưa nhà đầu tư nào biết con số quý 1. Đó là đáp án cho câu đoán thứ hai. Nhưng trong hầu hết file dữ liệu, dòng này được ghi là:

| ma | quy | loi_nhuan |
|---|---|---:|
| VAF | 2026-Q1 | ... |

Nhìn vào cột `quy`, người mới sẽ ghép lợi nhuận quý 1 vào giá từ ngày 1/4. Model học được rằng "công ty lãi lớn thì giá tháng 4 tăng", và trông rất giỏi. Thật ra nó đang đọc tờ báo của ba tuần sau.

**Cách tránh:** ghép theo **ngày công bố**, không ghép theo ngày kết thúc quý. Với mỗi ngày giao dịch, lấy báo cáo mới nhất **đã được công bố trước ngày đó**. *(Ví dụ giả định.)* Công ty công bố quý 4 ngày 25/1 (lãi 50 tỷ) và quý 1 ngày 23/4 (lãi 80 tỷ):

| Ngày giao dịch | Ghép theo cuối quý (sai) | Ghép theo ngày công bố (đúng) |
|---|---:|---:|
| 1/4 | 80 tỷ | 50 tỷ |
| 22/4 | 80 tỷ | 50 tỷ |
| 24/4 | 80 tỷ | 80 tỷ |

Trong pandas, phép ghép này là `pd.merge_asof`. Nó giống `merge`, nhưng thay vì tìm dòng có ngày bằng đúng, nó tìm dòng gần nhất **trong quá khứ**. Mục 12 có code.

## 5. Bẫy thứ ba: con số được sửa lại

Báo cáo quý 4 thường do công ty tự lập. Vài tháng sau, báo cáo năm được kiểm toán. Hai con số có thể khác nhau nhiều. Hai trường hợp của năm tài chính 2025. Theo báo chí, tháng 8/2026 cả hai công ty bị phạt vì công bố sai lệch chỉ tiêu lợi nhuận:

| Công ty | Lợi nhuận tự lập | Sau kiểm toán |
|---|---:|---:|
| Tập đoàn ST8 (mã ST8) | lãi hơn 90 triệu | lỗ hơn 8 tỷ |
| Tập đoàn NRC (mã NRC) | lãi hơn 35,5 tỷ | lãi gần 6,7 tỷ |

Nhiều nguồn dữ liệu ghi đè số cũ bằng số mới. Nếu tải bảng dữ liệu hôm nay, bạn thấy ST8 lỗ. Nhưng nhà đầu tư hồi đầu năm 2026 thấy ST8 có lãi, và mua bán theo thông tin đó.

**Cách tránh:** mỗi con số cần **hai cột ngày**: nó nói về kỳ nào, và nó được công bố ngày nào. Khi có bản sửa thì thêm dòng mới, đừng ghi đè.

## 6. Bẫy thứ tư: hai nguồn, hai con số

Giá đóng cửa đã điều chỉnh của VIC ngày 4/12/2025, tính bằng nghìn đồng:

| Nguồn | Giá |
|---|---:|
| VNDIRECT | 133,5 |
| Yahoo Finance | 134,7 |

Bài G2 đã tính: 267 chia đôi là **133,5**. Con số 134,7 của Yahoo trùng với giá của ngày hôm trước. Nhìn cả giai đoạn 2021 tới 2026, 1.489 ngày hai bên đều có số, thì có 117 ngày lệch nhau quá 0,2%. Yahoo còn có thêm 71 dòng rơi vào ngày Tết và ngày lễ, lúc sàn đóng cửa.

Ở 111 trong 117 ngày lệch đó, giá của Yahoo trùng với giá phiên trước của VNDIRECT, nên nhiều khả năng Yahoo đã chép lại số cũ. Repo không có nguồn thứ ba để chắc chắn cho từng ngày. Cũng đừng vội kết luận nguồn nào luôn tốt hơn, vì đây mới là một mã cổ phiếu.

**Cách tránh:** lấy hai nguồn, trừ nhau, xem tay những dòng lệch nhất.

## 7. Danh sách kiểm tra

Trước khi đưa bảng dữ liệu vào model, tự hỏi:

1. Danh sách cổ phiếu là của hôm nay, hay của từng ngày trong quá khứ?
2. Mã đã rời sàn có còn trong bảng không?
3. Giá đã điều chỉnh chưa? Tải ngày nào?
4. Mỗi con số tài chính có cột **ngày công bố** không?
5. Số này là bản đầu tiên hay bản đã sửa?
6. Có dòng nào rơi vào ngày sàn nghỉ không?
7. Đã so với một nguồn thứ hai chưa?

## 8. Pháp lý ở Việt Nam

*Tra ngày 25/12/2026.*

- **Miễn phí không có nghĩa là muốn làm gì cũng được.** Bản cộng đồng của `vnstock` ghi rõ chỉ dùng cho mục đích cá nhân, học tập, nghiên cứu, và không cấp quyền gì với dữ liệu của nguồn gốc. Tài liệu của `yfinance` cũng nhắc rằng dữ liệu Yahoo dành cho mục đích cá nhân. Muốn đem vào sản phẩm của công ty thì hỏi bên cung cấp trước.
- **Repo này cũng gặp đúng chuyện đó.** Giá cổ phiếu lấy từ VNDIRECT, trang của họ ghi bản quyền, và repo chưa tìm được điều khoản nào cho phép đăng lại. Vì vậy repo chỉ đăng script tải và các con số đã tính ra, không đăng bảng giá. Vài mốc lẻ, như VN-Index cuối mỗi năm, thì có ghi lại kèm nguồn báo chí.
- **Thời hạn công bố báo cáo** ở mục 4 theo Thông tư 96/2020. Bộ Tài chính đang lấy ý kiến cho một thông tư thay thế, nên các mốc này có thể đổi.
- **Để máy tự đặt lệnh:** theo báo chí, tháng 9/2023 Ủy ban Chứng khoán Nhà nước yêu cầu các công ty chứng khoán dừng việc đặt lệnh tự động bằng robot, và nhà đầu tư cá nhân cũng chưa được phép dùng. Repo này chưa thấy văn bản nào thay đổi điều đó, xem [bài G13](13-khop-lenh.md). Bài này chỉ nói về dữ liệu để học.

## 9. Liên hệ với data science

- **Thiên lệch sống sót** có ở mọi bảng khách hàng. "Khách dùng trên hai năm chi tiêu nhiều gấp ba" có thể chỉ vì người chi tiêu ít đã bỏ đi từ lâu.
- **Ngày xảy ra khác ngày ghi nhận.** Khách trả hàng hôm nay, nhưng đơn là của tháng trước. Muốn biết "tháng trước nhìn thấy gì", phải có cả hai cột ngày.
- **Rò rỉ dữ liệu** (*data leakage*) là tên chung cho cả bẫy thứ nhất, thứ hai và thứ ba: thông tin của tương lai lọt vào lúc train. Dấu hiệu quen thuộc là kết quả đẹp tới mức khó tin.

## 10. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Dùng danh sách cổ phiếu của ngày xưa, không dùng danh sách của hôm nay.
    2. Ghép báo cáo tài chính theo ngày công bố, không theo ngày hết quý.
    3. Dữ liệu sai thường không báo lỗi. Nó chỉ làm kết quả đẹp lên.

**Một câu để góp chuyện:** "Cổ phiếu trên HOSE cuối năm 2021, tới giờ mã đứng giữa mất khoảng 35%. Nhìn mỗi VN-Index thì không thấy điều đó."

## 11. Tự kiểm tra

**Câu 1.** Một quỹ quảng cáo: "Các quỹ của công ty lãi trung bình 12% một năm trong mười năm qua." Hỏi lại câu gì?

??? proof "Đáp án"
    "Có tính cả những quỹ đã đóng cửa không?" Công ty quản lý quỹ thường đóng hoặc sáp nhập quỹ kém. Chỉ tính quỹ còn hoạt động thì trung bình tự đẹp lên, giống bảng ở mục 3.

**Câu 2.** Công ty kết thúc quý 2 ngày 30/6, công bố báo cáo ngày 28/7. Ngày 15/7, model được dùng lợi nhuận của quý nào?

??? proof "Đáp án"
    Quý 1. Ngày 15/7 báo cáo quý 2 chưa ra. Từ ngày 29/7 mới dùng số quý 2, tức là lùi một ngày so với ngày công bố, vì không chắc báo cáo ra trước hay sau giờ giao dịch.

**Câu 3.** Bạn train model trên 356 mã đang còn trên HOSE, dữ liệu từ 2021. Model khuyên "mua cổ phiếu vừa giảm sâu, chúng sẽ hồi lại". Nghi ngờ điều gì?

??? proof "Đáp án"
    Những mã giảm sâu rồi **không** hồi lại có thể đã rời sàn, nên không nằm trong 356 mã này. Dữ liệu chỉ giữ lại những lần giảm sâu có kết cục đỡ tệ. Phải thêm 48 mã đã rời sàn rồi thử lại.

## 12. Phần thêm cho ai muốn chạy code

Chạy từ thư mục gốc của repo. Lần đầu cần tải dữ liệu về máy bằng `uv run python scripts/tai_du_lieu.py`, mất khoảng một phút.

```python
import pandas as pd

# Bẫy thứ nhất, với số thật
bang = pd.read_csv("du-lieu/tai-ve/hose-cuoi-2021.csv")
bang["thay_doi"] = bang["gia_dieu_chinh_cuoi"] / bang["gia_dieu_chinh_2021"] - 1
con = (bang["san_cuoi"] == "HOSE") & (bang["ngay_cuoi"] == "2026-12-24")
print("chỉ mã còn trên HOSE:", f"{bang.loc[con, 'thay_doi'].mean():+.1%}")
print("mọi mã của năm 2021: ", f"{bang['thay_doi'].mean():+.1%}")

# Bẫy thứ hai, ví dụ giả định ở mục 4
gia = pd.DataFrame({"ngay": pd.to_datetime(["2026-04-01", "2026-04-22", "2026-04-24"])})
bao_cao = pd.DataFrame(
    {
        "cong_bo": pd.to_datetime(["2026-01-25", "2026-04-23"]),
        "lai_ty_dong": [50, 80],
    }
)
print(pd.merge_asof(gia, bao_cao, left_on="ngay", right_on="cong_bo", allow_exact_matches=False))
```

`allow_exact_matches=False` nghĩa là báo cáo ra ngày nào thì từ ngày hôm sau mới được dùng.

---

Tiếp theo: [Bài G4. Dự báo giá](04-du-bao-gia.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
