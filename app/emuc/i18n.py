"""Traductions FR/EN avec repli automatique sur l'anglais."""

from __future__ import annotations

import json
from typing import Any

from . import paths

LANG = "fr"
LANG_NAMES = {"fr": "Français", "en": "English"}
_LANGS_DIR = paths.APP_DIR / "langs"
_CACHE: dict[str, dict[str, str]] = {}


def available_languages() -> dict[str, str]:
    """Langues réellement présentes dans ``app/langs``."""
    found: dict[str, str] = {}
    for code, name in LANG_NAMES.items():
        if (_LANGS_DIR / f"{code}.json").is_file():
            found[code] = name
    return found


def _load(lang: str) -> dict[str, str]:
    if lang not in _CACHE:
        try:
            data: Any = json.loads((_LANGS_DIR / f"{lang}.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            data = {}
        _CACHE[lang] = {
            str(key): str(value) for key, value in data.items() if not str(key).startswith("_")
        }
    return _CACHE[lang]


def set_language(lang: str) -> str:
    global LANG
    LANG = lang if lang in available_languages() else "fr"
    _load(LANG)
    return LANG


def T(key: str, **fmt: Any) -> str:
    """Chaîne traduite, avec repli anglais puis clé brute."""
    value = _load(LANG).get(key) or _load("en").get(key) or key
    if fmt:
        try:
            return value.format(**fmt)
        except (KeyError, IndexError):
            return value
    return value


def _L(fr: str, en: str) -> str:
    """Choix direct entre deux variantes (textes dynamiques des plugins)."""
    return fr if LANG == "fr" else en
