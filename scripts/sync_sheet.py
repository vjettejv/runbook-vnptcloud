"""Sync incident Markdown files to Google Sheets with clean formatting."""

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

COLUMN_WIDTHS = [125, 165, 280, 115, 220, 380, 420, 180]

SEVERITY_COLORS = {
    "p0": ({"red": 0.996, "green": 0.886, "blue": 0.886}, {"red": 0.600, "green": 0.106, "blue": 0.106}),
    "critical": ({"red": 0.996, "green": 0.886, "blue": 0.886}, {"red": 0.600, "green": 0.106, "blue": 0.106}),
    "p1": ({"red": 1.000, "green": 0.929, "blue": 0.835}, {"red": 0.604, "green": 0.204, "blue": 0.071}),
    "high": ({"red": 1.000, "green": 0.929, "blue": 0.835}, {"red": 0.604, "green": 0.204, "blue": 0.071}),
    "p2": ({"red": 0.996, "green": 0.976, "blue": 0.765}, {"red": 0.522, "green": 0.302, "blue": 0.055}),
    "medium": ({"red": 0.996, "green": 0.976, "blue": 0.765}, {"red": 0.522, "green": 0.302, "blue": 0.055}),
    "p3": ({"red": 0.863, "green": 0.988, "blue": 0.906}, {"red": 0.086, "green": 0.396, "blue": 0.204}),
    "low": ({"red": 0.863, "green": 0.988, "blue": 0.906}, {"red": 0.086, "green": 0.396, "blue": 0.204}),
}


def clean_markdown(text: str) -> str:
    """Strip common Markdown syntax so cells read cleanly in Google Sheets."""
    if not text:
        return ""
    cleaned_lines = []
    for line in text.splitlines():
        line = re.sub(r"\*\*(.+?)\*\*", r"\1", line)
        line = re.sub(r"`([^`]+)`", r"\1", line)
        line = re.sub(r"^\s*[-*]\s+", "• ", line)
        cleaned_lines.append(line.rstrip())
    return "\n".join(cleaned_lines).strip()


def build_file_cell(filepath: str) -> str:
    """Return normalized POSIX path; clickable link is attached via Sheets API formatting."""
    return Path(filepath).as_posix()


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
        inc_id = str(post.metadata.get("id") or fallback_id).strip()
        ngay = str(post.metadata.get("ngay") or "").strip()
        su_co = str(post.metadata.get("su_co") or "").strip()
        muc_do = str(post.metadata.get("muc_do") or "").strip()
        he_thong = str(post.metadata.get("he_thong") or "").strip()
        nguyen_nhan = extract_section(body, r"Nguyên nhân")
        cach_khac_phuc = extract_section(body, r"Cách khắc phục")
    else:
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
        clean_markdown(su_co),
        clean_markdown(muc_do),
        clean_markdown(he_thong),
        clean_markdown(nguyen_nhan),
        clean_markdown(cach_khac_phuc),
        build_file_cell(filepath),
    ]


