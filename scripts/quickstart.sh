#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="291"
SKILL_SLUG="mfg-subcontractor-outsource-qa"
REPO_URL="https://github.com/vbc-official/mfg-subcontractor-outsource-qa.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Danh mục công đoạn thuê ngoài" "Tên công đoạn gia công, mức độ ảnh hưởng đến chất lượng/an toàn sản phẩm cuối cùng và sản lượng giao dịch."
  printf '  - %s: %s\n' "Tiêu chuẩn kỹ thuật và mẫu chuẩn" "Bản vẽ, dung sai, độ dày lớp mạ/sơn, mẫu màu (Golden Sample) và phương pháp kiểm tra nghiệm thu."
  printf '  - %s: %s\n' "Hồ sơ pháp lý và năng lực nhà thầu" "Giấy phép kinh doanh, chứng nhận ISO/môi trường (nếu là ngành gây ô nhiễm như xi mạ, nhuộm), năng lực máy móc."
  printf '  - %s: %s\n' "Lịch sử chất lượng và giao hàng" "Dữ liệu tỷ lệ lỗi (PPM/Defect Rate) và tỷ lệ giao hàng đúng hạn (OTD) của nhà thầu trong các kỳ trước."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Checklist đánh giá năng lực nhà thầu phụ tại hiện trường (Subcontractor Audit Checklist)."
  printf '%s\n' "2. [ ] Mẫu Thỏa thuận chất lượng (Quality Agreement) kèm điều khoản PCN và trách nhiệm bồi thường."
  printf '%s\n' "3. [ ] Biểu mẫu Yêu cầu khắc phục nhà cung cấp (SCAR) và Theo dõi giao nhận phôi - phế phẩm gia công."
  printf '%s\n' "4. [ ] Bảng chấm điểm hiệu suất nhà thầu định kỳ (Supplier Scorecard) theo quý/năm."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
