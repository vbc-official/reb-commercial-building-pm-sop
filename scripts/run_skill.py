#!/usr/bin/env python3
"""Python runner and input validator for reb-commercial-building-pm-sop."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "330",
  "slug": "reb-commercial-building-pm-sop",
  "title": "Quy trình quản lý vận hành tòa nhà văn phòng và chung cư thương mại",
  "description": "Thiết lập bộ quy trình chuẩn (SOP) quản lý vận hành tòa nhà văn phòng hạng A/B/C và chung cư thương mại bao gồm kỹ thuật MEP, an ninh, vệ sinh, PCCC, chăm sóc khách thuê và quản lý ngân sách phí dịch vụ.",
  "category": "Bất động sản, Xây dựng & Đấu thầu",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông số kỹ thuật tòa nhà",
      "detail": "Tổng diện tích sàn (GFA), diện tích cho thuê (NLA), số tầng hầm/nổi, số lượng thang máy, hệ thống chiller, PCCC và trạm biến áp."
    },
    {
      "field": "Mô hình sở hữu và khách thuê",
      "detail": "Chung cư thương mại, tòa nhà văn phòng đơn chủ hay phức hợp; tỷ lệ lấp đầy hiện tại và danh sách khách thuê trọng yếu."
    },
    {
      "field": "Cơ cấu nhân sự và nhà thầu dịch vụ",
      "detail": "Đội ngũ Ban quản lý (PM, kỹ thuật, lễ tân) và các gói thầu thuê ngoài (bảo vệ, vệ sinh, diệt côn trùng, bảo trì thang máy)."
    },
    {
      "field": "Ngân sách vận hành và mức phí quản lý",
      "detail": "Đơn giá phí dịch vụ/m2/tháng, dự toán chi phí điện nước khu vực chung, bảo trì định kỳ và quỹ bảo trì (nếu là chung cư)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Tiếp nhận bàn giao hồ sơ hoàn công và kiểm định hệ thống kỹ thuật",
      "actions": [
        "Rà soát toàn bộ hồ sơ hoàn công hệ thống MEP, PCCC, thang máy, quy trình vận hành O&M từ chủ đầu tư/nhà thầu.",
        "Lập danh mục tài sản kỹ thuật (Asset Register) và kiểm tra hiệu lực tem kiểm định an toàn của các thiết bị có yêu cầu nghiêm ngặt."
      ]
    },
    {
      "stepTitle": "Thiết lập lịch bảo trì phòng ngừa (PPM) và nhật ký vận hành ca",
      "actions": [
        "Xây dựng lịch kiểm tra hàng ngày/tuần/tháng/quý cho hệ thống HVAC, bơm nước, máy phát điện, tủ điện trung thế và hệ thống báo cháy tự động.",
        "Áp dụng phiếu kiểm tra (Checklist) theo ca trực kỹ thuật và quy trình xử lý sự cố khẩn cấp (mất điện, ngập hầm, kẹt thang máy, báo cháy giả)."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa quy trình an ninh, vệ sinh, kiểm soát ra vào và PCCC",
      "actions": [
        "Ban hành Nội quy tòa nhà, quy trình đăng ký khách ra vào, vận chuyển hàng hóa, thi công nội thất (Fit-out) và cấp thẻ từ.",
        "Tổ chức diễn tập PCCC và cứu nạn cứu hộ định kỳ theo quy định, kiểm tra lối thoát nạn và áp suất buồng thang."
      ]
    },
    {
      "stepTitle": "Quản lý thu chi phí dịch vụ và minh bạch ngân sách (OPEX)",
      "actions": [
        "Phát hành thông báo phí quản lý, điện điều hòa ngoài giờ, phí gửi xe hàng tháng đúng kỳ và theo dõi công nợ khách thuê.",
        "Báo cáo quyết toán thu chi quỹ vận hành hàng tháng/quý; với chung cư, tách bạch hoàn toàn tài khoản Quỹ vận hành và Quỹ bảo trì 2%."
      ]
    },
    {
      "stepTitle": "Đo lường chất lượng dịch vụ (SLA) và khảo sát hài lòng khách thuê",
      "actions": [
        "Đặt chỉ số SLA cho thời gian phản hồi yêu cầu sửa chữa (ví dụ <= 15 phút với sự cố khẩn, <= 24h với sửa chữa thông thường).",
        "Đánh giá KPI nhà thầu vệ sinh, bảo vệ hàng tháng và thực hiện khảo sát CSAT khách thuê định kỳ 6 tháng/lần."
      ]
    }
  ],
  "rules": [
    "Tỷ lệ hiệu quả diện tích cho thuê (Efficiency Ratio) = NLA / GFA (tòa nhà văn phòng chuẩn thường đạt 75%-82%).",
    "Công thức phân bổ chi phí chung (CAM): Chi phí mỗi khách thuê = (Diện tích thuê của khách / Tổng NLA) x Tổng chi phí vận hành khu vực chung.",
    "Quỹ bảo trì chung cư (2% giá trị căn hộ/phần diện tích giữ lại) chỉ được chi cho bảo trì phần sở hữu chung theo kế hoạch được Hội nghị nhà chung cư thông qua."
  ],
  "pitfalls": [
    "Không tách bạch chi phí điện nước khu vực chung và khu vực cho thuê dẫn đến tranh chấp quyết toán phí dịch vụ cuối năm với khách thuê.",
    "Chậm bảo trì phòng ngừa hệ thống chiller hoặc thang máy để tiết kiệm ngắn hạn, gây hỏng hóc lớn và gián đoạn hoạt động tòa nhà.",
    "Thiếu quy trình kiểm soát nhà thầu thi công nội thất của khách thuê làm kích hoạt báo cháy giả hoặc hư hại hạ tầng chung."
  ],
  "checklist": [
    "Bộ Sổ tay quy trình vận hành tòa nhà (Building Operations SOP Manual).",
    "Kế hoạch bảo trì phòng ngừa năm (Annual PPM Schedule) cho hệ thống MEP & PCCC.",
    "Mẫu Hợp đồng dịch vụ thuê ngoài kèm bảng SLA và KPI nghiệm thu hàng tháng.",
    "Bảng dự toán ngân sách vận hành năm (Annual OPEX Budget) và mẫu báo cáo thu chi."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
