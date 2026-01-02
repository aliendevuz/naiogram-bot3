"""
View & Text Examples - Real usage scenarios
"""

from naiogram.core import View, Text, I18n


print("=" * 60)
print("EXAMPLE 1: Simple page with translations")
print("=" * 60)

# Mock i18n variables (would be auto-collected from _name format)
_welcome = "Welcome"
_description = "This is a simple bot"
_start_button = "🚀 Start"

# Create views
header = Text(_welcome, key="home.welcome")
desc = Text(_description, key="home.description")
btn = Text(_start_button, key="buttons.start")

# Setup i18n
i18n = I18n()
header.set_i18n(i18n)
desc.set_i18n(i18n)
btn.set_i18n(i18n)

# Render for Uzbek user
print("\nUzbek user sees:")
print(header.resolve('uz'))
print(desc.resolve('uz'))
print(btn.resolve('uz'))


print("\n" + "=" * 60)
print("EXAMPLE 2: Dynamic content with state formatting")
print("=" * 60)

_user_greeting = "Hello, {name}! You have {count} messages."

greeting = Text(_user_greeting, key="profile.greeting")

user_state = {
    "name": "Ali",
    "count": 5
}

print("\nFormatted text:")
print(greeting.resolve('uz', state=user_state))


print("\n" + "=" * 60)
print("EXAMPLE 3: Conditional visibility (pagination)")
print("=" * 60)

_prev_btn = "⏮️ Previous"
_next_btn = "Next ⏭️"
_page_info = "Page {current} of {total}"

prev_button = Text(
    _prev_btn,
    key="buttons.prev",
    visible_if=lambda s: s.get("page", 1) > 1
)

next_button = Text(
    _next_btn,
    key="buttons.next",
    visible_if=lambda s: s.get("page", 1) < s.get("total_pages", 1)
)

page_info = Text(_page_info, key="pagination.info")

# Page 1 of 3
state_p1 = {"page": 1, "total_pages": 3, "current": 1, "total": 3}
print(f"\nPage 1:")
print(f"  Info: {page_info.resolve('uz', state_p1)}")
print(f"  Prev visible: {prev_button.is_visible(state_p1)}")
print(f"  Next visible: {next_button.is_visible(state_p1)}")

# Page 2 of 3
state_p2 = {"page": 2, "total_pages": 3, "current": 2, "total": 3}
print(f"\nPage 2:")
print(f"  Info: {page_info.resolve('uz', state_p2)}")
print(f"  Prev visible: {prev_button.is_visible(state_p2)}")
print(f"  Next visible: {next_button.is_visible(state_p2)}")

# Page 3 of 3
state_p3 = {"page": 3, "total_pages": 3, "current": 3, "total": 3}
print(f"\nPage 3:")
print(f"  Info: {page_info.resolve('uz', state_p3)}")
print(f"  Prev visible: {prev_button.is_visible(state_p3)}")
print(f"  Next visible: {next_button.is_visible(state_p3)}")


print("\n" + "=" * 60)
print("EXAMPLE 4: Admin-only content")
print("=" * 60)

_admin_panel = "⚙️ Admin Panel"
_settings = "Settings"

admin_menu = Text(
    _admin_panel,
    key="admin.panel",
    visible_if=lambda s: s.get("is_admin", False)
)

settings = Text(_settings, key="menu.settings")

# Regular user
user_state = {"is_admin": False}
print("\nRegular user sees:")
print(f"  Settings: {settings.resolve('uz')}")
print(f"  Admin panel: {admin_menu.is_visible(user_state)}")

# Admin user
admin_state = {"is_admin": True}
print("\nAdmin user sees:")
print(f"  Settings: {settings.resolve('uz')}")
print(f"  Admin panel: {admin_menu.is_visible(admin_state)} → {admin_menu.resolve('uz', admin_state)}")


print("\n" + "=" * 60)
print("EXAMPLE 5: Product list with empty state")
print("=" * 60)

_products_header = "Available products:"
_empty_message = "No products available"
_product_item = "• {name} - ${price}"

header = Text(_products_header, key="products.header")

empty_msg = Text(
    _empty_message,
    key="products.empty",
    visible_if=lambda s: len(s.get("products", [])) == 0
)

product_text = Text(_product_item, key="products.item")

# With products
state_with_products = {
    "products": [
        {"name": "iPhone", "price": 1500},
        {"name": "Xiaomi", "price": 700}
    ]
}

print("\nWith products:")
print(header.resolve('uz'))
print(f"Empty message visible: {empty_msg.is_visible(state_with_products)}")
for p in state_with_products["products"]:
    print(product_text.resolve('uz', state=p))

# Without products
state_empty = {"products": []}

print("\nWithout products:")
print(header.resolve('uz'))
print(f"Empty message visible: {empty_msg.is_visible(state_empty)}")
if empty_msg.is_visible(state_empty):
    print(empty_msg.resolve('uz'))


print("\n" + "=" * 60)
print("✅ All examples completed!")
print("=" * 60)
