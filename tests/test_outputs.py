import json
from pathlib import Path

def test_report_exists():
    """Success Criteria 1: The JSON file is successfully created and saved at /app/report.json."""
    assert Path("/app/report.json").exists(), "no report.json found"

def test_total_requests():
    """Success Criteria 2: The key total_requests correctly reflects the total request count."""
    data = json.loads(Path("/app/report.json").read_text())
    assert "total_requests" in data
    assert isinstance(data["total_requests"], int)
    assert data["total_requests"] == 6, f"expected 6 requests, got {data.get('total_requests')}"

def test_unique_ips():
    """Success Criteria 3: The key unique_ips correctly reflects the total unique IP count."""
    data = json.loads(Path("/app/report.json").read_text())
    assert "unique_ips" in data
    assert isinstance(data["unique_ips"], int)
    assert data["unique_ips"] == 3, f"expected 3 unique IPs, got {data.get('unique_ips')}"

def test_top_path():
    """Success Criteria 4: The key top_path correctly identifies the most frequent path."""
    data = json.loads(Path("/app/report.json").read_text())
    assert "top_path" in data
    assert isinstance(data["top_path"], str)
    assert data["top_path"] == "/index.html", f"expected /index.html, got {data.get('top_path')}"