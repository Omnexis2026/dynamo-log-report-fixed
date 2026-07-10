import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found"
    return json.loads(REPORT_PATH.read_text())


def test_report_is_valid_json():
    """Success criterion 1: /app/report.json exists and is valid JSON."""
    report = _load_report()
    assert isinstance(report, dict)


def test_total_requests():
    """Success criterion 2: total_requests equals non-empty line count in the access log."""
    report = _load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IPs."""
    report = _load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 4: top_path is the most frequent request path."""
    report = _load_report()
    assert report["top_path"] == "/index.html"
