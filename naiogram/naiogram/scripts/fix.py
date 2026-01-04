"""
Fix script - Auto-add i18n keys to Text() calls.

Converts page.py to fixed.py by adding key parameter to Text() calls.
"""

import re
import os
from pathlib import Path
from typing import List


def find_view_pages(base_path: str = "src/view") -> List[Path]:
    """Find all page.py files in view directory.
    
    Args:
        base_path: Base view directory path
        
    Returns:
        List of Path objects to page.py files
    """
    base = Path(base_path)
    if not base.exists():
        return []
    
    pages = []
    for root, dirs, files in os.walk(base):
        if "page.py" in files:
            pages.append(Path(root) / "page.py")
    
    return pages


def fix_text_calls(content: str, key_prefix: str) -> tuple[str, int]:
    """Add key parameter to Text() calls.
    
    Args:
        content: Original file content
        key_prefix: Key prefix (e.g., "home" or "admin.home")
        
    Returns:
        Tuple of (fixed_content, count_of_changes)
    """
    count = 0
    
    def replace_text(match):
        nonlocal count
        var_name = match.group(1)  # e.g., "_welcome"
        clean_name = var_name.lstrip('_')  # e.g., "welcome"
        key = f"{key_prefix}.{clean_name}"
        count += 1
        return f'Text({var_name}, key="{key}")'
    
    # Pattern: Text(_variable) where variable starts with underscore
    pattern = r'Text\((_\w+)\)'
    fixed_content = re.sub(pattern, replace_text, content)
    
    return fixed_content, count


def extract_activity_classes(content: str) -> List[str]:
    """Extract Activity class names from content.
    
    Args:
        content: File content
        
    Returns:
        List of class names ending with 'Activity' (e.g., ["HomeActivity"])
    """
    pattern = r'^class\s+(\w+Activity)\s*[:(]'
    classes = []
    
    for line in content.split('\n'):
        match = re.match(pattern, line.strip())
        if match:
            classes.append(match.group(1))
    
    return classes


def generate_fixed_file(page_path: Path, key_prefix: str) -> tuple[str, int]:
    """Generate fixed.py content by adding keys to Text() calls.
    
    Args:
        page_path: Path to original page.py
        key_prefix: Key prefix for i18n (e.g., "home" or "admin.home")
        
    Returns:
        Tuple of (generated content, count of changes)
    """
    # Read original file
    with open(page_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Fix Text() calls
    fixed_content, count = fix_text_calls(content, key_prefix)
    
    return fixed_content, count


def update_init_file(view_folder: Path, activity_classes: List[str]):
    """Update __init__.py to import Activity classes from fixed instead of page.
    
    Args:
        view_folder: Path to view folder (e.g., src/view/home)
        activity_classes: List of Activity class names to import
    """
    init_path = view_folder / "__init__.py"
    
    if not activity_classes:
        return
    
    # Generate import statement
    import_line = f"from .fixed import {', '.join(activity_classes)}\n"
    
    # Write to __init__.py
    with open(init_path, 'w', encoding='utf-8') as f:
        f.write(import_line)


def get_key_prefix_from_path(page_path: Path, base_path: str = "src/view") -> str:
    """Get key prefix from page path.
    
    Converts file path to dot-notation key prefix.
    
    Examples:
        src/view/home/page.py → home
        src/view/admin/home/page.py → admin.home
        src/view/admin/settings/user/page.py → admin.settings.user
    
    Args:
        page_path: Path to page.py file
        base_path: Base view directory path
        
    Returns:
        Dot-notation key prefix
    """
    # Get relative path from base
    rel_path = page_path.parent.relative_to(Path(base_path))
    
    # Convert path to dot notation
    # PosixPath or WindowsPath parts → dot notation
    key_prefix = ".".join(rel_path.parts)
    
    return key_prefix


def fix_i18n(base_path: str = "src/view"):
    """Main function to fix all page.py files.
    
    Args:
        base_path: Base view directory path
    """
    pages = find_view_pages(base_path)
    
    if not pages:
        print(f"❌ No page.py files found in {base_path}")
        return
    
    print(f"📝 Found {len(pages)} page.py file(s)")
    print()
    
    total_changes = 0
    
    for page_path in pages:
        # Get key prefix from relative path
        # e.g., "admin.home" for src/view/admin/home/page.py
        key_prefix = get_key_prefix_from_path(page_path, base_path)
        
        print(f"Processing: {page_path}")
        print(f"  Key prefix: {key_prefix}")
        
        # Read original content
        with open(page_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Extract Activity classes
        activity_classes = extract_activity_classes(content)
        
        if not activity_classes:
            print(f"  ⚠️  No Activity classes found")
            print()
            continue
        
        print(f"  ✓ Found {len(activity_classes)} Activity class(es): {', '.join(activity_classes)}")
        
        # Generate fixed.py
        fixed_content, count = generate_fixed_file(page_path, key_prefix)
        
        if count == 0:
            print(f"  ⚠️  No Text() calls to fix")
            print()
            continue
        
        fixed_path = page_path.parent / "fixed.py"
        
        with open(fixed_path, 'w', encoding='utf-8') as f:
            f.write(fixed_content)
        
        total_changes += count
        print(f"  ✓ Fixed {count} Text() call(s)")
        print(f"  ✓ Created: {fixed_path}")
        
        # Update __init__.py with Activity classes
        update_init_file(page_path.parent, activity_classes)
        print(f"  ✓ Updated: {page_path.parent / '__init__.py'}")
        print()
    
    print(f"✅ Processed {len(pages)} file(s), {total_changes} Text() call(s) fixed")
    return len(pages)  # Return number of processed files


if __name__ == "__main__":
    fix_i18n()
