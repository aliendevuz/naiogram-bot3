import json
import os
from typing import Tuple


def _merge_default_into_lang(default, lang):
    """Recursively produce a new structure that contains exactly the keys from `default`.
    For scalar values, keep `lang` value if present, otherwise use `default`.
    For dict values, recurse.
    """
    if isinstance(default, dict):
        res = {}
        for k, v in default.items():
            lv = None
            if isinstance(lang, dict):
                lv = lang.get(k)
            res[k] = _merge_default_into_lang(v, lv)
        return res
    else:
        # scalar (string)
        if lang is None:
            return default
        # if lang is dict (mismatch), prefer default
        if isinstance(lang, dict):
            return default
        return lang


def convert_language(lang: str, default_path: str = "src/res/i18n/default/default.json") -> Tuple[int, int, int]:
    """Convert/merge `default.json` into a language file named `{lang}.json` next to it.

    Behavior:
    - If `{lang}.json` does not exist, create it with the same structure as `default.json`.
    - If it exists, add keys present in default but missing in lang (copied from default),
      remove keys that are no longer present in default, and keep existing translated values unchanged.

    Returns a tuple (added, removed, kept)
    """
    default_dir = os.path.dirname(default_path)
    lang_path = os.path.join(default_dir, f"{lang}.json")

    if not os.path.exists(default_path):
        raise FileNotFoundError(f"default.json not found at {default_path}")

    with open(default_path, "r", encoding="utf-8") as f:
        default = json.load(f)

    if os.path.exists(lang_path):
        with open(lang_path, "r", encoding="utf-8") as f:
            try:
                lang_data = json.load(f)
            except Exception:
                lang_data = {}
    else:
        lang_data = {}

    # Build merged result from default keys, preferring existing lang values
    merged = _merge_default_into_lang(default, lang_data)

    # Compute stats
    def _count(d):
        if not isinstance(d, dict):
            return 1
        return sum(_count(v) for v in d.values())

    total_default = _count(default)
    total_merged = _count(merged)
    total_existing = _count(lang_data) if lang_data else 0

    # added = keys present in merged but not in existing
    added = max(0, total_merged - total_existing)
    # removed = keys present in existing but not in default
    removed = max(0, total_existing - total_default)
    # kept = keys that existed before and remain
    kept = max(0, total_existing - removed)

    # Write merged file
    with open(lang_path, "w", encoding="utf-8") as f:
        json.dump(merged, f, ensure_ascii=False, indent=4)

    return added, removed, kept


if __name__ == "__main__":
    import sys
    import argparse

    parser = argparse.ArgumentParser(description="Convert default.json into a language file")
    parser.add_argument("lang", help="Language code (e.g. uz)")
    parser.add_argument("--default", default="src/res/i18n/default/default.json", help="Path to default.json")
    args = parser.parse_args()

    try:
        added, removed, kept = convert_language(args.lang, args.default)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

    print(f"Wrote {args.lang}.json — added={added} removed={removed} kept={kept}")
