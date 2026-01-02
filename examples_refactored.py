"""
Refactored Examples - Activity manages visibility, View is pure presentation
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'naiogram'))

from naiogram.core import Text, I18n, ViewBuilder


print("=" * 60)
print("ARCHITECTURE DEMO: Separation of Concerns")
print("=" * 60)

print("""
OLD (BAD) ARCHITECTURE:
- View has visible_if lambda
- View knows about state structure  ❌
- View makes decisions  ❌

NEW (GOOD) ARCHITECTURE:
- View is pure presentation (only rendering)  ✅
- Activity manages state and visibility logic  ✅
- ViewBuilder bridges Activity and Views  ✅
""")


print("=" * 60)
print("EXAMPLE 1: Product Page with Activity Pattern")
print("=" * 60)

# Mock i18n variables
_products_header = "📦 Products"
_empty_msg = "No products available"
_product_item = "• {name} - ${price}"
_prev_btn = "⏮️ Previous"
_next_btn = "Next ⏭️"

# Pure views (no business logic)
header = Text(_products_header, key="products.header")
empty = Text(_empty_msg, key="products.empty")
product_template = Text(_product_item, key="products.item")
prev_btn = Text(_prev_btn, key="buttons.prev")
next_btn = Text(_next_btn, key="buttons.next")


class ProductsActivity:
    """Activity manages state and decides what to show."""
    
    def __init__(self):
        self.state = {
            "offset": 0,
            "amount": 5,
            "products": [
                {"name": "iPhone", "price": 1500},
                {"name": "Xiaomi", "price": 700},
                {"name": "Samsung", "price": 900},
                {"name": "Nokia", "price": 100},
                {"name": "Huawei", "price": 800},
                {"name": "OnePlus", "price": 1200},
            ]
        }
    
    def render(self, lang: str) -> str:
        """Render page based on current state."""
        
        # Create builder with current state
        builder = ViewBuilder(self.state)
        
        # Always show header
        builder.add(header)
        
        # Show empty message OR product list
        if len(self.state["products"]) == 0:
            builder.add(empty)
        else:
            # Product list is not a view - it's dynamically generated
            pass
        
        # Pagination buttons (conditional)
        builder.add_if(
            prev_btn,
            condition=lambda s: s.get("offset", 0) > 0
        )
        builder.add_if(
            next_btn,
            condition=lambda s: (
                s.get("offset", 0) + s.get("amount", 0) < len(s.get("products", []))
            )
        )
        
        # Render views
        parts = [header.resolve(lang)]
        
        # Render products manually (dynamic list)
        products = self.state["products"]
        offset = self.state["offset"]
        amount = self.state["amount"]
        
        if not products:
            parts.append(empty.resolve(lang))
        else:
            for p in products[offset:offset+amount]:
                parts.append(product_template.resolve(lang, params=p))
        
        # Add buttons if visible
        buttons = []
        if builder.add_if(prev_btn, lambda s: s.get("offset", 0) > 0).get_visible():
            buttons.append(prev_btn.resolve(lang))
        
        visible = ViewBuilder(self.state)
        visible.add_if(
            next_btn,
            condition=lambda s: (
                s.get("offset", 0) + s.get("amount", 0) < len(s.get("products", []))
            )
        )
        if visible.get_visible():
            buttons.append(next_btn.resolve(lang))
        
        if buttons:
            parts.append("\n" + " | ".join(buttons))
        
        return "\n".join(parts)
    
    def next_page(self):
        """Activity method to navigate."""
        off = self.state["offset"]
        amt = self.state["amount"]
        if off + amt < len(self.state["products"]):
            self.state["offset"] = off + amt
    
    def prev_page(self):
        """Activity method to navigate."""
        off = self.state["offset"]
        amt = self.state["amount"]
        if off - amt >= 0:
            self.state["offset"] = off - amt


# Demo
activity = ProductsActivity()

print("\n--- Page 1 ---")
print(activity.render('uz'))

activity.next_page()
print("\n--- Page 2 (after next) ---")
print(activity.render('uz'))

activity.prev_page()
print("\n--- Page 1 (after prev) ---")
print(activity.render('uz'))


print("\n" + "=" * 60)
print("EXAMPLE 2: Admin Panel with Role-Based Visibility")
print("=" * 60)

_admin_title = "⚙️ Admin Panel"
_user_title = "👤 User Panel"
_stats = "📊 Statistics"
_settings = "⚙️ Settings"

admin_title = Text(_admin_title, key="admin.title")
user_title = Text(_user_title, key="user.title")
stats = Text(_stats, key="menu.stats")
settings = Text(_settings, key="menu.settings")


class DashboardActivity:
    """Activity that shows different views based on user role."""
    
    def __init__(self, user_role: str):
        self.state = {
            "role": user_role,
            "is_admin": user_role == "admin"
        }
    
    def render(self, lang: str) -> str:
        builder = ViewBuilder(self.state)
        
        # Title depends on role
        if self.state["is_admin"]:
            builder.add(admin_title)
        else:
            builder.add(user_title)
        
        # Settings always visible
        builder.add(settings)
        
        # Stats only for admin
        builder.add_if(
            stats,
            condition=lambda s: s.get("is_admin", False)
        )
        
        return builder.render_joined(lang, separator="\n")


# Demo
print("\n--- Regular User ---")
user_dashboard = DashboardActivity("user")
print(user_dashboard.render('uz'))

print("\n--- Admin User ---")
admin_dashboard = DashboardActivity("admin")
print(admin_dashboard.render('uz'))


print("\n" + "=" * 60)
print("EXAMPLE 3: ViewBuilder Chaining")
print("=" * 60)

_title = "Welcome"
_subtitle = "Choose an option"
_option1 = "Option 1"
_option2 = "Option 2 (Premium)"
_option3 = "Option 3 (Admin)"

title = Text(_title)
subtitle = Text(_subtitle)
opt1 = Text(_option1)
opt2 = Text(_option2)
opt3 = Text(_option3)

state = {
    "is_premium": True,
    "is_admin": False
}

# Fluent API
result = (ViewBuilder(state)
    .add(title)
    .add(subtitle)
    .add(opt1)
    .add_if(opt2, lambda s: s.get("is_premium", False))
    .add_if(opt3, lambda s: s.get("is_admin", False))
    .render_joined('uz', separator="\n"))

print("\nPremium user (not admin):")
print(result)

print("\n" + "=" * 60)
print("✅ Architecture Benefits:")
print("=" * 60)
print("""
1. SEPARATION: View doesn't know about business logic
2. TESTABILITY: Can test views and logic independently
3. REUSABILITY: Same view, different conditions in different activities
4. MAINTAINABILITY: Change logic without touching presentation
5. SCALABILITY: Easy to add new conditions without modifying views
""")