def apply_sheet_formatting(spreadsheet: gspread.Spreadsheet, sheet: gspread.Worksheet) -> None:
    """Apply header styling, freeze row 1, wrap text, column widths, borders, and severity colors."""
    all_values = sheet.get_all_values()
    total_rows = max(len(all_values), 1)
    sheet_id = sheet.id
    border_style = {"style": "SOLID", "color": {"red": 0.85, "green": 0.88, "blue": 0.92}}

    requests = [
        # Freeze header row
        {
            "updateSheetProperties": {
                "properties": {"sheetId": sheet_id, "gridProperties": {"frozenRowCount": 1}},
                "fields": "gridProperties.frozenRowCount",
            }
        },
        # Header style
        {
            "repeatCell": {
                "range": {"sheetId": sheet_id, "startRowIndex": 0, "endRowIndex": 1, "startColumnIndex": 0, "endColumnIndex": len(HEADERS)},
                "cell": {
                    "userEnteredFormat": {
                        "backgroundColor": {"red": 0.102, "green": 0.337, "blue": 0.859},
                        "horizontalAlignment": "CENTER",
                        "verticalAlignment": "MIDDLE",
                        "textFormat": {"foregroundColor": {"red": 1, "green": 1, "blue": 1}, "bold": True, "fontSize": 10},
                    }
                },
                "fields": "userEnteredFormat(backgroundColor,horizontalAlignment,verticalAlignment,textFormat)",
            }
        },
        # Header row height
        {
            "updateDimensionProperties": {
                "range": {"sheetId": sheet_id, "dimension": "ROWS", "startIndex": 0, "endIndex": 1},
                "properties": {"pixelSize": 36},
                "fields": "pixelSize",
            }
        },
    ]

    if total_rows > 1:
        # Data rows: wrap text, top align, subtle borders
        requests.append(
            {
                "repeatCell": {
                    "range": {"sheetId": sheet_id, "startRowIndex": 1, "endRowIndex": total_rows, "startColumnIndex": 0, "endColumnIndex": len(HEADERS)},
                    "cell": {
                        "userEnteredFormat": {
                            "wrapStrategy": "WRAP",
                            "verticalAlignment": "TOP",
                            "textFormat": {"fontSize": 10},
                            "borders": {"top": border_style, "bottom": border_style, "left": border_style, "right": border_style},
                        }
                    },
                    "fields": "userEnteredFormat(wrapStrategy,verticalAlignment,textFormat,borders)",
                }
            }
        )
        # Center-align ID, Date, Severity, File columns
        for col_idx in (0, 1, 3, 7):
            requests.append(
                {
                    "repeatCell": {
                        "range": {"sheetId": sheet_id, "startRowIndex": 1, "endRowIndex": total_rows, "startColumnIndex": col_idx, "endColumnIndex": col_idx + 1},
                        "cell": {"userEnteredFormat": {"horizontalAlignment": "CENTER"}},
                        "fields": "userEnteredFormat.horizontalAlignment",
                    }
                }
            )
        # Color-code Severity column (index 3) and attach native clickable links to File column (index 7)
        server = os.environ.get("GITHUB_SERVER_URL", "").strip()
        repo = os.environ.get("GITHUB_REPOSITORY", "").strip()
        branch = os.environ.get("GITHUB_REF_NAME", "").strip()

        for row_idx, row in enumerate(all_values[1:], start=1):
            sev = row[3].strip().lower() if len(row) > 3 else ""
            bg, fg = SEVERITY_COLORS.get(
                sev,
                ({"red": 0.945, "green": 0.961, "blue": 0.976}, {"red": 0.278, "green": 0.333, "blue": 0.412}),
            )
            requests.append(
                {
                    "repeatCell": {
                        "range": {"sheetId": sheet_id, "startRowIndex": row_idx, "endRowIndex": row_idx + 1, "startColumnIndex": 3, "endColumnIndex": 4},
                        "cell": {
                            "userEnteredFormat": {
                                "backgroundColor": bg,
                                "textFormat": {"foregroundColor": fg, "bold": True, "fontSize": 10},
                            }
                        },
                        "fields": "userEnteredFormat(backgroundColor,textFormat)",
                    }
                }
            )

            file_path = row[7].strip() if len(row) > 7 else ""
            if server and repo and branch and file_path and not file_path.startswith("="):
                url = f"{server}/{repo}/blob/{branch}/{file_path}"
                requests.append(
                    {
                        "repeatCell": {
                            "range": {"sheetId": sheet_id, "startRowIndex": row_idx, "endRowIndex": row_idx + 1, "startColumnIndex": 7, "endColumnIndex": 8},
                            "cell": {
                                "userEnteredFormat": {
                                    "textFormat": {
                                        "link": {"uri": url},
                                        "foregroundColor": {"red": 0.067, "green": 0.333, "blue": 0.800},
                                        "underline": True,
                                        "fontSize": 10,
                                    }
                                }
                            },
                            "fields": "userEnteredFormat.textFormat",
                        }
                    }
                )

    # Set column widths
    for idx, width in enumerate(COLUMN_WIDTHS):
        requests.append(
            {
                "updateDimensionProperties": {
                    "range": {"sheetId": sheet_id, "dimension": "COLUMNS", "startIndex": idx, "endIndex": idx + 1},
                    "properties": {"pixelSize": width},
                    "fields": "pixelSize",
                }
            }
        )

    spreadsheet.batch_update({"requests": requests})


def get_client() -> gspread.Client:
    creds_raw = os.environ.get("GOOGLE_CREDENTIALS", "").strip()
    if creds_raw:
        creds_info = json.loads(creds_raw)
        return gspread.service_account_from_dict(creds_info)

    scopes = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive",
    ]
    creds, _ = google.auth.default(scopes=scopes)
    return gspread.authorize(creds)


def main() -> None:
    args = sys.argv[1:]
    refresh_all = "--refresh" in args
    files = [f for f in args if f.strip() and f != "--refresh"]

    if not files and not refresh_all:
        print("No incident files provided. Skipping.")
        return

    sheet_id = os.environ.get("GOOGLE_SHEET_ID", "").strip()
    if not sheet_id:
        raise RuntimeError("Missing GOOGLE_SHEET_ID environment variable.")

    client = get_client()
    spreadsheet = client.open_by_key(sheet_id)
    sheet = spreadsheet.sheet1

    if refresh_all:
        # Rebuild all incident rows cleanly from incidents/**/*.md
        all_files = sorted(str(p) for p in Path("incidents").rglob("INC-*.md"))
        rows = [HEADERS] + [parse_incident_file(f) for f in all_files]
        sheet.clear()
        sheet.update(rows, value_input_option="USER_ENTERED")
        print(f"Refreshed {len(all_files)} incidents.")
    else:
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

    apply_sheet_formatting(spreadsheet, sheet)
    print("Applied Google Sheet formatting.")


if __name__ == "__main__":
    main()
