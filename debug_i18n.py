"""Debug i18n loading for buttons"""

from naiogram.core.i18n import I18n

i18n = I18n.get_instance()

print(f"I18n root: {i18n.root}")
print()

# Test direct i18n.get()
print("=== Testing i18n.get() directly ===")
print(f"buttons.back (en): {i18n.get('en', 'buttons.back')}")
print(f"buttons.back (uz): {i18n.get('uz', 'buttons.back')}")
print(f"buttons.back (ru): {i18n.get('ru', 'buttons.back')}")
print()

print(f"buttons.main_menu (en): {i18n.get('en', 'buttons.main_menu')}")
print(f"buttons.main_menu (uz): {i18n.get('uz', 'buttons.main_menu')}")
print(f"buttons.main_menu (ru): {i18n.get('ru', 'buttons.main_menu')}")
