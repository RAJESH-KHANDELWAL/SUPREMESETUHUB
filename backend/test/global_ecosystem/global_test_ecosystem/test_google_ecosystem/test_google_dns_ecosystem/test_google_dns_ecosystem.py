"""Check the dns Python route in this layer."""
from pathlib import Path
from runpy import run_path


def test_google_dns_ecosystem() -> None:
    check = run_path(str(Path(__file__).resolve().parents[1] / "test_google_ecosystem.py"))["check"]
    check("dns", "backend/dns/global_ecosystem/global_dns_ecosystem/google_dns/service.py", "test_google_dns_ecosystem.py")


if __name__ == "__main__":
    test_google_dns_ecosystem()
