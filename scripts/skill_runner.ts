import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
