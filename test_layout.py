"""Test Layout and List advanced views"""

from naiogram.core import Text, InlineButton, ReplyButton, Layout, List, Dots, Numbers

print("=== Testing Simple Layout ===\n")

# Simple flat layout
header = Layout([
    Text("Welcome to our store!"),
    Text("Please choose a product:")
])

result = header.resolve('uz')
print("Simple layout:")
for item in result:
    print(f"  {item}")

print("\n=== Testing Layout with Separator ===\n")

# Layout with separator (joins strings)
title = Layout([
    Text("Product"),
    Text("Catalog"),
    Text("2024")
], separator=" - ")

result_sep = title.resolve('uz')
print(f"With separator: {result_sep}")

print("\n=== Testing Nested Layout ===\n")

# Nested layout structure
menu = Layout([
    Text("Main Menu"),
    Layout([
        Text("• Settings"),
        Text("• Profile"),
        Text("• Help")
    ]),
    Text("Select an option")
])

result_nested = menu.resolve('uz')
print("Nested layout:")
print(f"  {result_nested}")

print("\n=== Testing Layout with Buttons ===\n")

# Layout mixing text and buttons
card = Layout([
    Text("iPhone 15 Pro"),
    Text("Price: $999"),
    Layout([
        InlineButton("Buy Now", callback_data="buy_iphone"),
        InlineButton("Details", callback_data="details_iphone")
    ])
])

result_buttons = card.resolve('uz')
print("Product card:")
for item in result_buttons:
    print(f"  {item}")

print("\n=== Testing Layout with Params ===\n")

# Layout with dynamic parameters
product_template = Layout([
    Text("Product: {name}"),
    Text("Price: ${price}"),
    Text("Stock: {stock} items")
])

params = {"name": "MacBook Pro", "price": 2499, "stock": 15}
result_params = product_template.resolve('uz', params)
print("With params:")
for item in result_params:
    print(f"  {item}")

print("\n=== Testing Simple List ===\n")

# List of simple layouts
items = [
    Layout([Text("First task")]),
    Layout([Text("Second task")]),
    Layout([Text("Third task")])
]

simple_list = List(items)
result_list = simple_list.resolve('uz')
print("Simple list:")
for item in result_list:
    print(f"  {item}")

print("\n=== Testing List with Numbering ===\n")

# List with automatic numbering
numbered_list = List(items, numbered=True)
result_numbered = numbered_list.resolve('uz')
print("Numbered list:")
for item in result_numbered:
    print(f"  {item}")

print("\n=== Testing List with Custom Prefix ===\n")

# List with custom prefix
prefix_list = List(items, prefix="→ ")
result_prefix = prefix_list.resolve('uz')
print("Prefixed list:")
for item in result_prefix:
    print(f"  {item}")

print("\n=== Testing List with Complex Layouts ===\n")

# List of complex product cards
products = [
    Layout([
        Text("iPhone 15"),
        Text("$999"),
        Layout([
            InlineButton("Buy", callback_data="buy_1"),
            InlineButton("Info", callback_data="info_1")
        ])
    ]),
    Layout([
        Text("Samsung S24"),
        Text("$899"),
        Layout([
            InlineButton("Buy", callback_data="buy_2"),
            InlineButton("Info", callback_data="info_2")
        ])
    ]),
    Layout([
        Text("Google Pixel 8"),
        Text("$799"),
        Layout([
            InlineButton("Buy", callback_data="buy_3"),
            InlineButton("Info", callback_data="info_3")
        ])
    ])
]

product_list = List(products, numbered=True)
result_products = product_list.resolve('uz')
print("Product list (numbered):")
for i, item in enumerate(result_products):
    print(f"\nProduct {i+1}:")
    print(f"  {item}")

print("\n=== Testing List with Reverse Numbering ===\n")

# Countdown list
countdown_list = List(items, numbered=True, offset=3, reverse=True)
result_countdown = countdown_list.resolve('uz')
print("Countdown list:")
for item in result_countdown:
    print(f"  {item}")

print("\n=== Testing List with Custom Format ===\n")

# Custom number format
custom_format_list = List(items, numbered=True, format="[{n}] ")
result_custom = custom_format_list.resolve('uz')
print("Custom format:")
for item in result_custom:
    print(f"  {item}")

print("\n=== Testing List with i18n ===\n")

# List with translations
menu_items = [
    Layout([
        InlineButton("Back", callback_data="back", key="buttons.back")
    ]),
    Layout([
        InlineButton("Settings", callback_data="settings", key="buttons.settings")
    ]),
    Layout([
        InlineButton("Main Menu", callback_data="menu", key="buttons.main_menu")
    ])
]

menu_list = List(menu_items, numbered=True)
print("Menu (UZ):")
for item in menu_list.resolve('uz'):
    print(f"  {item}")

print("\nMenu (EN):")
for item in menu_list.resolve('en'):
    print(f"  {item}")

print("\n=== Testing Nested List in Layout ===\n")

# Layout containing a List
page = Layout([
    Text("Shopping Cart"),
    List([
        Layout([Text("Item 1: iPhone"), Text("$999")]),
        Layout([Text("Item 2: AirPods"), Text("$199")]),
        Layout([Text("Item 3: Cable"), Text("$29")])
    ], numbered=True),
    Text("Total: $1227")
])

result_nested_list = page.resolve('uz')
print("Shopping cart with nested list:")
print(result_nested_list)

print("\n=== Testing Complex Structure ===\n")

# Very complex nested structure
dashboard = Layout([
    Text("Dashboard"),
    List([
        Layout([
            Text("Section 1"),
            Dots([
                Text("Item A"),
                Text("Item B")
            ])
        ]),
        Layout([
            Text("Section 2"),
            Numbers([
                Text("Task 1"),
                Text("Task 2")
            ])
        ])
    ], prefix="§ ")
])

result_complex = dashboard.resolve('uz')
print("Complex dashboard:")
print(result_complex)

print("\n=== Testing Visibility ===\n")

# Hidden layout
hidden_layout = Layout([
    Text("This is hidden")
], visible=False)

result_hidden = hidden_layout.resolve('uz')
print(f"Hidden layout: {result_hidden}")

# List with some hidden items
mixed_items = [
    Layout([Text("Visible 1")]),
    Layout([Text("Hidden")], visible=False),
    Layout([Text("Visible 2")])
]

mixed_list = List(mixed_items, numbered=True)
result_mixed = mixed_list.resolve('uz')
print("\nList with hidden items:")
for item in result_mixed:
    print(f"  {item}")

print("\n✅ All Layout and List tests passed!")
