"""
Test View and Text classes (refactored - no visibility in View)
"""

# Mock i18n variables (these would be auto-collected)
_welcome = "Welcome"
_bye = "Goodbye"
_user_info = "User: {name}, Age: {age}"
_product = "Product - {name}, price - {price} 💲"

# Test without building package
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'naiogram'))

from naiogram.core.view import View
from naiogram.core.text import Text
from naiogram.core.i18n import I18n
from naiogram.core.builder import ViewBuilder


def test_basic_text():
    print("=== Test 1: Basic Text (no key) ===")
    text = Text("Hello World")
    result = text.resolve('uz')
    print(f"Result: {result}")
    assert result == "Hello World"
    print("✓ Passed\n")


def test_text_with_key():
    print("=== Test 2: Text with i18n key ===")
    
    # Create i18n instance
    i18n = I18n()
    
    # Create text with key
    text = Text(_welcome, key="home.welcome")
    text.set_i18n(i18n)
    
    # Resolve for different languages
    uz_text = text.resolve('uz')
    print(f"UZ: {uz_text}")
    
    ru_text = text.resolve('ru')
    print(f"RU: {ru_text}")
    
    print("✓ Passed\n")


def test_text_with_params_formatting():
    print("=== Test 3: Text with params (string formatting) ===")
    
    # Text template with placeholders
    text = Text(_user_info, key="profile.info")
    
    # Params are just for {placeholder} formatting, NOT business state
    params = {
        "name": "Ali",
        "age": 25
    }
    
    result = text.resolve('uz', params=params)
    print(f"Result: {result}")
    assert "Ali" in result
    assert "25" in result
    print("✓ Passed\n")


def test_visibility_condition():
    print("=== Test 4: Visibility with ViewBuilder (Activity layer) ===")
    
    # Text is pure - no visibility logic
    admin_text = Text("Admin Panel")
    user_text = Text("User Panel")
    
    # Activity manages visibility using ViewBuilder
    state_user = {"is_admin": False}
    builder_user = ViewBuilder(state_user)
    builder_user.add(user_text)
    builder_user.add_if(admin_text, condition=lambda s: s.get("is_admin", False))
    
    visible_user = builder_user.get_visible()
    print(f"User sees {len(visible_user)} views: {[v.value for v in visible_user]}")
    assert len(visible_user) == 1
    assert visible_user[0].value == "User Panel"
    
    # Admin state
    state_admin = {"is_admin": True}
    builder_admin = ViewBuilder(state_admin)
    builder_admin.add(user_text)
    builder_admin.add_if(admin_text, condition=lambda s: s.get("is_admin", False))
    
    visible_admin = builder_admin.get_visible()
    print(f"Admin sees {len(visible_admin)} views: {[v.value for v in visible_admin]}")
    assert len(visible_admin) == 2
    
    print("✓ Passed\n")


def test_pagination_buttons():
    print("=== Test 5: Pagination with ViewBuilder ===")
    
    _prev = "⏮️ Previous"
    _next = "Next ⏭️"
    
    # Buttons are pure views
    prev_btn = Text(_prev, key="buttons.prev")
    next_btn = Text(_next, key="buttons.next")
    
    # State: first page (offset=0, 5 items per page, 12 total)
    state = {
        "offset": 0,
        "amount": 5,
        "items": list(range(12))
    }
    
    # Activity decides visibility
    builder = ViewBuilder(state)
    builder.add_if(
        prev_btn,
        condition=lambda s: s.get("offset", 0) > 0
    )
    builder.add_if(
        next_btn,
        condition=lambda s: (
            s.get("offset", 0) + s.get("amount", 0) < len(s.get("items", []))
        )
    )
    
    print(f"Page 1:")
    visible = builder.get_visible()
    print(f"  Visible buttons: {len(visible)}")
    assert len(visible) == 1  # Only next
    assert visible[0].value == _next
    
    # State: middle page (offset=5)
    state["offset"] = 5
    builder = ViewBuilder(state)
    builder.add_if(
        prev_btn,
        condition=lambda s: s.get("offset", 0) > 0
    )
    builder.add_if(
        next_btn,
        condition=lambda s: (
            s.get("offset", 0) + s.get("amount", 0) < len(s.get("items", []))
        )
    )
    
    print(f"\nPage 2:")
    visible = builder.get_visible()
    print(f"  Visible buttons: {len(visible)}")
    assert len(visible) == 2  # Both prev and next
    
    # State: last page (offset=10)
    state["offset"] = 10
    builder = ViewBuilder(state)
    builder.add_if(
        prev_btn,
        condition=lambda s: s.get("offset", 0) > 0
    )
    builder.add_if(
        next_btn,
        condition=lambda s: (
            s.get("offset", 0) + s.get("amount", 0) < len(s.get("items", []))
        )
    )
    
    print(f"\nPage 3 (last):")
    visible = builder.get_visible()
    print(f"  Visible buttons: {len(visible)}")
    assert len(visible) == 1  # Only prev
    assert visible[0].value == _prev
    
    print("✓ Passed\n")


def test_mock_preview():
    print("=== Test 6: Mock preview with ViewBuilder ===")
    
    _products = "All products:\\n\\n"
    _empty = "Sorry, no products left :("
    
    # Pure views
    products_header = Text(_products, key="products.header")
    empty_message = Text(_empty, key="products.empty")
    
    # Mock state with products
    state_with_items = {
        "items": [
            {"name": "iPhone", "price": 1500},
            {"name": "Xiaomi", "price": 700}
        ]
    }
    
    # Activity builds layout
    builder = ViewBuilder(state_with_items)
    builder.add(products_header)
    builder.add_if(
        empty_message,
        condition=lambda s: len(s.get("items", [])) == 0
    )
    
    print("State with products:")
    rendered = builder.render_joined('uz')
    print(f"  Rendered: {rendered[:50]}...")
    assert _empty not in rendered
    
    # Mock state without products
    state_empty = {"items": []}
    
    builder = ViewBuilder(state_empty)
    builder.add(products_header)
    builder.add_if(
        empty_message,
        condition=lambda s: len(s.get("items", [])) == 0
    )
    
    print("\nState without products:")
    rendered = builder.render_joined('uz')
    print(f"  Rendered: {rendered}")
    assert _empty in rendered
    
    print("✓ Passed\n")


if __name__ == "__main__":
    print("Testing View and Text classes\n")
    print("=" * 50)
    
    try:
        test_basic_text()
        test_text_with_key()
        test_text_with_params_formatting()
        test_visibility_condition()
        test_pagination_buttons()
        test_mock_preview()
        
        print("=" * 50)
        print("✅ All tests passed!")
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
