"""
EduTrack - Automated Portfolio Export Tests
CI ID     : EDU-TC-002 (automated tests)
Version   : 1.1
Owner     : QA Lead
Tests     : EDU-SRC-002 (src/portfolio.py) export_portfolio(), verify_export()
Covers    : FR-09 (added by CR-002), NFR-05, EDU-CFG-001 feature switches
Based on  : EDU-TC-001 test cases EXP-01A and EXP-01B (release v1.1.0)

Run locally from the repository root:
    python -m pytest tests/ -v

The feature switches are passed in directly, so these tests do not depend on
the current values in config/app_config.json.
"""

import json
import sys
from datetime import date
from pathlib import Path

import pytest

# Make src/ importable without packaging (src/ has no __init__.py).
REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "src"))

from portfolio import (  # noqa: E402
    VERIFY_BASE_URL,
    PortfolioError,
    PortfolioExport,
    PortfolioService,
    load_features,
)

# Seed data from EDU-TC-001 ("Test accounts" table)
STUDENT_A = 1          # A22CS0001, has portfolio items
STUDENT_B = 2          # A22CS0002, has portfolio items
STUDENT_C = 3          # A22CS0003, no portfolio items
STUDENT_A_NAME = "Test Student A"
STUDENT_B_NAME = "Test Student B"

ENABLED = {"pdf_export": True, "qr_code": True}

ITEMS_A = [
    ("SCM Assignment 1", "Assignment", "Configuration audit report",
     "scm_a1.pdf", date(2026, 11, 15)),
    ("Hackathon Certificate", "Certificate", "UPSI hackathon 2026",
     "hackathon.jpg", date(2026, 10, 2)),
    ("EduTrack Project", "Project", "Group SCM project",
     "edutrack.docx", date(2026, 12, 1)),
]
ITEM_B = ("Student B Secret Project", "Project", "Not for Student A",
          "secret.pdf", date(2026, 9, 9))


# --------------------------------------------------------------------------
# Fixtures and helpers
# --------------------------------------------------------------------------

def make_service(features):
    """A PortfolioService with Student A's and Student B's seed items."""
    service = PortfolioService(features=features)
    for title, category, description, file_path, item_date in ITEMS_A:
        service.add_item(STUDENT_A, title, category, description,
                         file_path, 1024 * 1024, item_date)
    title, category, description, file_path, item_date = ITEM_B
    service.add_item(STUDENT_B, title, category, description,
                     file_path, 1024 * 1024, item_date)
    return service


@pytest.fixture
def service():
    """Export switched on (as after CR-002 sets both switches to true)."""
    return make_service(dict(ENABLED))


@pytest.fixture
def export_a(service):
    return service.export_portfolio(STUDENT_A, STUDENT_A_NAME)


def pdf_text(export):
    """The PDF is uncompressed plain text, so it can be searched directly."""
    return export.pdf_bytes.decode("latin-1")


# --------------------------------------------------------------------------
# EXP-01A  Export portfolio as PDF with QR code (FR-09)
# --------------------------------------------------------------------------

def test_exp_01a_export_returns_portfolio_export(export_a):
    assert isinstance(export_a, PortfolioExport)
    assert export_a.student_id == STUDENT_A


def test_exp_01a_output_is_a_valid_pdf(export_a):
    pdf = export_a.pdf_bytes

    assert pdf.startswith(b"%PDF-")
    assert pdf.rstrip().endswith(b"%%EOF")
    assert b"/Type /Page" in pdf


def test_exp_01a_pdf_shows_student_name(export_a):
    assert STUDENT_A_NAME in pdf_text(export_a)


def test_exp_01a_pdf_lists_every_item_with_category_and_date(export_a):
    text = pdf_text(export_a)

    for title, category, _description, _file, item_date in ITEMS_A:
        assert title in text
        assert f"[{category}]" in text
        assert item_date.isoformat() in text


def test_exp_01a_pdf_shows_item_descriptions(export_a):
    """EDU-TC-001 EXP-01A step 2: the PDF shows each item's description."""
    text = pdf_text(export_a)

    for _title, _category, description, _file, _date in ITEMS_A:
        assert description in text


def test_exp_01a_pdf_shows_export_date(export_a):
    assert f"Exported on {date.today().isoformat()}" in pdf_text(export_a)


def test_exp_01a_qr_link_points_to_verification_page(export_a):
    assert export_a.verify_url == VERIFY_BASE_URL + export_a.verification_code
    assert export_a.verify_url.startswith("https://")
    assert export_a.verify_url in pdf_text(export_a)


def test_exp_01a_verification_code_is_hard_to_guess(export_a):
    code = export_a.verification_code

    assert len(code) >= 16
    int(code, 16)  # hexadecimal, raises ValueError if not


