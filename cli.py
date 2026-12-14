"""
TradeDoc-AI: Command Line Interface (CLI Tool)
Ứng dụng dòng lệnh chuyên nghiệp hỗ trợ kiểm thử và tự động hóa thẩm định chứng từ ngoại thương.
"""

import sys
import os
import argparse
import json

current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

from core.parser import DocumentParser
from core.cross_checker import CrossDocumentChecker
from core.contract_analyzer import ContractRiskAnalyzer
from core.coa_auditor import COAAuditor
from core.translation_trade import TradeTranslator
from core.ai_engine import AIEngine


class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'


def banner():
    print(f"""{Colors.CYAN}{Colors.BOLD}
  ████████╗██████╗  █████╗ ██████╗ ███████╗██████╗  ██████╗  ██████╗       █████╗ ██╗
  ╚══██╔══╝██╔══██╗██╔══██╗██╔══██╗██╔════╝██╔══██╗██╔═══██╗██╔════╝      ██╔══██╗██║
     ██║   ██████╔╝███████║██║  ██║█████╗  ██║  ██║██║   ██║██║     █████╗███████║██║
     ██║   ██╔══██╗██╔══██║██║  ██║██╔══╝  ██║  ██║██║   ██║██║     ╚════╝██╔══██║██║
     ██║   ██║  ██║██║  ██║██████╔╝███████╗██████╔╝╚██████╔╝╚██████╗      ██║  ██║██║
     ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ ╚══════╝╚═════╝  ╚═════╝  ╚═════╝      ╚═╝  ╚═╝╚═╝
  {Colors.YELLOW}Trợ lý RAG Soát xét Chứng từ & Hợp đồng Ngoại thương Đa ngôn ngữ (Trung - Việt - Anh)
  {Colors.GREEN}Phiên bản 1.0.0 | Phát triển bởi datbear-dev{Colors.END}
    """)


def run_full_audit(sample_dir: str):
    """Chạy toàn bộ quy trình kiểm toán chéo bộ chứng từ."""
    print(f"{Colors.BOLD}[*] Bắt đầu quét thư mục chứng từ: {sample_dir}{Colors.END}\n")
    if not os.path.exists(sample_dir):
        print(f"{Colors.RED}[!] Lỗi: Không tìm thấy thư mục {sample_dir}{Colors.END}")
        return

    doc_files = {
        "Contract": os.path.join(sample_dir, "01_sales_contract_vn_cn.txt"),
        "Invoice": os.path.join(sample_dir, "02_commercial_invoice.txt"),
        "PackingList": os.path.join(sample_dir, "03_packing_list.txt"),
        "BL": os.path.join(sample_dir, "04_bill_of_lading.txt")
    }

    docs_content = {}
    for k, path in doc_files.items():
        if os.path.exists(path):
            docs_content[k] = DocumentParser.read_text_file(path)
            print(f"  {Colors.GREEN}[+] Đã nạp thành công:{Colors.END} {k:<12} ({os.path.basename(path)})")
        else:
            print(f"  {Colors.YELLOW}[?] Không thấy file:{Colors.END} {path}")

    if len(docs_content) < 2:
        print(f"{Colors.RED}[!] Cần tối thiểu 2 chứng từ để đối chiếu chéo.{Colors.END}")
        return

    print(f"\n{Colors.BLUE}{Colors.BOLD}--- BẮT ĐẦU ĐỐI CHIẾU CHÉO (CROSS-DOCUMENT AUDIT) ---{Colors.END}")
    report = CrossDocumentChecker.audit_documents(docs_content)

    print(f"\nKết quả kiểm tra: {Colors.BOLD}{report['status_text']}{Colors.END}")
    print(f"Tổng số tiêu chí đã kiểm tra: {report['checks_performed']}")
    print(f"Số lỗi nghiêm trọng (Critical): {Colors.RED if report['critical_count'] > 0 else Colors.GREEN}{report['critical_count']}{Colors.END}")
    print(f"Số cảnh báo (Warning): {Colors.YELLOW}{report['warning_count']}{Colors.END}\n")

    if report["discrepancies"]:
        print(f"{Colors.RED}{Colors.BOLD}DANH SÁCH CÁC SAI LỆCH VÀ BẤT HỢP LỆ ĐƯỢC PHÁT HIỆN:{Colors.END}")
        print("-" * 80)
        for idx, item in enumerate(report["discrepancies"], 1):
            color = Colors.RED if item["severity"] == "CRITICAL" else Colors.YELLOW
            print(f"{color}[LỖI {idx}] [{item['severity']}] - {item['field']}{Colors.END}")
            print(f"  - {item['doc_a']}: {Colors.BOLD}{item['val_a']}{Colors.END}")
            print(f"  - {item['doc_b']}: {Colors.BOLD}{item['val_b']}{Colors.END}")
            print(f"  - Chi tiết cảnh báo: {item['message']}")
            print(f"  - Quy tắc vi phạm: {item['rule_violation']}")
            print("-" * 80)
    else:
        print(f"{Colors.GREEN}[✓] Toàn bộ thông tin giữa Hợp đồng, Invoice, Packing List và B/L khớp hoàn toàn!{Colors.END}")


