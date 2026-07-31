from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

import yaml

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
MANIFEST_PATH = REPOSITORY_ROOT / "artifacts" / "manifest.yaml"


def load_manifest(path: Path = MANIFEST_PATH) -> dict[str, Any]:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as artifact:
        for chunk in iter(lambda: artifact.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_manifest(manifest: dict[str, Any], root: Path = REPOSITORY_ROOT) -> list[str]:
    errors: list[str] = []
    release = manifest.get("release", {})
    base_model = manifest.get("base_model", {})
    required_release_fields = ("name", "version", "source_training_run")
    for field in required_release_fields:
        if not release.get(field) or release[field] == "pending":
            errors.append(f"release.{field} must be recorded")
    if release.get("distribution_approved") is not True:
        errors.append("release.distribution_approved must be true")
    for field in ("identifier", "revision", "license", "attribution"):
        if not base_model.get(field) or base_model[field] == "pending":
            errors.append(f"base_model.{field} must be recorded")
    datasets = manifest.get("datasets", [])
    if not datasets:
        errors.append("at least one attributed dataset is required")
    for index, dataset in enumerate(datasets):
        for field in ("name", "source_url", "license", "attribution"):
            if not dataset.get(field):
                errors.append(f"datasets[{index}].{field} must be recorded")
    for index, artifact in enumerate(manifest.get("artifacts", [])):
        artifact_path = root / artifact.get("path", "")
        if not artifact_path.exists():
            errors.append(f"artifacts[{index}].path is missing: {artifact_path}")
            continue
        if artifact.get("sha256") != sha256(artifact_path):
            errors.append(f"artifacts[{index}].sha256 does not match {artifact_path.name}")
    if not manifest.get("artifacts"):
        errors.append("at least one model artifact is required")
    return errors


def main() -> None:
    errors = validate_manifest(load_manifest())
    if errors:
        raise SystemExit("\n".join(errors))
    print("Model release manifest is complete.")