"""SUPY OS update and release metadata primitives."""

from .release_manifest import ReleaseManifestError, validate_release_manifest

__all__ = ["ReleaseManifestError", "validate_release_manifest"]
