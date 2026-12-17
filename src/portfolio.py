"""
EduTrack - Student Portfolio Module
CI ID   : EDU-SRC-002
Version : 1.2
Covers  : FR-03, FR-04, FR-09 (CR-002), NFR-02 (CR-003), NFR-05, workflow W2, BR-02, BR-03

Simplified prototype: portfolio items are kept in memory (no database yet).
"""

import json
import os
import secrets
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path

CONFIG_PATH = Path(__file__).resolve().parent.parent / "config" / "app_config.json"

# FR-09: base address printed inside the QR code
VERIFY_BASE_URL = "https://edutrack.example/verify/"

# BR-02: accepted file types and maximum size
ALLOWED_EXTENSIONS = (".pdf", ".docx", ".jpg", ".png")
MAX_FILE_SIZE_MB = 10
MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024

# BR-03: portfolio categories
CATEGORIES = ("Assignment", "Project", "Certificate", "Competition", "Co-curricular", "Other")


class PortfolioError(Exception):
    """Raised when a portfolio action is not valid."""


@dataclass
class PortfolioItem:
    item_id: int
    student_id: int
    title: str
    category: str
    description: str
    file_path: str
    item_date: date
    uploaded_at: datetime = field(default_factory=datetime.now)


def validate_file(file_path, file_size):
    """BR-02: check the file type and size."""
    ext = os.path.splitext(file_path)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise PortfolioError("File type not allowed. Use PDF, DOCX, JPG or PNG.")
    if file_size > MAX_FILE_SIZE_BYTES:
        raise PortfolioError(f"File is larger than {MAX_FILE_SIZE_MB} MB.")


def validate_category(category):
    """BR-03: category must be one of the fixed list."""
    if category not in CATEGORIES:
        raise PortfolioError(f"Category must be one of {CATEGORIES}.")


@dataclass
class PortfolioExport:
    """FR-09: result of exporting a portfolio."""
    student_id: int
    verification_code: str
    verify_url: str       # the text stored in the QR code
    pdf_bytes: bytes
    created_at: datetime = field(default_factory=datetime.now)


def load_features(path=CONFIG_PATH):
    """Read the feature switches from EDU-CFG-001."""
    with open(path, encoding="utf-8") as f:
        return json.load(f).get("features", {})


def _pdf_text(text):
    """Escape characters that have a special meaning inside a PDF string."""
    return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def build_simple_pdf(lines):
    """Build a one-page PDF with plain text lines (no extra library needed)."""
    content = ["BT", "/F1 11 Tf", "50 800 Td", "14 TL"]
    for line in lines:
        content.append(f"({_pdf_text(line)}) Tj T*")
    content.append("ET")
    stream = "\n".join(content).encode("latin-1", "replace")

    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] "
        b"/Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        b"<< /Length " + str(len(stream)).encode() + b" >>\nstream\n" + stream + b"\nendstream",
    ]

    pdf = bytearray(b"%PDF-1.4\n")
    offsets = []
    for number, body in enumerate(objects, start=1):
        offsets.append(len(pdf))
        pdf += f"{number} 0 obj\n".encode() + body + b"\nendobj\n"
    xref_start = len(pdf)
    pdf += f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n".encode()
    for offset in offsets:
        pdf += f"{offset:010d} 00000 n \n".encode()
    pdf += f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n".encode()
    pdf += f"startxref\n{xref_start}\n%%EOF\n".encode()
    return bytes(pdf)


