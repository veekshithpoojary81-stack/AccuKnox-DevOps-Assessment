import re
import argparse
from collections import Counter
from datetime import datetime
from pathlib import Path


# Default log directory
LOG_DIR = Path(__file__).resolve().parent / "logs"
LOG_DIR.mkdir(exist_ok=True)

# Apache and Nginx common/combined access log pattern
LOG_PATTERN = re.compile(
    r'^(\S+) \S+ \S+ \[([^\]]+)\] '
    r'"(\S+) (\S+) HTTP/[\d.]+" '
    r'(\d{3}) (\d+|-)'
    r'(?: "[^"]*" "[^"]*")?$'
)


def analyze_logs(log_file):
    """Analyze web server access logs."""

    ip_addresses = Counter()
    requested_pages = Counter()
    status_codes = Counter()
    missing_pages = Counter()
    request_methods = Counter()

    total_requests = 0
    invalid_entries = 0

    with open(log_file, "r", encoding="utf-8", errors="replace") as file:
        for line in file:
            match = LOG_PATTERN.match(line.strip())

            if not match:
                invalid_entries += 1
                continue

            ip, timestamp, method, page, status, size = match.groups()

            total_requests += 1

            ip_addresses[ip] += 1
            requested_pages[page] += 1
            status_codes[status] += 1
            request_methods[method] += 1

            if status == "404":
                missing_pages[page] += 1

    return {
        "total_requests": total_requests,
        "invalid_entries": invalid_entries,
        "ip_addresses": ip_addresses,
        "requested_pages": requested_pages,
        "status_codes": status_codes,
        "missing_pages": missing_pages,
        "request_methods": request_methods,
    }


def generate_report(results):
    """Generate a readable analysis report."""

    report = []

    report.append("=" * 50)
    report.append("WEB SERVER LOG ANALYSIS REPORT")
    report.append("=" * 50)

    report.append(
        f"Generated: {datetime.now():%Y-%m-%d %H:%M:%S}"
    )

    report.append(
        f"Total Requests: {results['total_requests']}"
    )

    report.append(
        f"Unique IP Addresses: {len(results['ip_addresses'])}"
    )

    report.append(
        f"404 Errors: {results['status_codes']['404']}"
    )

    report.append(
        f"Invalid Log Entries: {results['invalid_entries']}"
    )

    report.append("\nHTTP STATUS CODE DISTRIBUTION")
    report.append("-" * 40)

    for status, count in sorted(results["status_codes"].items()):
        report.append(f"HTTP {status}: {count}")

    report.append("\nTOP 5 REQUESTED PAGES")
    report.append("-" * 40)

    for page, count in results["requested_pages"].most_common(5):
        report.append(f"{page}: {count} requests")

    report.append("\nTOP 5 IP ADDRESSES")
    report.append("-" * 40)

    for ip, count in results["ip_addresses"].most_common(5):
        report.append(f"{ip}: {count} requests")

    report.append("\n404 MISSING PAGES")
    report.append("-" * 40)

    if results["missing_pages"]:
        for page, count in results["missing_pages"].most_common(5):
            report.append(f"{page}: {count} errors")
    else:
        report.append("No 404 errors found.")

    report.append("\nHTTP REQUEST METHODS")
    report.append("-" * 40)

    for method, count in results["request_methods"].most_common():
        report.append(f"{method}: {count}")

    report.append("=" * 50)

    return "\n".join(report)


def main():
    """Execute the log analyzer."""

    parser = argparse.ArgumentParser(
        description="Analyze Apache and Nginx access logs"
    )

    parser.add_argument(
        "logfile",
        nargs="?",
        type=Path,
        default=LOG_DIR / "access.log",
        help="Path to the access log file"
    )

    args = parser.parse_args()

    try:
        results = analyze_logs(args.logfile)

        report = generate_report(results)

        print(report)

        report_file = LOG_DIR / "analysis_report.txt"

        report_file.write_text(report, encoding="utf-8")

        print(f"\nReport saved to: {report_file}")

        return 0

    except FileNotFoundError:
        print(f"Error: Log file not found: {args.logfile}")
        return 1

    except PermissionError:
        print("Error: Permission denied while accessing files.")
        return 1

    except OSError as error:
        print(f"Error: {error}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())