# Kiểm soát chất lượng nhà thầu phụ và đơn vị gia công bên ngoài

> **Nhóm chuyên môn:** Sản xuất, Chất lượng, ISO & An toàn | **Kho độc lập:** `vbc-official/mfg-subcontractor-outsource-qa` | **Giấy phép:** MIT

Thiết lập quy trình đánh giá năng lực, ký Thỏa thuận chất lượng (Quality Agreement), kiểm soát quy trình gia công ngoài (Outsource/Subcontractor) và chấm điểm hiệu suất định kỳ để ngăn ngừa rủi ro từ chuỗi cung ứng.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Kiểm soát chất lượng nhà thầu phụ và đơn vị gia công bên ngoài** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Nhà máy thuê bên thứ ba gia công một số công đoạn (như xi mạ, sơn tĩnh điện, nhiệt luyện, thêu/in, đóng gói) hoặc sản xuất OEM toàn phần.
- Chất lượng hàng gia công ngoài không ổn định, trễ tiến độ hoặc nhà thầu phụ tự ý thay đổi quy trình/nguyên liệu mà không báo trước.
- Cần chuẩn bị hồ sơ kiểm soát quá trình thuê ngoài theo điều khoản 8.4 của tiêu chuẩn ISO 9001:2015.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `mfg-subcontractor-outsource-qa` để thực hiện: Kiểm soát chất lượng nhà thầu phụ và đơn vị gia công bên ngoài."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Kiểm soát chất lượng nhà thầu phụ và đơn vị gia công bên ngoài."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Kiểm soát chất lượng nhà thầu phụ và đơn vị gia công bên ngoài."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Tiêu chuẩn ISO 9001:2015 điều khoản 8.4 (Kiểm soát các quá trình, sản phẩm và dịch vụ do bên ngoài cung cấp).
- Nguyên tắc quản lý nhà cung cấp (SQM - Supplier Quality Management) và kiểm soát thay đổi PCN (Process Change Notification).
- Các quy định về hợp đồng gia công và trách nhiệm bảo hành, bồi thường thiệt hại do lỗi chất lượng.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Danh mục công đoạn thuê ngoài** | Tên công đoạn gia công, mức độ ảnh hưởng đến chất lượng/an toàn sản phẩm cuối cùng và sản lượng giao dịch. |
| **Tiêu chuẩn kỹ thuật và mẫu chuẩn** | Bản vẽ, dung sai, độ dày lớp mạ/sơn, mẫu màu (Golden Sample) và phương pháp kiểm tra nghiệm thu. |
| **Hồ sơ pháp lý và năng lực nhà thầu** | Giấy phép kinh doanh, chứng nhận ISO/môi trường (nếu là ngành gây ô nhiễm như xi mạ, nhuộm), năng lực máy móc. |
| **Lịch sử chất lượng và giao hàng** | Dữ liệu tỷ lệ lỗi (PPM/Defect Rate) và tỷ lệ giao hàng đúng hạn (OTD) của nhà thầu trong các kỳ trước. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Danh mục công đoạn thuê ngoài": "<Tên công đoạn gia công, mức độ ảnh hưởng đến chấ>",
  "Tiêu chuẩn kỹ thuật và mẫu chuẩn": "<Bản vẽ, dung sai, độ dày lớp mạ/sơn, mẫu màu (Go>",
  "Hồ sơ pháp lý và năng lực nhà thầu": "<Giấy phép kinh doanh, chứng nhận ISO/môi trường >",
  "Lịch sử chất lượng và giao hàng": "<Dữ liệu tỷ lệ lỗi (PPM/Defect Rate) và tỷ lệ gia>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Phân loại rủi ro và Đánh giá năng lực nhà thầu phụ trước khi chọn (Pre-qualification)
  - Phân loại nhà thầu phụ theo mức độ rủi ro (Cao/Trung bình/Thấp) dựa trên tính chất công đoạn gia công.
  - Thực hiện đánh giá tại xưởng (On-site Audit) đối với nhà thầu trọng yếu về: hệ thống QC, máy móc, kiểm soát hóa chất/môi trường, lưu kho và truy xuất lô.

