"""
EduTrack - Student Portfolio Module
CI ID   : EDU-SRC-002
Version : 1.0
Covers  : FR-03, FR-04, NFR-05, workflow W2, BR-02, BR-03

Simplified prototype: portfolio items are kept in memory (no database yet).
"""

import os
from dataclasses import dataclass, field
from datetime import date, datetime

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


class PortfolioService:
    def __init__(self):
        self.items = {}               # item_id -> PortfolioItem
        self.course_students = {}     # lecturer_id -> set of student_ids in their courses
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
        return item

    # ----- FR-04: view, search, filter -----

    def list_items(self, student_id, category=None, keyword=None):
        """Return a student's items, optionally filtered by category and/or keyword."""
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

    # ----- helpers -----

    def _own_item(self, student_id, item_id):
        """NFR-05: a student can only access their own items."""
        item = self.items.get(item_id)
        if item is None:
            raise PortfolioError("Item not found.")
        if item.student_id != student_id:
            raise PermissionError("You can only access your own portfolio items.")
        return item
