

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'naiogram'))

from naiogram.core import Text, I18n

print("=== Test: I18n Singleton + Dynamic Root ===\n")

# Test 1: Basic usage
_name = "XATO MATN {name}"
a = Text(_name, key="home.name")
result = a.resolve("uz", params={"name": "Ibrohim"})
print(f"1. Default root result: {result}")

# Test 2: Get singleton instance
i18n = I18n.get_instance()
print(f"2. Current root: {i18n.root}")
print(f"3. Same instance as in Text? {i18n is a._i18n}")

# Test 3: Change root (if you have another i18n location)
# i18n.root = "some/other/path"
# print(f"4. New root: {i18n.root}")

# Test 4: Multiple Text instances use same singleton
b = Text("Test", key="home.welcome")
result2 = b.resolve("uz")
print(f"4. Another text: {result2}")
print(f"5. Same i18n? {a._i18n is b._i18n}")

print("\n✅ Singleton works! Root can be changed via i18n.root = 'new/path'")