### Bước 2: Ký Thỏa thuận chất lượng (Quality Agreement) và bàn giao tiêu chuẩn
  - Ban hành Thỏa thuận chất lượng quy định rõ: tiêu chuẩn AQL nghiệm thu, quy trình xử lý hàng lỗi (NCR/8D), trách nhiệm bồi thường chi phí lọc/sửa hàng.
  - Bắt buộc điều khoản Thông báo thay đổi quy trình (PCN): nhà thầu không được tự ý chuyển xưởng, đổi hóa chất hoặc đổi thầu phụ cấp 2 khi chưa có văn bản đồng ý.

### Bước 3: Kiểm soát mẫu đầu lô (FAI) và giám sát công đoạn gia công ngoài
  - Yêu cầu nhà thầu gửi mẫu đầu lô (First Article) và báo cáo kiểm tra chất lượng (OQC Report / Test Report) kèm theo mỗi chuyến hàng giao về.
  - Với các công đoạn đặc biệt (như nhiệt luyện, xi mạ, hàn) không thể kiểm tra hết bằng mắt, cử nhân viên SQE đi kiểm tra đột xuất tại xưởng gia công.

### Bước 4: Kiểm tra IQC khi nhận hàng gia công về và phát hành SCAR
  - Kiểm tra đối chiếu số lượng cấp đi - nhận về (cân đối phôi & phế phẩm) và kiểm tra chất lượng theo AQL đã cam kết.
  - Khi phát hiện lỗi vượt ngưỡng, phát hành Yêu cầu hành động khắc phục cho NCC (SCAR - Supplier Corrective Action Request) yêu cầu phản hồi 8D.

### Bước 5: Đánh giá xếp hạng nhà thầu định kỳ (Supplier Scorecard)
  - Chấm điểm hàng quý/hàng năm theo 4 tiêu chí trọng số: Chất lượng (Quality %), Giao hàng đúng hạn (OTD %), Giá cả/Hợp tác và Tuân thủ An toàn/Môi trường.
  - Phân hạng A/B/C/D để thưởng tăng đơn hàng cho hạng A và có kế hoạch cải thiện hoặc thay thế đối với hạng C/D.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Công thức chấm điểm Nhà thầu (100 điểm): Chất lượng (40%) + Giao hàng đúng hạn OTD (30%) + Giá cả & Dịch vụ (20%) + Tuân thủ HSE/Hệ thống (10%).
- Tỷ lệ giao hàng đúng hạn (OTD %) = (Số lần giao đúng hạn & đủ lượng / Tổng số đơn hàng giao) x 100%.
- Nguyên tắc kiểm soát phôi: Mọi phế phẩm phát sinh tại nhà thầu phụ phải được trả lại hoặc có biên bản xác nhận để đối chiếu định mức hao hụt gia công.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Giao phôi cho nhà thầu phụ nhưng không có Thỏa thuận chất lượng rõ ràng, đến khi hàng hỏng toàn lô thì đùn đẩy trách nhiệm giữa lỗi phôi và lỗi gia công.
- [!] Nhà thầu phụ quá tải tự ý mang hàng sang một xưởng nhỏ khác gia công lại (Sub-subcontracting) làm mất kiểm soát chất lượng.
- [!] Chỉ kiểm tra ngoại quan mà bỏ qua kiểm tra tính năng ẩn (như độ bám dính sơn, test phun muối chống gỉ, độ cứng sau nhiệt luyện).

### Checklist đầu ra bắt buộc
- [ ] Checklist đánh giá năng lực nhà thầu phụ tại hiện trường (Subcontractor Audit Checklist).
- [ ] Mẫu Thỏa thuận chất lượng (Quality Agreement) kèm điều khoản PCN và trách nhiệm bồi thường.
- [ ] Biểu mẫu Yêu cầu khắc phục nhà cung cấp (SCAR) và Theo dõi giao nhận phôi - phế phẩm gia công.
- [ ] Bảng chấm điểm hiệu suất nhà thầu định kỳ (Supplier Scorecard) theo quý/năm.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/mfg-subcontractor-outsource-qa.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\mfg-subcontractor-outsource-qa` (Windows) hoặc `~/.gemini/config/plugins/mfg-subcontractor-outsource-qa` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/mfg-subcontractor-outsource-qa/` vào `.agents/skills/mfg-subcontractor-outsource-qa` hoặc `.claude/skills/mfg-subcontractor-outsource-qa`.

### Cấu trúc tệp trong Repository
```text
mfg-subcontractor-outsource-qa/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/mfg-subcontractor-outsource-qa/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
