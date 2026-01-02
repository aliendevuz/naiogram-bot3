

import os
import ast
import json


def _extract_from_file(filepath: str):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            src = f.read()
    except Exception:
        return {}

    try:
        tree = ast.parse(src, filename=filepath)
    except Exception:
        return {}

    found = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    name = target.id
                    if name.startswith("_"):
                        val = node.value
                        # Python 3.8+: ast.Constant for strings
                        if isinstance(val, ast.Constant) and isinstance(val.value, str):
                            found[name.lstrip("_")] = val.value
                        # older ast.Str
                        elif hasattr(ast, "Str") and isinstance(val, ast.Str):
                            found[name.lstrip("_")] = val.s
    return found


def collect_i18n(path="src/view"):
    """Scan `path` for page.py files, extract module-level names starting with '_' assigned to string literals,
    group them by parent folder name and write the result to
    `src/res/i18n/default/default.json`.

    The output structure is { "page_folder_name": { "key": "value" } }
    Existing `default.json` will be replaced with the current extracted structure (added/removed/edited keys
    will be reflected), and the file is written with UTF-8 (emoji preserved).
    """

    extracted = {}

    for root, dirs, files in os.walk(path):
        if "page.py" in files:
            fp = os.path.join(root, "page.py")
            page_vals = _extract_from_file(fp)
            if page_vals:
                page_name = os.path.basename(root)
                extracted[page_name] = page_vals

    out_dir = os.path.join("src", "res", "i18n", "default")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "default.json")

    # Write the extracted structure to default.json (replace existing contents).
    try:
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(extracted, f, ensure_ascii=False, indent=4)
    except Exception as e:
        raise

    return extracted


if __name__ == "__main__":
    import argparse
    import sys

    parser = argparse.ArgumentParser(
        description="Collect i18n strings from page.py files under a view path"
    )
    parser.add_argument(
        "path",
        nargs="?",
        default="src/view",
        help="Root path to scan for page.py files (default: src/view)",
    )
    args = parser.parse_args()

    try:
        result = collect_i18n(args.path)
    except Exception as e:
        print(f"Error collecting i18n: {e}", file=sys.stderr)
        sys.exit(1)

    total_pages = len(result)
    total_keys = sum(len(v) for v in result.values())
    print(f"Collected {total_keys} keys from {total_pages} pages")
    print("Wrote src/res/i18n/default/default.json")
