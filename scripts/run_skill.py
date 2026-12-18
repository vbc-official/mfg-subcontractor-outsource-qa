#!/usr/bin/env python3
"""Python runner and input validator for mfg-subcontractor-outsource-qa."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "291",
  "slug": "mfg-subcontractor-outsource-qa",
  "title": "Kiểm soát chất lượng nhà thầu phụ và đơn vị gia công bên ngoài",
  "description": "Thiết lập quy trình đánh giá năng lực, ký Thỏa thuận chất lượng (Quality Agreement), kiểm soát quy trình gia công ngoài (Outsource/Subcontractor) và chấm điểm hiệu suất định kỳ để ngăn ngừa rủi ro từ chuỗi cung ứng.",
  "category": "Sản xuất, Chất lượng, ISO & An toàn",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Danh mục công đoạn thuê ngoài",
      "detail": "Tên công đoạn gia công, mức độ ảnh hưởng đến chất lượng/an toàn sản phẩm cuối cùng và sản lượng giao dịch."
    },
    {
      "field": "Tiêu chuẩn kỹ thuật và mẫu chuẩn",
      "detail": "Bản vẽ, dung sai, độ dày lớp mạ/sơn, mẫu màu (Golden Sample) và phương pháp kiểm tra nghiệm thu."
    },
    {
      "field": "Hồ sơ pháp lý và năng lực nhà thầu",
      "detail": "Giấy phép kinh doanh, chứng nhận ISO/môi trường (nếu là ngành gây ô nhiễm như xi mạ, nhuộm), năng lực máy móc."
    },
    {
      "field": "Lịch sử chất lượng và giao hàng",
      "detail": "Dữ liệu tỷ lệ lỗi (PPM/Defect Rate) và tỷ lệ giao hàng đúng hạn (OTD) của nhà thầu trong các kỳ trước."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân loại rủi ro và Đánh giá năng lực nhà thầu phụ trước khi chọn (Pre-qualification)",
      "actions": [
        "Phân loại nhà thầu phụ theo mức độ rủi ro (Cao/Trung bình/Thấp) dựa trên tính chất công đoạn gia công.",
        "Thực hiện đánh giá tại xưởng (On-site Audit) đối với nhà thầu trọng yếu về: hệ thống QC, máy móc, kiểm soát hóa chất/môi trường, lưu kho và truy xuất lô."
      ]
    },
    {
      "stepTitle": "Ký Thỏa thuận chất lượng (Quality Agreement) và bàn giao tiêu chuẩn",
      "actions": [
        "Ban hành Thỏa thuận chất lượng quy định rõ: tiêu chuẩn AQL nghiệm thu, quy trình xử lý hàng lỗi (NCR/8D), trách nhiệm bồi thường chi phí lọc/sửa hàng.",
        "Bắt buộc điều khoản Thông báo thay đổi quy trình (PCN): nhà thầu không được tự ý chuyển xưởng, đổi hóa chất hoặc đổi thầu phụ cấp 2 khi chưa có văn bản đồng ý."
      ]
    },
    {
      "stepTitle": "Kiểm soát mẫu đầu lô (FAI) và giám sát công đoạn gia công ngoài",
      "actions": [
        "Yêu cầu nhà thầu gửi mẫu đầu lô (First Article) và báo cáo kiểm tra chất lượng (OQC Report / Test Report) kèm theo mỗi chuyến hàng giao về.",
        "Với các công đoạn đặc biệt (như nhiệt luyện, xi mạ, hàn) không thể kiểm tra hết bằng mắt, cử nhân viên SQE đi kiểm tra đột xuất tại xưởng gia công."
      ]
    },
    {
      "stepTitle": "Kiểm tra IQC khi nhận hàng gia công về và phát hành SCAR",
      "actions": [
        "Kiểm tra đối chiếu số lượng cấp đi - nhận về (cân đối phôi & phế phẩm) và kiểm tra chất lượng theo AQL đã cam kết.",
        "Khi phát hiện lỗi vượt ngưỡng, phát hành Yêu cầu hành động khắc phục cho NCC (SCAR - Supplier Corrective Action Request) yêu cầu phản hồi 8D."
      ]
    },
    {
      "stepTitle": "Đánh giá xếp hạng nhà thầu định kỳ (Supplier Scorecard)",
      "actions": [
        "Chấm điểm hàng quý/hàng năm theo 4 tiêu chí trọng số: Chất lượng (Quality %), Giao hàng đúng hạn (OTD %), Giá cả/Hợp tác và Tuân thủ An toàn/Môi trường.",
        "Phân hạng A/B/C/D để thưởng tăng đơn hàng cho hạng A và có kế hoạch cải thiện hoặc thay thế đối với hạng C/D."
      ]
    }
  ],
  "rules": [
    "Công thức chấm điểm Nhà thầu (100 điểm): Chất lượng (40%) + Giao hàng đúng hạn OTD (30%) + Giá cả & Dịch vụ (20%) + Tuân thủ HSE/Hệ thống (10%).",
    "Tỷ lệ giao hàng đúng hạn (OTD %) = (Số lần giao đúng hạn & đủ lượng / Tổng số đơn hàng giao) x 100%.",
    "Nguyên tắc kiểm soát phôi: Mọi phế phẩm phát sinh tại nhà thầu phụ phải được trả lại hoặc có biên bản xác nhận để đối chiếu định mức hao hụt gia công."
  ],
  "pitfalls": [
    "Giao phôi cho nhà thầu phụ nhưng không có Thỏa thuận chất lượng rõ ràng, đến khi hàng hỏng toàn lô thì đùn đẩy trách nhiệm giữa lỗi phôi và lỗi gia công.",
    "Nhà thầu phụ quá tải tự ý mang hàng sang một xưởng nhỏ khác gia công lại (Sub-subcontracting) làm mất kiểm soát chất lượng.",
    "Chỉ kiểm tra ngoại quan mà bỏ qua kiểm tra tính năng ẩn (như độ bám dính sơn, test phun muối chống gỉ, độ cứng sau nhiệt luyện)."
  ],
  "checklist": [
    "Checklist đánh giá năng lực nhà thầu phụ tại hiện trường (Subcontractor Audit Checklist).",
    "Mẫu Thỏa thuận chất lượng (Quality Agreement) kèm điều khoản PCN và trách nhiệm bồi thường.",
    "Biểu mẫu Yêu cầu khắc phục nhà cung cấp (SCAR) và Theo dõi giao nhận phôi - phế phẩm gia công.",
    "Bảng chấm điểm hiệu suất nhà thầu định kỳ (Supplier Scorecard) theo quý/năm."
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
