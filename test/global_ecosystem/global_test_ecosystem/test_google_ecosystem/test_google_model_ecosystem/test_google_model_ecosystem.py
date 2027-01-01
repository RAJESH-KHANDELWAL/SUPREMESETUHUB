"""Check the model Python route in this layer."""
from pathlib import Path
from runpy import run_path


def test_google_model_ecosystem() -> None:
    check = run_path(str(Path(__file__).resolve().parents[1] / "test_google_ecosystem.py"))["check"]
    check("model", "backend/model/global_ecosystem/global_model_ecosystem/google_model_ecosystem/models.py", "test_google_model_ecosystem.py")


if __name__ == "__main__":
    test_google_model_ecosystem()
