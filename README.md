# Quy trình quản lý vận hành tòa nhà văn phòng và chung cư thương mại

> **Nhóm chuyên môn:** Bất động sản, Xây dựng & Đấu thầu | **Kho độc lập:** `vbc-official/reb-commercial-building-pm-sop` | **Giấy phép:** MIT

Thiết lập bộ quy trình chuẩn (SOP) quản lý vận hành tòa nhà văn phòng hạng A/B/C và chung cư thương mại bao gồm kỹ thuật MEP, an ninh, vệ sinh, PCCC, chăm sóc khách thuê và quản lý ngân sách phí dịch vụ.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Quy trình quản lý vận hành tòa nhà văn phòng và chung cư thương mại** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi ban quản lý tòa nhà mới tiếp nhận bàn giao công trình từ chủ đầu tư để đưa vào vận hành.
- Khi chuẩn hóa quy trình bảo trì phòng ngừa (PPM), ứng phó sự cố PCCC và kiểm soát chi phí vận hành (OPEX).
- Khi chuẩn bị tổ chức Hội nghị nhà chung cư hoặc báo cáo minh bạch quỹ vận hành, quỹ bảo trì 2%.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `reb-commercial-building-pm-sop` để thực hiện: Quy trình quản lý vận hành tòa nhà văn phòng và chung cư thương mại."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Quy trình quản lý vận hành tòa nhà văn phòng và chung cư thương mại."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Quy trình quản lý vận hành tòa nhà văn phòng và chung cư thương mại."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Nhà ở 2023 và Quy chế quản lý, sử dụng nhà chung cư (Thông tư 05/2024/TT-BXD).
- Luật Phòng cháy chữa cháy và cứu nạn cứu hộ, Nghị định hướng dẫn và TCVN về an toàn tòa nhà.
- Tiêu chuẩn quản lý vận hành bất động sản thương mại quốc tế (BOMA / IFMA) và quy định kiểm định an toàn thiết bị (thang máy, máy phát điện).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông số kỹ thuật tòa nhà** | Tổng diện tích sàn (GFA), diện tích cho thuê (NLA), số tầng hầm/nổi, số lượng thang máy, hệ thống chiller, PCCC và trạm biến áp. |
| **Mô hình sở hữu và khách thuê** | Chung cư thương mại, tòa nhà văn phòng đơn chủ hay phức hợp; tỷ lệ lấp đầy hiện tại và danh sách khách thuê trọng yếu. |
| **Cơ cấu nhân sự và nhà thầu dịch vụ** | Đội ngũ Ban quản lý (PM, kỹ thuật, lễ tân) và các gói thầu thuê ngoài (bảo vệ, vệ sinh, diệt côn trùng, bảo trì thang máy). |
| **Ngân sách vận hành và mức phí quản lý** | Đơn giá phí dịch vụ/m2/tháng, dự toán chi phí điện nước khu vực chung, bảo trì định kỳ và quỹ bảo trì (nếu là chung cư). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông số kỹ thuật tòa nhà": "<Tổng diện tích sàn (GFA), diện tích cho thuê (NL>",
  "Mô hình sở hữu và khách thuê": "<Chung cư thương mại, tòa nhà văn phòng đơn chủ h>",
  "Cơ cấu nhân sự và nhà thầu dịch vụ": "<Đội ngũ Ban quản lý (PM, kỹ thuật, lễ tân) và cá>",
  "Ngân sách vận hành và mức phí quản lý": "<Đơn giá phí dịch vụ/m2/tháng, dự toán chi phí đi>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Tiếp nhận bàn giao hồ sơ hoàn công và kiểm định hệ thống kỹ thuật
  - Rà soát toàn bộ hồ sơ hoàn công hệ thống MEP, PCCC, thang máy, quy trình vận hành O&M từ chủ đầu tư/nhà thầu.
  - Lập danh mục tài sản kỹ thuật (Asset Register) và kiểm tra hiệu lực tem kiểm định an toàn của các thiết bị có yêu cầu nghiêm ngặt.

### Bước 2: Thiết lập lịch bảo trì phòng ngừa (PPM) và nhật ký vận hành ca
  - Xây dựng lịch kiểm tra hàng ngày/tuần/tháng/quý cho hệ thống HVAC, bơm nước, máy phát điện, tủ điện trung thế và hệ thống báo cháy tự động.
  - Áp dụng phiếu kiểm tra (Checklist) theo ca trực kỹ thuật và quy trình xử lý sự cố khẩn cấp (mất điện, ngập hầm, kẹt thang máy, báo cháy giả).

### Bước 3: Chuẩn hóa quy trình an ninh, vệ sinh, kiểm soát ra vào và PCCC
  - Ban hành Nội quy tòa nhà, quy trình đăng ký khách ra vào, vận chuyển hàng hóa, thi công nội thất (Fit-out) và cấp thẻ từ.
  - Tổ chức diễn tập PCCC và cứu nạn cứu hộ định kỳ theo quy định, kiểm tra lối thoát nạn và áp suất buồng thang.

### Bước 4: Quản lý thu chi phí dịch vụ và minh bạch ngân sách (OPEX)
  - Phát hành thông báo phí quản lý, điện điều hòa ngoài giờ, phí gửi xe hàng tháng đúng kỳ và theo dõi công nợ khách thuê.
  - Báo cáo quyết toán thu chi quỹ vận hành hàng tháng/quý; với chung cư, tách bạch hoàn toàn tài khoản Quỹ vận hành và Quỹ bảo trì 2%.

### Bước 5: Đo lường chất lượng dịch vụ (SLA) và khảo sát hài lòng khách thuê
  - Đặt chỉ số SLA cho thời gian phản hồi yêu cầu sửa chữa (ví dụ <= 15 phút với sự cố khẩn, <= 24h với sửa chữa thông thường).
  - Đánh giá KPI nhà thầu vệ sinh, bảo vệ hàng tháng và thực hiện khảo sát CSAT khách thuê định kỳ 6 tháng/lần.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Tỷ lệ hiệu quả diện tích cho thuê (Efficiency Ratio) = NLA / GFA (tòa nhà văn phòng chuẩn thường đạt 75%-82%).
- Công thức phân bổ chi phí chung (CAM): Chi phí mỗi khách thuê = (Diện tích thuê của khách / Tổng NLA) x Tổng chi phí vận hành khu vực chung.
- Quỹ bảo trì chung cư (2% giá trị căn hộ/phần diện tích giữ lại) chỉ được chi cho bảo trì phần sở hữu chung theo kế hoạch được Hội nghị nhà chung cư thông qua.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Không tách bạch chi phí điện nước khu vực chung và khu vực cho thuê dẫn đến tranh chấp quyết toán phí dịch vụ cuối năm với khách thuê.
- [!] Chậm bảo trì phòng ngừa hệ thống chiller hoặc thang máy để tiết kiệm ngắn hạn, gây hỏng hóc lớn và gián đoạn hoạt động tòa nhà.
- [!] Thiếu quy trình kiểm soát nhà thầu thi công nội thất của khách thuê làm kích hoạt báo cháy giả hoặc hư hại hạ tầng chung.

### Checklist đầu ra bắt buộc
- [ ] Bộ Sổ tay quy trình vận hành tòa nhà (Building Operations SOP Manual).
- [ ] Kế hoạch bảo trì phòng ngừa năm (Annual PPM Schedule) cho hệ thống MEP & PCCC.
- [ ] Mẫu Hợp đồng dịch vụ thuê ngoài kèm bảng SLA và KPI nghiệm thu hàng tháng.
- [ ] Bảng dự toán ngân sách vận hành năm (Annual OPEX Budget) và mẫu báo cáo thu chi.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/reb-commercial-building-pm-sop.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\reb-commercial-building-pm-sop` (Windows) hoặc `~/.gemini/config/plugins/reb-commercial-building-pm-sop` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/reb-commercial-building-pm-sop/` vào `.agents/skills/reb-commercial-building-pm-sop` hoặc `.claude/skills/reb-commercial-building-pm-sop`.

### Cấu trúc tệp trong Repository
```text
reb-commercial-building-pm-sop/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/reb-commercial-building-pm-sop/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
