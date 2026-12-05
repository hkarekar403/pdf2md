import os

from app import OUTPUT_FOLDER, app, allowed_file, get_default_md_path


def test_allowed_file_accepts_pdf_extension_case_insensitively():
    assert allowed_file("document.pdf")
    assert allowed_file("DOCUMENT.PDF")


def test_allowed_file_rejects_non_pdf_extensions():
    assert not allowed_file("document.txt")
    assert not allowed_file("document.pdf.exe")
    assert not allowed_file("document")


def test_get_default_md_path_sanitizes_filename():
    path = get_default_md_path("../Quarterly report.pdf")

    assert os.path.dirname(path) == OUTPUT_FOLDER
    assert os.path.basename(path) == "Quarterly_report.md"


def test_status_returns_404_for_unknown_job():
    with app.test_client() as client:
        response = client.get("/status/missing-job")

    assert response.status_code == 404
    assert response.get_json() == {"error": "Job not found"}
