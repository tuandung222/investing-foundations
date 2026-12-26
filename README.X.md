# Đầu tư cho data scientist

Bài giảng tiếng Việt về cổ phiếu, trái phiếu, vàng, bitcoin và các kênh đầu tư khác, viết cho người làm data chưa từng đầu tư. Có một phần riêng về những bài toán mà ngành này mở ra cho data scientist.

- **Bắt đầu từ một câu hay nghe ở công ty**, tính bằng tiền, rồi mới tới thuật ngữ.
- **Chỉ cần cộng trừ nhân chia.** Code nằm ở cuối bài, không chạy cũng hiểu được.
- **Nói rõ kênh nào hợp pháp ở Việt Nam** và loại đơn vị nào được cấp phép, kèm ngày tra và nguồn.
- **Số liệu thị trường có ngày và nguồn**, và có test tính lại các con số trong bài.

Repo này làm ra chủ yếu để **tự học**.

> **Ghi chú về tên và ví dụ.** Nhân vật trong ví dụ (A, B, C...), số tiền và tình huống của họ là giả định, chọn ngẫu nhiên, không nói về ai ngoài đời. Công ty, vụ việc có tên thật thì lấy từ báo chí và văn bản có ghi nguồn, nhắc tới để học, không nhằm công kích ai.

> **Đây là gì, và không phải là gì.** Đây là ghi chép tự học của một cá nhân, miễn phí, không có quảng cáo, link giới thiệu hay nhóm thu phí. Nội dung **không phải tư vấn đầu tư chứng khoán** và không khuyến nghị mua, bán hay nắm giữ bất kỳ tài sản nào. Tên công ty, sàn, sản phẩm chỉ để minh họa. Repo không quảng bá và không hướng dẫn sử dụng sàn tài sản mã hóa hay ngoại hối nào. Số liệu có ghi nguồn và ngày, nhưng có thể sai hoặc đã cũ. Phần pháp lý là cách hiểu của người viết, không thay cho luật sư.

**Đọc trên web:** https://tuandung222.github.io/investing-foundations/

## Nội dung

Lộ trình có 61 bài và 3 phụ lục, tất cả đã viết xong. Danh sách đầy đủ ở [mục lục](docs/muc-luc.md).

Chưa biết gì thì đi **đường nhanh 10 bài**, đủ để nghe hiểu phần lớn câu chuyện đầu tư ở công ty. Bắt đầu từ [bài 0](docs/index.md), cuối mỗi bài có đường dẫn sang bài kế tiếp.

| Phần | Số bài | Học được gì |
|---|---:|---|
| [Bài 0](docs/index.md) | 1 | Chuyện 100 triệu của năm 2026, và bốn câu hỏi cho mọi kênh đầu tư |
| [A. Nền tảng](docs/a-nen-tang/01-lam-phat.md) | 6 | Lạm phát, lãi kép, giá trị hiện tại, rủi ro, đa dạng hóa, việc nên làm trước khi đầu tư |
| [B. Các kênh đầu tư](docs/b-cac-kenh/01-tiet-kiem.md) | 14 | Tiết kiệm, trái phiếu, cổ phiếu, quỹ, vàng, bất động sản, ngoại tệ, crypto, phái sinh, bảo hiểm |
| [C. Thị trường vận hành](docs/c-thi-truong/01-mua-mot-co-phieu.md) | 7 | Sổ lệnh, khối ngoại, cổ tức, margin, lãi suất và Fed, nâng hạng, khóa và ví |
| [D. Đắt hay rẻ](docs/d-dat-hay-re/01-bao-cao-tai-chinh.md) | 6 | Báo cáo tài chính, P/E, định giá, phân tích kỹ thuật, chỉ số và factor |
| [E. Con người và những cái bẫy](docs/e-con-nguoi/01-tam-ly.md) | 4 | Tâm lý, nhận diện lừa đảo, những cú sập, kênh trái phép và án tù |
| [F. Theo kịp tin tức](docs/f-theo-kip/01-tu-dien.md) | 3 | Từ điển, cách đọc bản tin, thói quen 15 phút |
| [G. Bài toán cho data scientist](docs/g-bai-toan/01-ban-do.md) | 15 | Dữ liệu giá, dự báo, backtest, danh mục, rủi ro, tín dụng, gian lận, NLP, nghề |
| [H. Dự án thực hành](docs/h-du-an/01-danh-muc-ao.md) | 5 | Danh mục giả lập, dashboard, backtest, chấm điểm tín dụng, hỏi đáp trên báo cáo |
| [Phụ lục](docs/phu-luc/01-cong-thuc.md) | 3 | Công thức, thuế và phí, nguồn học thêm |

Hai trang nên biết từ đầu: [kênh nào hợp pháp ở Việt Nam](docs/phap-ly.md) và [nguồn số liệu](docs/nguon-so-lieu.md).

## Đọc trên máy

Cần Python 3.11 đến 3.13 và [`uv`](https://docs.astral.sh/uv/).

```bash
uv sync
```

```bash
uv run mkdocs serve
```

Rồi mở http://127.0.0.1:8000. Kiểm tra số liệu và code trong bài:

```bash
uv run pytest
```

Một số bài cần bảng giá dài của VNDIRECT, Yahoo Finance và Coinbase. Repo không đăng lại các bảng đó, chỉ giữ vài mốc giá lẻ và hình vẽ có ghi nguồn. Bạn tải về máy một lần, mất vài phút, và chỉ dùng cho việc học của mình. Chưa tải thì các test cần nó được bỏ qua.

```bash
uv run python scripts/tai_du_lieu.py
```

Lệnh trên bỏ qua phần của Yahoo Finance, vì trang đó ghi là không muốn chương trình tự động truy cập. Đọc điều khoản của họ rồi mà vẫn muốn tải thì thêm `--yahoo` ở cuối.

Mỗi phần có một file in lại các con số trong bài, nằm ở thư mục `scripts`: `tinh_phan_a.py` tới `tinh_phan_g.py` (phần F không có), và `thi_nghiem.py` cho bài G2 tới G6. Ví dụ:

```bash
uv run python scripts/tinh_phan_a.py
```

Code của năm dự án phần H nằm ở thư mục `du-an`, chạy được ngay mà không cần tải gì thêm. Ví dụ:

```bash
uv run python du-an/h1_danh_muc_ao.py
```

## Báo lỗi

Thấy chỗ sai, hoặc muốn yêu cầu gỡ một nội dung: viết ở [mục Issues](https://github.com/tuandung222/investing-foundations/issues), ghi tên bài và câu cần xem lại. Ai cũng đọc được mục này, nên đừng ghi thông tin riêng tư.

## Giấy phép

[CC BY 4.0](LICENSE), chỉ áp dụng cho phần chữ, code và hình do repo này tự làm. Giấy phép không áp dụng cho dữ liệu của bên thứ ba, đoạn trích dẫn, tên và nhãn hiệu của các tổ chức. Trong `du-lieu`, bộ dữ liệu thẻ tín dụng là của UCI Machine Learning Repository, lạm phát là của World Bank, đều theo CC BY 4.0. Cách ghi nguồn nằm ở trang [nguồn số liệu](docs/nguon-so-lieu.md).
