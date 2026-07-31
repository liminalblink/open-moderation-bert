from pathlib import Path

from model_release.validate import sha256, validate_manifest


def test_incomplete_manifest_cannot_be_released() -> None:
    errors = validate_manifest({"release": {}, "base_model": {}, "datasets": [], "artifacts": []})
    assert "release.distribution_approved must be true" in errors
    assert "at least one attributed dataset is required" in errors


def test_complete_manifest_with_checksum_passes(tmp_path: Path) -> None:
    artifact = tmp_path / "weights.safetensors"
    artifact.write_bytes(b"test-weights")
    manifest = {
        "release": {"name": "example", "version": "0.1.0", "distribution_approved": True, "source_training_run": "run-1"},
        "base_model": {"identifier": "example-base", "revision": "abc", "license": "MIT", "attribution": "Example"},
        "datasets": [{"name": "example", "source_url": "https://example.com", "license": "MIT", "attribution": "Example"}],
        "artifacts": [{"path": "weights.safetensors", "sha256": sha256(artifact)}],
    }
    assert validate_manifest(manifest, tmp_path) == []