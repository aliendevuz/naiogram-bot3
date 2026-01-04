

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


def _get_relative_path_key(file_path: str, base_path: str) -> str:
    """Convert file path to dot-notation key.
    
    Examples:
        src/view/home/page.py → home
        src/view/admin/home/page.py → admin.home
        src/view/admin/settings/user/page.py → admin.settings.user
    """
    # Get relative path from base
    rel_path = os.path.relpath(os.path.dirname(file_path), base_path)
    
    # Convert path separators to dots
    # Windows: admin\\home → admin.home
    # Unix: admin/home → admin.home
    key = rel_path.replace(os.sep, ".")
    
    # Handle current directory case
    if key == ".":
        return ""
    
    return key


def _set_nested_dict(d: dict, key_path: str, value: dict):
    """Set nested dictionary value using dot-notation key.
    
    Examples:
        d = {}
        _set_nested_dict(d, "admin.home", {"name": "Home"})
        # Result: {"admin": {"home": {"name": "Home"}}}
    """
    if not key_path:
        # Empty key path - shouldn't happen
        return
    
    keys = key_path.split(".")
    current = d
    
    # Navigate/create nested structure
    for key in keys[:-1]:
        if key not in current:
            current[key] = {}
        current = current[key]
    
    # Set the final value
    current[keys[-1]] = value


def collect_i18n(path="src/view"):
    """Scan `path` for page.py files, extract module-level names starting with '_' assigned to string literals,
    group them by relative path and write the result to
    `src/res/i18n/default/default.json`.

    The output structure supports nested folders:
    {
        "home": { "key": "value" },
        "admin": {
            "home": { "key": "value" },
            "settings": { "key": "value" }
        }
    }
    
    Existing `default.json` will be replaced with the current extracted structure (added/removed/edited keys
    will be reflected), and the file is written with UTF-8 (emoji preserved).
    """

    extracted = {}

    for root, dirs, files in os.walk(path):
        if "page.py" in files:
            fp = os.path.join(root, "page.py")
            page_vals = _extract_from_file(fp)
            if page_vals:
                # Get dot-notation key from relative path
                # e.g., "admin.home" for src/view/admin/home/page.py
                key_path = _get_relative_path_key(fp, path)
                
                # Set nested dictionary
                _set_nested_dict(extracted, key_path, page_vals)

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

    # Count total keys recursively
    def count_keys(d):
        count = 0
        for v in d.values():
            if isinstance(v, dict):
                count += count_keys(v)
            else:
                count += 1
        return count
    
    total_keys = count_keys(result)
    
    # Count pages
    def count_pages(d):
        count = 0
        for v in d.values():
            if isinstance(v, dict):
                # Check if this is a leaf dict (contains only string values)
                if all(not isinstance(val, dict) for val in v.values()):
                    count += 1
                else:
                    count += count_pages(v)
        return count
    
    total_pages = count_pages(result)
    
    print(f"✅ Collected {total_keys} keys from {total_pages} pages")
    print(f"📝 Wrote src/res/i18n/default/default.json")
    
    # Show structure
    def show_structure(d, indent=0):
        for k, v in d.items():
            if isinstance(v, dict) and any(isinstance(val, dict) for val in v.values()):
                print("  " * indent + f"📁 {k}/")
                show_structure(v, indent + 1)
            elif isinstance(v, dict):
                key_count = len(v)
                print("  " * indent + f"📄 {k} ({key_count} keys)")
    
    print("\n📂 Structure:")
    show_structure(result)
