import os

ENTRY_TEXT = """MISSING INVOICE NUMBERS — Google Sheets, paste in C2 (invoice numbers in A2:A):
=LET(a,FILTER(A2:A,ISNUMBER(A2:A)),s,SEQUENCE(MAX(a)-MIN(a)+1,1,MIN(a)),m,FILTER(s,ISNA(MATCH(s,a,0)),"none"),VSTACK("Missing: "&COUNT(m),m))
Example A2:A6 = 1041, 1042, 1044, 1047, 1044 → spills:
Missing: 3
1043
1045
1046
Use when: month-end audit — prove no invoice number was skipped, deleted or never issued, without sorting thousands of rows by eye.
Checklist: text numbers ("1043", left-aligned) are ignored — convert with VALUE or Format > Number first. Blanks and duplicates are harmless. One typo (104700) builds a giant sequence — sanity-check =MAX(A2:A) first. Keep cells below C2 empty or the spill shows #REF!. Dates or currency in column A break MIN/MAX — numbers only. Leading zeros collapse (001043 reads as 1043); if zeros matter, use another tool."""

def validate(text):
    if not 1 <= len(text) <= 1000:
        raise ValueError("Entry must contain 1 to 1000 characters")
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace")
    required = (
        "MISSING INVOICE NUMBERS",
        "=LET(",
        "Example",
        "Missing: 3",
        "Use when:",
        "Checklist:",
    )
    if any(marker not in text for marker in required):
        raise ValueError("Entry is missing a required marker")


assert 1 <= len(ENTRY_TEXT) <= 1000
validate(ENTRY_TEXT)
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output:
    output.write(ENTRY_TEXT)
