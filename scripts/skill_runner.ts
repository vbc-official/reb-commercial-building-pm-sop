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
