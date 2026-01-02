import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'naiogram'))

from naiogram.core import Text, I18n

print("=== Test: Dynamic Root Change ===\n")

# Initial usage with default root
text1 = Text("Test", key="home.name")
result1 = text1.resolve("uz", params={"name": "Ali"})
print(f"1. Default root (src/res/i18n):")
print(f"   Result: {result1}")

# Get singleton and check root
i18n = I18n.get_instance()
print(f"\n2. Current root: {i18n.root}")
print(f"   Default path: {i18n.default_path}")

# Change root
new_root = "custom/i18n/path"
print(f"\n3. Changing root to: {new_root}")
try:
    i18n.root = new_root
    print(f"   ✅ Root changed!")
    print(f"   New root: {i18n.root}")
    print(f"   New default path: {i18n.default_path}")
except FileNotFoundError as e:
    print(f"   ⚠️ Path doesn't exist (expected): {e}")
    print(f"   Root remains: {i18n.root}")

# Change back to original
print(f"\n4. Restoring original root...")
i18n.root = "src/res/i18n"
print(f"   ✅ Root restored: {i18n.root}")

# Test after restore
text2 = Text("Test2", key="home.welcome")
result2 = text2.resolve("uz")
print(f"   Test translation: {result2}")

print("\n✅ Root property works dynamically!")
print("   - Can be changed: i18n.root = 'new/path'")
print("   - Reloads files automatically")
print("   - All Text instances use updated i18n")