def run_contract_check(contract_path: str):
    """Rà soát rủi ro hợp đồng ngoại thương."""
    if not os.path.exists(contract_path):
        print(f"{Colors.RED}[!] Không tìm thấy tệp {contract_path}{Colors.END}")
        return

    content = DocumentParser.read_text_file(contract_path)
    res = ContractRiskAnalyzer.analyze_contract(content)

    print(f"\n{Colors.BLUE}{Colors.BOLD}=== KẾT QUẢ RÀ SOÁT RỦI RO HỢP ĐỒNG NGOẠI THƯƠNG ==={Colors.END}")
    print(f"Tệp kiểm tra: {contract_path}")
    print(f"Điểm số rủi ro: {res['risk_score']}/100")
    print(f"Phân loại rủi ro: {Colors.BOLD}{res['risk_level']}{Colors.END}\n")

    for idx, f in enumerate(res["findings"], 1):
        color = Colors.RED if f["level"] == "CRITICAL" else (Colors.YELLOW if f["level"] == "HIGH" else Colors.GREEN)
        print(f"{color}[{idx}] {f['category']} ({f['level']}){Colors.END}")
        print(f"    Thực tế: {f['finding']}")
        print(f"    Khuyến nghị pháp chế: {f['recommendation']}\n")


def run_coa_check(coa_path: str):
    """Thẩm định chất lượng phân bón từ phiếu COA."""
    if not os.path.exists(coa_path):
        print(f"{Colors.RED}[!] Không tìm thấy tệp {coa_path}{Colors.END}")
        return

    content = DocumentParser.read_text_file(coa_path)
    res = COAAuditor.audit_coa(content, "UREA")

    print(f"\n{Colors.BLUE}{Colors.BOLD}=== KẾT QUẢ THẨM ĐỊNH CHỨNG NHẬN CHẤT LƯỢNG COA ==={Colors.END}")
    print(f"Mặt hàng: {res['commodity']}")
    print(f"Quy chuẩn đối chiếu: {res['standard_applied']}")
    print(f"Đánh giá tổng quan: {Colors.GREEN if res['passed'] else Colors.RED}{res['overall_status']}{Colors.END}\n")

    print(f"{'Chỉ tiêu phân tích':<30} | {'Yêu cầu quy chuẩn':<20} | {'Thực tế đo được':<18} | {'Kết quả':<15}")
    print("-" * 90)
    for row in res["results"]:
        status_col = Colors.GREEN if "PASSED" in row["status"] else (Colors.RED if "FAILED" in row["status"] else Colors.YELLOW)
        print(f"{row['parameter']:<30} | {row['standard_req']:<20} | {row['actual_value']:<18} | {status_col}{row['status']:<15}{Colors.END}")


def run_glossary(keyword: str):
    """Tra cứu thuật ngữ ngoại thương Trung - Anh - Việt."""
    items = TradeTranslator.search_glossary(keyword)
    print(f"\n{Colors.BLUE}{Colors.BOLD}=== TỪ ĐIỂN NGOẠI THƯƠNG & PHÂN BÓN (TRUNG - ANH - VIỆT) ==={Colors.END}")
    print(f"Từ khóa tìm kiếm: '{keyword}' (Tìm thấy {len(items)} kết quả)\n")
    print(f"{'Tiếng Trung (中文)':<25} | {'Tiếng Anh (English)':<35} | {'Tiếng Việt'}")
    print("-" * 90)
    for it in items:
        print(f"{it['zh']:<25} | {it['en']:<35} | {it['vi']}")


def main():
    banner()
    parser = argparse.ArgumentParser(description="TradeDoc-AI CLI: Trợ lý thẩm định chứng từ ngoại thương thông minh")
    parser.add_argument("--audit", type=str, help="Đường dẫn thư mục chứa bộ chứng từ để kiểm toán chéo (ví dụ: sample_data/)")
    parser.add_argument("--contract", type=str, help="Đường dẫn tệp hợp đồng để rà soát rủi ro pháp lý")
    parser.add_argument("--coa", type=str, help="Đường dẫn tệp COA để thẩm định chỉ tiêu chất lượng phân bón")
    parser.add_argument("--glossary", type=str, help="Tra cứu từ điển ngoại thương Trung - Anh - Việt")
    parser.add_argument("--status", action="store_true", help="Kiểm tra kết nối tới máy chủ Ollama")

    if len(sys.argv) == 1:
        # Nếu chạy không có tham số, tự động chạy demo toàn diện trên sample_data/
        default_sample = os.path.join(current_dir, "sample_data")
        print(f"{Colors.YELLOW}[i] Không có tham số, tự động chạy chế độ KIỂM TOÁN MẪU trên thư mục sample_data/...{Colors.END}\n")
        run_full_audit(default_sample)
        print("\n" + "=" * 80)
        contract_file = os.path.join(default_sample, "01_sales_contract_vn_cn.txt")
        run_contract_check(contract_file)
        print("\n" + "=" * 80)
        coa_file = os.path.join(default_sample, "05_certificate_of_analysis.txt")
        run_coa_check(coa_file)
        return

    args = parser.parse_args()

    if args.status:
        engine = AIEngine()
        st = engine.check_ollama_status()
        print(f"Ollama Online: {st['online']}")
        print(f"Models: {st['models']}")
        print(f"Thông báo: {st['msg']}")
    if args.audit:
        run_full_audit(args.audit)
    if args.contract:
        run_contract_check(args.contract)
    if args.coa:
        run_coa_check(args.coa)
    if args.glossary:
        run_glossary(args.glossary)


if __name__ == "__main__":
    main()
