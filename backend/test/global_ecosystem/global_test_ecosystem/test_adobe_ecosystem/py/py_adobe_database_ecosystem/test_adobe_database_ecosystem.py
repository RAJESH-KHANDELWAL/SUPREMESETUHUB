from pathlib import Path

def test_adobe_database_scaffold_inventory_is_explicit():
    root = Path(__file__).resolve().parents[7] / "backend/database/global_ecosystem/global_database_ecosystem/adobe_database_ecosystem"
    expected = {"adobe_acrobat_sign_database_ecosystem","adobe_commerce_database_ecosystem","adobe_creative_cloud_assets_database_ecosystem","adobe_experience_platform_database_ecosystem","adobe_firefly_services_database_ecosystem","adobe_oauth_identity_database_ecosystem","adobe_pdf_services_database_ecosystem","adobe_video_frameio_database_ecosystem"}
    actual = {p.name for p in root.iterdir() if p.is_dir()}
    assert actual == expected
    assert all((root / name / ".gitkeep").is_file() for name in expected)

def test_adobe_database_scaffold_does_not_claim_runtime():
    root = Path(__file__).resolve().parents[7] / "backend/database/global_ecosystem/global_database_ecosystem/adobe_database_ecosystem"
    assert not (root / "manager.py").exists()
