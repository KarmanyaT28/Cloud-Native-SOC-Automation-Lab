import re
import sqlite3
from pathlib import Path
from datetime import datetime


BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "sample_data" / "iocs.txt"
DB_FILE = BASE_DIR / "output" / "ioc_results.db"
SCHEMA_FILE = BASE_DIR / "db" / "schema.sql"


def initialize_database():
    DB_FILE.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_FILE) as conn:
        schema = SCHEMA_FILE.read_text()
        conn.executescript(schema)


def detect_ioc_type(ioc: str) -> str:
    ip_pattern = r"^(?:\d{1,3}\.){3}\d{1,3}$"
    domain_pattern = r"^(?!-)[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    md5_pattern = r"^[a-fA-F0-9]{32}$"
    sha256_pattern = r"^[a-fA-F0-9]{64}$"

    if re.match(ip_pattern, ioc):
        return "IP"
    if re.match(domain_pattern, ioc):
        return "DOMAIN"
    if re.match(md5_pattern, ioc):
        return "MD5"
    if re.match(sha256_pattern, ioc):
        return "SHA256"

    return "UNKNOWN"


def calculate_risk_score(ioc: str, ioc_type: str) -> tuple[int, str, str]:
    suspicious_keywords = ["malicious", "phishing", "attack", "c2", "botnet"]

    if any(keyword in ioc.lower() for keyword in suspicious_keywords):
        return 90, "CRITICAL", "IOC contains suspicious keyword pattern."

    if ioc_type in ["MD5", "SHA256"]:
        return 75, "HIGH", "File hash IOC requires malware reputation lookup."

    if ioc_type == "IP":
        if ioc.startswith(("45.", "185.", "91.")):
            return 80, "HIGH", "IP belongs to commonly abused hosting/VPS ranges."
        return 40, "MEDIUM", "IP IOC requires reputation enrichment."

    if ioc_type == "DOMAIN":
        return 50, "MEDIUM", "Domain IOC requires DNS/reputation enrichment."

    return 20, "LOW", "IOC type unknown; manual analyst review recommended."


def store_result(ioc_value, ioc_type, risk_score, severity, notes):
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO ioc_enrichment_results
            (ioc_value, ioc_type, source, risk_score, severity, enrichment_status, notes)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                ioc_value,
                ioc_type,
                "sample_data/iocs.txt",
                risk_score,
                severity,
                "COMPLETED",
                notes,
            ),
        )
        conn.commit()


def process_iocs():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

    iocs = [
        line.strip()
        for line in INPUT_FILE.read_text().splitlines()
        if line.strip()
    ]

    print(f"[{datetime.now()}] Loaded {len(iocs)} IOCs")

    for ioc in iocs:
        ioc_type = detect_ioc_type(ioc)
        risk_score, severity, notes = calculate_risk_score(ioc, ioc_type)

        store_result(ioc, ioc_type, risk_score, severity, notes)

        print(
            f"[+] IOC={ioc} | Type={ioc_type} | "
            f"Risk={risk_score} | Severity={severity}"
        )


def main():
    initialize_database()
    process_iocs()
    print(f"\nResults stored in: {DB_FILE}")


if __name__ == "__main__":
    main()
