"""Fail-closed raw-session status overlay admission helper.

This helper is intentionally research-only. It does not fetch, parse, or mutate
NSE data and is not wired into the production selector or collector.
"""
from __future__ import annotations

from pathlib import Path
import json


def load_overlay(path: str | Path) -> dict:
    with open(path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    if data.get("schema") != "PRECISION-WIRES-RAW-SESSION-STATUS-OVERLAY-v1":
        raise ValueError("unsupported overlay schema")
    if data.get("mode") != "APPEND_ONLY_FAIL_CLOSED":
        raise ValueError("overlay must be append-only and fail-closed")
    return data


def raw_session_admission(entry: dict, overlay: dict) -> dict:
    """Resolve only raw-byte admission; retain original entry unchanged."""
    overrides = {item["file"]: item for item in overlay.get("entries", [])}
    filename = entry.get("source_file") or entry.get("file")
    if filename in overrides:
        item = overrides[filename]
        return {
            "file": filename,
            "effective_status": item["overlay_status"],
            "admission": "BLOCK",
            "status_source": "PART32_APPEND_ONLY_OVERLAY",
            "historical_status_preserved": entry.get("qa_status"),
            "reason": "original raw bytes were not retrieved; expected hash is reference-only",
        }
    return {
        "file": filename,
        "effective_status": entry.get("qa_status", "UNKNOWN"),
        "admission": "REQUIRES_EXISTING_SOURCE_ACCEPTANCE",
        "status_source": "SOURCE_RECORD",
        "historical_status_preserved": entry.get("qa_status"),
        "reason": "no overlay entry; no new PASS is inferred",
    }


def rolling_window_raw_gate(entries: list[dict], overlay: dict) -> dict:
    resolved = [raw_session_admission(item, overlay) for item in entries]
    blocked = [item["file"] for item in resolved if item["admission"] == "BLOCK"]
    return {
        "status": "BLOCKED" if blocked else "NO_OVERLAY_BLOCK",
        "blocked_files": blocked,
        "resolved": resolved,
    }