def test_exp_01a_each_export_gets_a_new_code(service):
    first = service.export_portfolio(STUDENT_A, STUDENT_A_NAME)
    second = service.export_portfolio(STUDENT_A, STUDENT_A_NAME)

    assert first.verification_code != second.verification_code
    assert service.verify_export(first.verification_code)
    assert service.verify_export(second.verification_code)


def test_exp_01a_verification_page_shows_name_and_items(service, export_a):
    record = service.verify_export(export_a.verification_code)

    assert record["student_name"] == STUDENT_A_NAME
    assert sorted(record["titles"]) == sorted(t for t, *_ in ITEMS_A)


def test_exp_01a_verification_page_hides_personal_data(service, export_a):
    """NFR-05: only the name and item titles; no phone, email or marks."""
    record = service.verify_export(export_a.verification_code)

    assert set(record) == {"student_name", "titles"}


def test_exp_01a_student_with_no_items_gets_message_not_crash(service):
    """Student C has no items: a clear message, no PDF, no error page."""
    with pytest.raises(PortfolioError, match="empty"):
        service.export_portfolio(STUDENT_C, "Test Student C")

    assert service.exports == {}


def test_exp_01a_special_characters_do_not_break_pdf(service):
    service.add_item(STUDENT_C, "Report (Final) v2", "Other", "Backslash \\ test",
                     "final.pdf", 2048, date(2026, 12, 10))

    export = service.export_portfolio(STUDENT_C, "Test Student C")

    assert b"Report \\(Final\\) v2" in export.pdf_bytes
    assert export.pdf_bytes.rstrip().endswith(b"%%EOF")


# --------------------------------------------------------------------------
# EXP-01B  Invalid verification and unauthorised export (FR-09, NFR-05)
# --------------------------------------------------------------------------

def test_exp_01b_changed_code_fails_verification(service, export_a):
    code = export_a.verification_code
    changed = ("0" if code[0] != "0" else "1") + code[1:]

    with pytest.raises(PortfolioError):
        service.verify_export(changed)


@pytest.mark.parametrize("bad_code", ["", "not-a-code", "../admin", None])
def test_exp_01b_missing_or_invalid_code_fails(service, export_a, bad_code):
    with pytest.raises(PortfolioError):
        service.verify_export(bad_code)


def test_exp_01b_export_contains_only_own_items(service, export_a):
    """Student A's PDF and verification page never include Student B's items."""
    b_title = ITEM_B[0]
    record = service.verify_export(export_a.verification_code)

    assert b_title not in pdf_text(export_a)
    assert b_title not in record["titles"]
    assert STUDENT_B_NAME not in pdf_text(export_a)


def test_exp_01b_exports_of_two_students_are_separate(service, export_a):
    export_b = service.export_portfolio(STUDENT_B, STUDENT_B_NAME)

    record_a = service.verify_export(export_a.verification_code)
    record_b = service.verify_export(export_b.verification_code)

    assert record_a["student_name"] == STUDENT_A_NAME
    assert record_b["titles"] == [ITEM_B[0]]


# --------------------------------------------------------------------------
# EDU-CFG-001  Feature switches (CR-002)
# --------------------------------------------------------------------------

@pytest.mark.parametrize(
    "features",
    [
        {"pdf_export": False, "qr_code": False},
        {"pdf_export": True, "qr_code": False},
        {"pdf_export": False, "qr_code": True},
        {},
    ],
)
def test_cfg_export_blocked_unless_both_switches_on(features):
    service = make_service(features)

    with pytest.raises(PortfolioError, match="not enabled"):
        service.export_portfolio(STUDENT_A, STUDENT_A_NAME)

    assert service.exports == {}


def test_cfg_load_features_reads_switches(tmp_path):
    config_file = tmp_path / "app_config.json"
    config_file.write_text(json.dumps({"features": ENABLED}), encoding="utf-8")

    assert load_features(config_file) == ENABLED


def test_cfg_config_file_has_both_switches():
    """EDU-CFG-001 must define both switches (their values are set by CR-002)."""
    features = load_features()

    assert isinstance(features.get("pdf_export"), bool)
    assert isinstance(features.get("qr_code"), bool)


def test_cfg_export_works_when_config_switches_on(tmp_path):
    config_file = tmp_path / "app_config.json"
    config_file.write_text(json.dumps({"features": ENABLED}), encoding="utf-8")

    service = make_service(load_features(config_file))
    export = service.export_portfolio(STUDENT_A, STUDENT_A_NAME)

    assert export.pdf_bytes.startswith(b"%PDF-")


# --------------------------------------------------------------------------
# Regression for CR-002 (EDU-TC-001: re-run POR tests 11 to 17)
# Export must not change the portfolio itself.
# --------------------------------------------------------------------------

def test_reg_export_does_not_change_items(service):
    before = [(i.item_id, i.title, i.category) for i in service.list_items(STUDENT_A)]

    service.export_portfolio(STUDENT_A, STUDENT_A_NAME)

    after = [(i.item_id, i.title, i.category) for i in service.list_items(STUDENT_A)]
    assert after == before
