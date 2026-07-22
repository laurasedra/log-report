"""Verifier for dynamo/log-report.

Each test names the numbered success criterion from instruction.md that it
checks. The fixture log /app/access.log contains 6 request lines from 3
distinct client IPs, and /index.html is requested more often than any other
path.
"""

import json
from pathlib import Path

import pytest

REPORT = Path("/app/report.json")

EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


@pytest.fixture(scope="module")
def report():
    """Parsed contents of /app/report.json, shared by the value assertions."""
    assert REPORT.is_file(), "/app/report.json was not created"
    return json.loads(REPORT.read_text())


def is_int(value):
    """True for a real integer; bool is a subclass of int and is rejected."""
    return isinstance(value, int) and not isinstance(value, bool)


def test_report_is_valid_json():
    """Criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT.is_file(), "/app/report.json was not created"
    try:
        json.loads(REPORT.read_text())
    except json.JSONDecodeError as exc:
        pytest.fail(f"/app/report.json is not valid JSON: {exc}")


def test_report_has_exactly_the_required_keys(report):
    """Criterion 2: top-level object has exactly the three required keys."""
    assert isinstance(report, dict), (
        f"top-level JSON value is {type(report).__name__}, expected an object"
    )
    assert set(report) == {"total_requests", "unique_ips", "top_path"}, (
        f"expected exactly total_requests, unique_ips, top_path; got {sorted(report)}"
    )


def test_total_requests_matches_log(report):
    """Criterion 3: total_requests equals the number of request lines in the log."""
    value = report["total_requests"]
    assert is_int(value), f"total_requests is {type(value).__name__}, expected an integer"
    assert value == EXPECTED_TOTAL_REQUESTS, (
        f"total_requests is {value}, expected {EXPECTED_TOTAL_REQUESTS}"
    )


def test_unique_ips_matches_log(report):
    """Criterion 4: unique_ips equals the number of distinct client IPs in the log."""
    value = report["unique_ips"]
    assert is_int(value), f"unique_ips is {type(value).__name__}, expected an integer"
    assert value == EXPECTED_UNIQUE_IPS, (
        f"unique_ips is {value}, expected {EXPECTED_UNIQUE_IPS}"
    )


def test_top_path_matches_log(report):
    """Criterion 5: top_path equals the most frequently requested path in the log."""
    value = report["top_path"]
    assert isinstance(value, str), f"top_path is {type(value).__name__}, expected a string"
    assert value == EXPECTED_TOP_PATH, f"top_path is {value!r}, expected {EXPECTED_TOP_PATH!r}"
