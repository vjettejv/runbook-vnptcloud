"""Sync newly added incident Markdown files to Google Sheets."""

import json
import os
import re
import sys
from pathlib import Path

import frontmatter
import google.auth
import gspread

HEADERS = [
    "Mã sự cố",
    "Ngày",
    "Tên sự cố",
    "Mức độ",
    "Hệ thống",
    "Nguyên nhân",
    "Cách khắc phục",
    "File nguồn",
]


def extract_section(body: str, heading_pattern: str) -> str:
    """Return stripped content under a level-2 Markdown heading matching regex."""
    pattern = re.compile(
        rf"^##\s+{heading_pattern}\s*\r?\n(.*?)(?=^##\s+|\Z)",
        re.MULTILINE | re.DOTALL | re.IGNORECASE,
    )
    match = pattern.search(body)
    return match.group(1).strip() if match else ""


def parse_metadata_table(body: str) -> tuple[str, dict[str, str]]:
    """Parse H1 title and '| Thông tin | Nội dung |' table from templates/incidents.md."""
    title_match = re.search(r"^#\s+(.+)$", body, re.MULTILINE)
    title = title_match.group(1).strip() if title_match else ""

    meta: dict[str, str] = {}
    for line in body.splitlines():
        row_match = re.match(r"^\|\s*\*\*(.+?)\*\*\s*\|\s*(.*?)\s*\|$", line.strip())
        if row_match:
            key = row_match.group(1).strip().lower()
            val = row_match.group(2).strip()
            meta[key] = val
    return title, meta


def parse_incident_file(filepath: str) -> list[str]:
    """Parse either YAML-frontmatter incidents or table-based templates/incidents.md."""
    path = Path(filepath)
    post = frontmatter.load(path, encoding="utf-8")
    body = post.content
    fallback_id = path.stem

    if post.metadata:
        # Format 1: templates/incident-template.md (YAML frontmatter)
        inc_id = str(post.metadata.get("id") or fallback_id).strip()
        ngay = str(post.metadata.get("ngay") or "").strip()
        su_co = str(post.metadata.get("su_co") or "").strip()
        muc_do = str(post.metadata.get("muc_do") or "").strip()
        he_thong = str(post.metadata.get("he_thong") or "").strip()
        nguyen_nhan = extract_section(body, r"Nguyên nhân")
        cach_khac_phuc = extract_section(body, r"Cách khắc phục")
    else:
        # Format 2: templates/incidents.md (Markdown table + numbered sections)
        title, table = parse_metadata_table(body)
        inc_id = table.get("incident id") or fallback_id
        ngay = table.get("ngày và thời gian xảy ra", "")
        su_co = title
        muc_do = table.get("severity", "")
        he_thong = table.get("dịch vụ / thành phần ảnh hưởng", "")
        nguyen_nhan = extract_section(body, r"(?:5\.\s*)?Root Cause")
        cach_khac_phuc = extract_section(body, r"(?:6\.\s*)?Resolution and Recovery")

    return [
        inc_id,
        ngay,
        su_co,
        muc_do,
        he_thong,
        nguyen_nhan,
        cach_khac_phuc,
        path.as_posix(),
    ]


def main() -> None:
    files = [f for f in sys.argv[1:] if f.strip()]
    if not files:
        print("No incident files provided. Skipping.")
        return

    sheet_id = os.environ.get("GOOGLE_SHEET_ID", "").strip()
    if not sheet_id:
        raise RuntimeError("Missing GOOGLE_SHEET_ID environment variable.")

    creds_raw = os.environ.get("GOOGLE_CREDENTIALS", "").strip()
    if creds_raw:
        creds_info = json.loads(creds_raw)
        client = gspread.service_account_from_dict(creds_info)
    else:
        # Use Application Default Credentials (Workload Identity Federation / gcloud ADC)
        scopes = [
            "https://www.googleapis.com/auth/spreadsheets",
            "https://www.googleapis.com/auth/drive",
        ]
        creds, _ = google.auth.default(scopes=scopes)
        client = gspread.authorize(creds)

    sheet = client.open_by_key(sheet_id).sheet1

    existing_values = sheet.get_all_values()
    if not existing_values:
        sheet.append_row(HEADERS, value_input_option="USER_ENTERED")
        existing_ids: set[str] = set()
    else:
        existing_ids = {row[0].strip() for row in existing_values[1:] if row and row[0].strip()}

    for filepath in files:
        if not Path(filepath).is_file():
            print(f"Skipping missing file: {filepath}")
            continue

        row = parse_incident_file(filepath)
        inc_id = row[0]
        if inc_id in existing_ids:
            print(f"Skipping already synced incident: {inc_id} ({filepath})")
            continue

        sheet.append_row(row, value_input_option="USER_ENTERED")
        existing_ids.add(inc_id)
        print(f"Synced {inc_id} from {filepath}")


if __name__ == "__main__":
    main()
