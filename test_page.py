"""Test Page class - complete message template."""

import json
import sys
sys.path.insert(0, 'naiogram')

from naiogram.core import (
    Page, Text, Layout, List,
    InlineButton, InlineRow, InlineKeyboard,
    ReplyButton, ReplyRow, ReplyKeyboard,
    Dots, Numbers
)


def test_simple_text_page():
    """Test page with only text."""
    print("\n1. Simple Text Page")
    print("-" * 50)
    
    page = Page(
        layout=Text("Welcome to the bot!")
    )
    
    message = page.render('uz')
    print(json.dumps(message, indent=2, ensure_ascii=False))
    
    assert "text" in message
    assert message["text"] == "Welcome to the bot!"
    print("✅ Simple text page works")


def test_page_with_inline_keyboard():
    """Test page with text and inline keyboard."""
    print("\n2. Page with Inline Keyboard")
    print("-" * 50)
    
    page = Page(
        layout=Layout([
            Text("Choose an option:"),
            Text("Current balance: ${balance}")
        ], separator="\n\n"),
        inline_keyboard=InlineKeyboard([
            InlineRow([
                InlineButton("Deposit", callback_data="deposit"),
                InlineButton("Withdraw", callback_data="withdraw")
            ]),
            InlineRow([
                InlineButton("Back", callback_data="back")
            ])
        ])
    )
    
    message = page.render('uz', state={"balance": 1000})
    print(json.dumps(message, indent=2, ensure_ascii=False))
    
    assert "text" in message
    assert "1000" in message["text"]
    assert "inline_keyboard" in message
    assert len(message["inline_keyboard"]) == 2
    print("✅ Page with inline keyboard works")


def test_page_with_reply_keyboard():
    """Test page with text and reply keyboard."""
    print("\n3. Page with Reply Keyboard")
    print("-" * 50)
    
    page = Page(
        layout=Text("Main Menu"),
        reply_keyboard=ReplyKeyboard([
            ReplyRow([
                ReplyButton("🏠 Home"),
                ReplyButton("⚙️ Settings")
            ]),
            ReplyRow([
                ReplyButton("📞 Share Contact", request_contact=True)
            ])
        ], resize_keyboard=True)
    )
    
    message = page.render('uz')
    print(json.dumps(message, indent=2, ensure_ascii=False))
    
    assert "text" in message
    assert "reply_keyboard" in message
    assert message["reply_keyboard"]["resize_keyboard"] == True
    print("✅ Page with reply keyboard works")


def test_full_page():
    """Test page with all components."""
    print("\n4. Full Page (Layout + Inline + Reply)")
    print("-" * 50)
    
    page = Page(
        layout=Layout([
            Text("🏪 Product Catalog"),
            Text(""),
            List([
                Text("Laptop - $999"),
                Text("Phone - $699"),
                Text("Tablet - $499")
            ], numbered=True, offset=1)
        ]),
        inline_keyboard=InlineKeyboard([
            InlineRow([
                InlineButton("View Details", callback_data="details"),
                InlineButton("Add to Cart", callback_data="cart")
            ]),
            InlineRow([
                InlineButton("Back to Menu", callback_data="menu")
            ])
        ]),
        reply_keyboard=ReplyKeyboard([
            ReplyRow([
                ReplyButton("🏠 Home"),
                ReplyButton("📦 Orders")
            ])
        ])
    )
    
    message = page.render('en')
    print(json.dumps(message, indent=2, ensure_ascii=False))
    
    assert "text" in message
    assert "inline_keyboard" in message
    assert "reply_keyboard" in message
    assert "Laptop" in message["text"]
    print("✅ Full page with all components works")


def test_page_with_state():
    """Test page with dynamic state."""
    print("\n5. Page with Dynamic State")
    print("-" * 50)
    
    page = Page(
        layout=Layout([
            Text("👤 User Profile"),
            Text(""),
            Text("Name: {name}"),
            Text("Balance: ${balance}"),
            Text("Level: {level}")
        ]),
        inline_keyboard=InlineKeyboard([
            InlineRow([
                InlineButton("Edit Profile", callback_data="edit"),
                InlineButton("Back", callback_data="back")
            ])
        ])
    )
    
    state = {
        "name": "Ali",
        "balance": 5000,
        "level": "Premium"
    }
    
    message = page.render('uz', state=state)
    print(json.dumps(message, indent=2, ensure_ascii=False))
    
    assert "Ali" in message["text"]
    assert "5000" in message["text"]
    assert "Premium" in message["text"]
    print("✅ Page with dynamic state works")


