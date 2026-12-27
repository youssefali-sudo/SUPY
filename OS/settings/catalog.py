"""Read-only settings catalog loader and validator for SUPY OS."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

_ALLOWED_OWNERS = {"supy_settings", "ubuntu_touch_platform", "supy_platform"}
_ALLOWED_OPERATIONS = {"delegate_platform_settings", "platform_supported_preference", "read_only_platform_status", "planned_signed_ota_flow"}
_ALLOWED_SENSITIVITY = {"normal", "protected", "critical"}
_ALLOWED_OFFLINE = {"show_cached_state", "show_unavailable_state", "show_local_state", "fully_available", "show_last_verified_state", "show_offline_message"}

class SettingsCatalogError(ValueError):
    """Raised when the settings catalog is malformed or unsafe."""

def validate_catalog(data: Any) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise SettingsCatalogError("catalog must be a JSON object")
    if data.get("schemaVersion") != "1.0.0":
        raise SettingsCatalogError("schemaVersion must be 1.0.0")
    if data.get("status") not in {"proposed", "active"}:
        raise SettingsCatalogError("status must be proposed or active")
    categories = data.get("categories")
    if not isinstance(categories, list) or not categories:
        raise SettingsCatalogError("categories must be a non-empty list")
    category_ids, item_ids, normalized = set(), set(), []
    for category in categories:
        if not isinstance(category, dict):
            raise SettingsCatalogError("each category must be an object")
        cid = category.get("id")
        if not isinstance(cid, str) or not cid.strip():
            raise SettingsCatalogError("category id must be a non-empty string")
        if cid in category_ids:
            raise SettingsCatalogError(f"duplicate category id: {cid}")
        category_ids.add(cid)
        for field in ("title", "titleEn", "icon"):
            if not isinstance(category.get(field), str) or not category[field].strip():
                raise SettingsCatalogError(f"category {cid}: {field} is required")
        if category.get("offline") not in _ALLOWED_OFFLINE:
            raise SettingsCatalogError(f"category {cid}: invalid offline policy")
        items = category.get("items")
        if not isinstance(items, list) or not items:
            raise SettingsCatalogError(f"category {cid}: items must be non-empty")
        normalized_items = []
        for item in items:
            if not isinstance(item, dict):
                raise SettingsCatalogError(f"category {cid}: item must be an object")
            iid = item.get("id")
            if not isinstance(iid, str) or not iid.strip():
                raise SettingsCatalogError(f"category {cid}: item id is required")
            if iid in item_ids:
                raise SettingsCatalogError(f"duplicate setting id: {iid}")
            item_ids.add(iid)
            for field in ("title", "capability"):
                if not isinstance(item.get(field), str) or not item[field].strip():
                    raise SettingsCatalogError(f"setting {iid}: {field} is required")
            owner, operation = item.get("owner"), item.get("operation")
            if owner not in _ALLOWED_OWNERS:
                raise SettingsCatalogError(f"setting {iid}: unsupported owner")
            if operation not in _ALLOWED_OPERATIONS:
                raise SettingsCatalogError(f"setting {iid}: unsupported operation")
            if item.get("sensitivity") not in _ALLOWED_SENSITIVITY:
                raise SettingsCatalogError(f"setting {iid}: invalid sensitivity")
            if item.get("offline") not in _ALLOWED_OFFLINE:
                raise SettingsCatalogError(f"setting {iid}: invalid offline policy")
            if owner == "supy_settings" and operation != "platform_supported_preference":
                raise SettingsCatalogError(f"setting {iid}: SUPY-owned preference has invalid operation")
            if owner == "supy_platform" and operation != "planned_signed_ota_flow":
                raise SettingsCatalogError(f"setting {iid}: SUPY platform operation is not approved")
            if owner == "ubuntu_touch_platform" and operation not in {"delegate_platform_settings", "read_only_platform_status"}:
                raise SettingsCatalogError(f"setting {iid}: invalid Ubuntu Touch bridge operation")
            normalized_items.append(dict(item))
        entry = dict(category)
        entry["items"] = normalized_items
        normalized.append(entry)
    result = dict(data)
    result["categories"] = normalized
    return result

def load_catalog(path: str | Path) -> dict[str, Any]:
    try:
        raw = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise SettingsCatalogError(f"cannot read valid UTF-8 JSON catalog: {exc}") from exc
    return validate_catalog(raw)

def find_setting(catalog: dict[str, Any], setting_id: str) -> dict[str, Any] | None:
    for category in catalog["categories"]:
        for item in category["items"]:
            if item["id"] == setting_id:
                return {"category": category["id"], **item}
    return None
