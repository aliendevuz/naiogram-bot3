"""Test InlineKeyboard and ReplyKeyboard complete structures"""

from naiogram.core import (
    InlineButton, ReplyButton,
    InlineRow, ReplyRow,
    InlineKeyboard, ReplyKeyboard,
    Layout, List
)
import json

print("=== Testing InlineKeyboard - Simple ===\n")

# Simple inline keyboard with 2 rows
keyboard1 = InlineKeyboard([
    InlineRow([
        InlineButton("Option 1", callback_data="opt1"),
        InlineButton("Option 2", callback_data="opt2")
    ]),
    InlineRow([
        InlineButton("Back", callback_data="back", key="buttons.back")
    ])
])

result1 = keyboard1.resolve('uz')
print("Simple inline keyboard:")
print(json.dumps(result1, indent=2, ensure_ascii=False))

print("\n=== Testing InlineKeyboard - With i18n ===\n")

# Keyboard with translations
keyboard2 = InlineKeyboard([
    InlineRow([
        InlineButton("Yes", callback_data="yes"),
        InlineButton("No", callback_data="no")
    ]),
    InlineRow([
        InlineButton("Back", callback_data="back", key="buttons.back"),
        InlineButton("Main Menu", callback_data="menu", key="buttons.main_menu")
    ])
])

result2_uz = keyboard2.resolve('uz')
print("With i18n (UZ):")
print(json.dumps(result2_uz, indent=2, ensure_ascii=False))

result2_en = keyboard2.resolve('en')
print("\nWith i18n (EN):")
print(json.dumps(result2_en, indent=2, ensure_ascii=False))

print("\n=== Testing InlineKeyboard - From Layout ===\n")

# Keyboard from Layout
keyboard3 = InlineKeyboard([
    Layout([
        InlineRow([
            InlineButton("Confirm", callback_data="confirm", key="buttons.confirm"),
            InlineButton("Cancel", callback_data="cancel", key="buttons.cancel")
        ]),
        InlineRow([
            InlineButton("Settings", callback_data="settings", key="buttons.settings")
        ])
    ])
])

result3 = keyboard3.resolve('uz')
print("From Layout:")
print(json.dumps(result3, indent=2, ensure_ascii=False))

print("\n=== Testing InlineKeyboard - From List ===\n")

# Keyboard from numbered List of rows
keyboard4 = InlineKeyboard([
    List([
        Layout([InlineRow([
            InlineButton("Item", callback_data=f"item_{i}")
        ])]) for i in range(1, 4)
    ], numbered=True)
])

result4 = keyboard4.resolve('uz')
print("From numbered List:")
print(json.dumps(result4, indent=2, ensure_ascii=False))

print("\n=== Testing ReplyKeyboard - Simple ===\n")

# Simple reply keyboard
keyboard5 = ReplyKeyboard([
    ReplyRow([
        ReplyButton("Menu"),
        ReplyButton("Help")
    ]),
    ReplyRow([
        ReplyButton("Settings"),
        ReplyButton("Exit")
    ])
])

result5 = keyboard5.resolve('uz')
print("Simple reply keyboard:")
print(json.dumps(result5, indent=2, ensure_ascii=False))

print("\n=== Testing ReplyKeyboard - With i18n ===\n")

# Keyboard with translations
keyboard6 = ReplyKeyboard([
    ReplyRow([
        ReplyButton("Main Menu", key="buttons.main_menu"),
        ReplyButton("Settings", key="buttons.settings")
    ]),
    ReplyRow([
        ReplyButton("Back", key="buttons.back")
    ])
])

result6_uz = keyboard6.resolve('uz')
print("With i18n (UZ):")
print(json.dumps(result6_uz, indent=2, ensure_ascii=False))

result6_en = keyboard6.resolve('en')
print("\nWith i18n (EN):")
print(json.dumps(result6_en, indent=2, ensure_ascii=False))

print("\n=== Testing ReplyKeyboard - Options ===\n")

# One-time keyboard
keyboard7 = ReplyKeyboard([
    ReplyRow([
        ReplyButton("Yes"),
        ReplyButton("No")
    ])
], one_time_keyboard=True, resize_keyboard=True)