class PortfolioService:
    def __init__(self, features=None):
        self.items = {}               # item_id -> PortfolioItem
        self.course_students = {}     # lecturer_id -> set of student_ids in their courses
        self.exports = {}             # verification_code -> {"student_name", "titles"}
        self.features = features if features is not None else load_features()
        self._by_student = {}         # CR-003: student_id -> set of item_ids
        self._next_id = 1

    # ----- FR-03 / W2: upload -----

    def add_item(self, student_id, title, category, description, file_path, file_size, item_date):
        if not title.strip():
            raise PortfolioError("Title is required.")
        validate_category(category)
        validate_file(file_path, file_size)
        item = PortfolioItem(self._next_id, student_id, title.strip(), category,
                             description, file_path, item_date)
        self.items[item.item_id] = item
        self._next_id += 1
        self._by_student.setdefault(student_id, set()).add(item.item_id)
        return item

    # ----- FR-04: view, search, filter -----

    def list_items(self, student_id, category=None, keyword=None):
        """Return a student's items, optionally filtered by category and/or keyword."""
        if self.features.get("query_cache"):
            # CR-003 (NFR-02): look up only this student's items
            result = [self.items[i] for i in sorted(self._by_student.get(student_id, ()))]
        else:
            result = [i for i in self.items.values() if i.student_id == student_id]
        if category:
            validate_category(category)
            result = [i for i in result if i.category == category]
        if keyword:
            kw = keyword.lower()
            result = [i for i in result if kw in i.title.lower() or kw in i.description.lower()]
        return sorted(result, key=lambda i: i.item_date, reverse=True)

    def get_item(self, student_id, item_id):
        return self._own_item(student_id, item_id)

    # ----- FR-04: edit and delete own items -----

    def update_item(self, student_id, item_id, **changes):
        item = self._own_item(student_id, item_id)
        allowed = {"title", "category", "description", "item_date", "file_path", "file_size"}
        unknown = set(changes) - allowed
        if unknown:
            raise PortfolioError(f"Cannot change: {', '.join(sorted(unknown))}")
        if "category" in changes:
            validate_category(changes["category"])
        if "file_path" in changes:
            validate_file(changes["file_path"], changes.get("file_size", 0))
        changes.pop("file_size", None)
        for key, value in changes.items():
            setattr(item, key, value)
        return item

    def delete_item(self, student_id, item_id):
        self._own_item(student_id, item_id)
        self._by_student.get(student_id, set()).discard(item_id)
        del self.items[item_id]

    # ----- FR-04 / NFR-05: lecturer view -----

    def enrol(self, lecturer_id, student_id):
        """Record that a student is in one of the lecturer's courses."""
        self.course_students.setdefault(lecturer_id, set()).add(student_id)

    def lecturer_view(self, lecturer_id, student_id):
        """A lecturer may only view portfolios of students in their courses."""
        if student_id not in self.course_students.get(lecturer_id, set()):
            raise PermissionError("Student is not in any of your courses.")
        return self.list_items(student_id)

    # ----- FR-09 (CR-002): export portfolio as PDF with QR code -----

    def export_portfolio(self, student_id, student_name):
        """Create a PDF of the student's portfolio and a QR verification link."""
        if not self.features.get("pdf_export") or not self.features.get("qr_code"):
            raise PortfolioError("Portfolio export is not enabled.")

        items = self.list_items(student_id)
        if not items:
            raise PortfolioError("Portfolio is empty. Add an item before exporting.")

        code = secrets.token_hex(8)
        verify_url = VERIFY_BASE_URL + code

        lines = [f"EduTrack Portfolio - {student_name}",
                 f"Exported on {date.today().isoformat()}", ""]
        for item in items:
            lines.append(f"{item.item_date.isoformat()}  [{item.category}]  {item.title}")
            if item.description:
                lines.append(f"    {item.description}")
        lines += ["", f"Scan the QR code or visit {verify_url} to verify this portfolio."]

        # NFR-05: the verification page only keeps the name and item titles
        self.exports[code] = {"student_name": student_name,
                              "titles": [item.title for item in items]}

        return PortfolioExport(student_id, code, verify_url, build_simple_pdf(lines))

    def verify_export(self, verification_code):
        """What a person sees after scanning the QR code (limited data only)."""
        record = self.exports.get(verification_code)
        if record is None:
            raise PortfolioError("Invalid or unknown verification code.")
        return record

    # ----- helpers -----

    def _own_item(self, student_id, item_id):
        """NFR-05: a student can only access their own items."""
        item = self.items.get(item_id)
        if item is None:
            raise PortfolioError("Item not found.")
        if item.student_id != student_id:
            raise PermissionError("You can only access your own portfolio items.")
        return item
