"""Test nested i18n structure with collect and fix scripts."""

import json
import os
import sys
from pathlib import Path

# Add naiogram to path
sys.path.insert(0, 'naiogram')

from naiogram.scripts.collect import collect_i18n
from naiogram.scripts.fix import fix_i18n


def test_nested_structure():
    """Test that collect and fix work with nested folders."""
    print("=" * 60)
    print("Testing Nested I18n Structure")
    print("=" * 60)
    
    # Test 1: Collect i18n
    print("\n1. Testing collect_i18n()")
    print("-" * 60)
    
    result = collect_i18n("src/view")
    
    # Verify structure
    assert "admin" in result, "admin folder not found in result"
    assert "home" in result["admin"], "admin.home not found in result"
    assert "name" in result["admin"]["home"], "admin.home.name not found"
    assert "number" in result["admin"]["home"], "admin.home.number not found"
    
    print(f"✅ Collected nested structure:")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
    # Test 2: Verify default.json
    print("\n2. Testing default.json file")
    print("-" * 60)
    
    with open("src/res/i18n/default/default.json", "r", encoding="utf-8") as f:
        default_data = json.load(f)
    
    assert "admin" in default_data
    assert "home" in default_data["admin"]
    assert default_data["admin"]["home"]["name"] == "Ismim"
    assert default_data["admin"]["home"]["number"] == "phone: {number}"
    
    print("✅ default.json structure verified:")
    print(json.dumps(default_data, indent=2, ensure_ascii=False))
    
    # Test 3: Fix i18n
    print("\n3. Testing fix_i18n()")
    print("-" * 60)
    
    fix_i18n("src/view")
    
    # Test 4: Verify fixed.py
    print("\n4. Testing fixed.py file")
    print("-" * 60)
    
    fixed_path = Path("src/view/admin/home/fixed.py")
    assert fixed_path.exists(), f"fixed.py not created at {fixed_path}"
    
    with open(fixed_path, "r", encoding="utf-8") as f:
        fixed_content = f.read()
    
    # Verify keys are correct
    assert 'key="admin.home.name"' in fixed_content, "admin.home.name key not found"
    
    print("✅ fixed.py content verified:")
    print(fixed_content)
    
    # Test 5: Test nested structure with deeper levels
    print("\n5. Testing deeper nesting support")
    print("-" * 60)
    
    # Create test structure: src/view/admin/settings/user/page.py
    test_deep_path = Path("src/view/admin/settings/user")
    test_deep_path.mkdir(parents=True, exist_ok=True)
    
    test_page_content = '''from naiogram.core import Text

_title = "User Settings"
_description = "Manage your account"

class UserSettingsActivity:
    def __init__(self):
        self.layout = {
            Text(_title),
            Text(_description)
        }
'''
    
    with open(test_deep_path / "page.py", "w", encoding="utf-8") as f:
        f.write(test_page_content)
    
    # Collect and fix
    result = collect_i18n("src/view")
    fix_i18n("src/view")
    
    # Verify
    assert "admin" in result
    assert "settings" in result["admin"]
    assert "user" in result["admin"]["settings"]
    assert "title" in result["admin"]["settings"]["user"]
    
    print(f"✅ Deep nested structure verified:")
    print(json.dumps(result["admin"]["settings"]["user"], indent=2, ensure_ascii=False))
    
    # Verify fixed.py with correct keys
    fixed_deep = test_deep_path / "fixed.py"
    with open(fixed_deep, "r", encoding="utf-8") as f:
        fixed_deep_content = f.read()
    
    assert 'key="admin.settings.user.title"' in fixed_deep_content
    assert 'key="admin.settings.user.description"' in fixed_deep_content
    
    print("✅ Deep fixed.py keys verified:")
    print(f"  - admin.settings.user.title")
    print(f"  - admin.settings.user.description")
    
    # Cleanup test files
    import shutil
    if (Path("src/view/admin/settings")).exists():
        shutil.rmtree("src/view/admin/settings")
    
    print("\n" + "=" * 60)
    print("✅ All nested structure tests passed!")
    print("=" * 60)


if __name__ == "__main__":
    try:
        test_nested_structure()
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
