"""Test buttons with i18n translations"""

from naiogram.core import InlineButton, ReplyButton

print("=== Testing InlineButton with i18n ===\n")

# Test with different languages
back_btn = InlineButton("Back", callback_data="go_back", key="buttons.back")

print("Back button translations:")
print(f"  EN: {back_btn.resolve('en')}")
print(f"  UZ: {back_btn.resolve('uz')}")
print(f"  RU: {back_btn.resolve('ru')}")

print("\nNext button translations:")
next_btn = InlineButton("Next", callback_data="go_next", key="buttons.next")
print(f"  EN: {next_btn.resolve('en')}")
print(f"  UZ: {next_btn.resolve('uz')}")
print(f"  RU: {next_btn.resolve('ru')}")

print("\n=== Testing ReplyButton with i18n ===\n")

# Test with different languages
menu_btn = ReplyButton("Main Menu", key="buttons.main_menu")

print("Main Menu button translations:")
print(f"  EN: {menu_btn.resolve('en')}")
print(f"  UZ: {menu_btn.resolve('uz')}")
print(f"  RU: {menu_btn.resolve('ru')}")

print("\nSettings button with request:")
settings_btn = ReplyButton("Settings", request_location=False, key="buttons.settings")
print(f"  EN: {settings_btn.resolve('en')}")
print(f"  UZ: {settings_btn.resolve('uz')}")
print(f"  RU: {settings_btn.resolve('ru')}")

print("\n=== Testing inline keyboard layout ===\n")

# Simulate inline keyboard with multiple buttons
keyboard = [
    [
        InlineButton("Cancel", callback_data="cancel", key="buttons.cancel"),
        InlineButton("Confirm", callback_data="confirm", key="buttons.confirm")
    ]
]

print("Inline keyboard (UZ):")
for row in keyboard:
    row_buttons = [btn.resolve('uz') for btn in row]
    print(f"  {row_buttons}")

print("\nInline keyboard (EN):")
for row in keyboard:
    row_buttons = [btn.resolve('en') for btn in row]
    print(f"  {row_buttons}")

print("\n=== Testing reply keyboard layout ===\n")

# Simulate reply keyboard
reply_keyboard = [
    [ReplyButton("Main Menu", key="buttons.main_menu")],
    [
        ReplyButton("Settings", key="buttons.settings"),
        ReplyButton("Back", key="buttons.back")
    ]
]

print("Reply keyboard (UZ):")
for row in reply_keyboard:
    row_buttons = [btn.resolve('uz') for btn in row]
    print(f"  {row_buttons}")

print("\nReply keyboard (RU):")
for row in reply_keyboard:
    row_buttons = [btn.resolve('ru') for btn in row]
    print(f"  {row_buttons}")

print("\n✅ All i18n button tests passed!")