result7 = keyboard7.resolve('uz')
print("One-time keyboard:")
print(json.dumps(result7, indent=2, ensure_ascii=False))

print("\n=== Testing ReplyKeyboard - Special buttons ===\n")

# Keyboard with special request buttons
keyboard8 = ReplyKeyboard([
    ReplyRow([
        ReplyButton("Share Contact", request_contact=True),
        ReplyButton("Share Location", request_location=True)
    ]),
    ReplyRow([
        ReplyButton("Back", key="buttons.back")
    ])
], resize_keyboard=True)

result8 = keyboard8.resolve('uz')
print("With special buttons:")
print(json.dumps(result8, indent=2, ensure_ascii=False))

print("\n=== Testing Visibility ===\n")

# Hidden keyboard
keyboard9 = InlineKeyboard([
    InlineRow([
        InlineButton("Hidden", callback_data="hidden")
    ])
], visible=False)

result9 = keyboard9.resolve('uz')
print(f"Hidden keyboard: {result9}")

# Keyboard with hidden rows
keyboard10 = InlineKeyboard([
    InlineRow([
        InlineButton("Visible 1", callback_data="v1")
    ]),
    InlineRow([
        InlineButton("Hidden", callback_data="h")
    ], visible=False),
    InlineRow([
        InlineButton("Visible 2", callback_data="v2")
    ])
])

result10 = keyboard10.resolve('uz')
print(f"\nKeyboard with hidden row:")
print(json.dumps(result10, indent=2, ensure_ascii=False))

print("\n=== Testing Complex Structure ===\n")

# Very complex keyboard with Layout, List, Numbers
keyboard11 = InlineKeyboard([
    # Title row
    InlineRow([
        InlineButton("🛍 Product Catalog", callback_data="catalog")
    ]),
    # Product list (numbered)
    List([
        Layout([InlineRow([
            InlineButton("iPhone", callback_data="prod_1"),
            InlineButton("$999", callback_data="price_1")
        ])]),
        Layout([InlineRow([
            InlineButton("Samsung", callback_data="prod_2"),
            InlineButton("$899", callback_data="price_2")
        ])])
    ], numbered=True),
    # Action row
    InlineRow([
        InlineButton("Back", callback_data="back", key="buttons.back"),
        InlineButton("Main Menu", callback_data="menu", key="buttons.main_menu")
    ])
])

result11 = keyboard11.resolve('uz')
print("Complex catalog keyboard:")
print(json.dumps(result11, indent=2, ensure_ascii=False))

print("\n=== Testing Real-world Example ===\n")

# Realistic product selection keyboard
product_keyboard = InlineKeyboard([
    InlineRow([
        InlineButton("📱 Electronics", callback_data="cat_electronics"),
        InlineButton("👕 Clothing", callback_data="cat_clothing")
    ]),
    InlineRow([
        InlineButton("🏠 Home", callback_data="cat_home"),
        InlineButton("📚 Books", callback_data="cat_books")
    ]),
    InlineRow([
        InlineButton("🔍 Search", callback_data="search"),
        InlineButton("🛒 Cart (3)", callback_data="cart")
    ]),
    InlineRow([
        InlineButton("⚙️ Settings", callback_data="settings", key="buttons.settings")
    ])
])

result_product = product_keyboard.resolve('uz')
print("Product selection keyboard:")
print(json.dumps(result_product, indent=2, ensure_ascii=False))

# Realistic main menu reply keyboard
main_menu_keyboard = ReplyKeyboard([
    ReplyRow([
        ReplyButton("📱 Products"),
        ReplyButton("🛒 My Cart")
    ]),
    ReplyRow([
        ReplyButton("📦 My Orders"),
        ReplyButton("⭐ Favorites")
    ]),
    ReplyRow([
        ReplyButton("⚙️ Settings", key="buttons.settings"),
        ReplyButton("ℹ️ Help")
    ])
], resize_keyboard=True)

result_menu = main_menu_keyboard.resolve('uz')
print("\nMain menu reply keyboard:")
print(json.dumps(result_menu, indent=2, ensure_ascii=False))

print("\n✅ All InlineKeyboard and ReplyKeyboard tests passed!")