def test_page_with_complex_layout():
    """Test page with complex nested layout."""
    print("\n6. Page with Complex Layout")
    print("-" * 50)
    
    page = Page(
        layout=Layout([
            Text("📊 Dashboard"),
            Text(""),
            Layout([
                Text("📈 Statistics:"),
                List([
                    Text("Total users: {users}"),
                    Text("Active today: {active}"),
                    Text("Revenue: ${revenue}")
                ], prefix="  • ")
            ]),
            Text(""),
            Layout([
                Text("🎯 Quick Actions:"),
                Numbers([
                    Text("Create report"),
                    Text("Export data"),
                    Text("View analytics")
                ])
            ])
        ]),
        inline_keyboard=InlineKeyboard([
            InlineRow([
                InlineButton("Refresh", callback_data="refresh"),
                InlineButton("Settings", callback_data="settings")
            ])
        ])
    )
    
    state = {
        "users": 1250,
        "active": 342,
        "revenue": 15000
    }
    
    message = page.render('uz', state=state)
    print(json.dumps(message, indent=2, ensure_ascii=False))
    
    assert "1250" in message["text"]
    assert "342" in message["text"]
    assert "15000" in message["text"]
    print("✅ Complex layout page works")


def test_page_visibility():
    """Test page with conditional visibility."""
    print("\n7. Page with Conditional Visibility")
    print("-" * 50)
    
    page = Page(
        layout=Layout([
            Text("Welcome!"),
            Text("You are an admin.", visible=False),
            Text("Regular user mode.")
        ]),
        inline_keyboard=InlineKeyboard([
            InlineRow([
                InlineButton("Admin Panel", callback_data="admin", visible=False),
                InlineButton("Home", callback_data="home")
            ])
        ])
    )
    
    message = page.render('uz')
    print(json.dumps(message, indent=2, ensure_ascii=False))
    
    # Admin button should be hidden
    assert "admin" not in json.dumps(message)
    assert len(message["inline_keyboard"][0]) == 1
    print("✅ Visibility filtering works")


def test_empty_page():
    """Test empty page."""
    print("\n8. Empty Page")
    print("-" * 50)
    
    page = Page()
    message = page.render('uz')
    print(json.dumps(message, indent=2, ensure_ascii=False))
    
    assert message == {}
    print("✅ Empty page works")


def test_page_repr():
    """Test page __repr__."""
    print("\n9. Page __repr__")
    print("-" * 50)
    
    page1 = Page()
    print(f"Empty: {repr(page1)}")
    assert repr(page1) == "Page(empty)"
    
    page2 = Page(layout=Text("Hello"))
    print(f"With layout: {repr(page2)}")
    assert repr(page2) == "Page(layout)"
    
    page3 = Page(
        layout=Text("Hello"),
        inline_keyboard=InlineKeyboard([])
    )
    print(f"With layout + inline: {repr(page3)}")
    assert repr(page3) == "Page(layout, inline_keyboard)"
    
    page4 = Page(
        layout=Text("Hello"),
        inline_keyboard=InlineKeyboard([]),
        reply_keyboard=ReplyKeyboard([])
    )
    print(f"Full: {repr(page4)}")
    assert repr(page4) == "Page(layout, inline_keyboard, reply_keyboard)"
    
    print("✅ Page __repr__ works")


if __name__ == "__main__":
    print("=" * 50)
    print("Testing Page Class")
    print("=" * 50)
    
    test_simple_text_page()
    test_page_with_inline_keyboard()
    test_page_with_reply_keyboard()
    test_full_page()
    test_page_with_state()
    test_page_with_complex_layout()
    test_page_visibility()
    test_empty_page()
    test_page_repr()
    
    print("\n" + "=" * 50)
    print("✅ All Page tests passed!")
    print("=" * 50)
