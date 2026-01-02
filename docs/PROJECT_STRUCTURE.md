# Naiogram Project Structure

## Overview

Naiogram is a Telegram bot framework built on aiogram with a structured architecture consisting of three main layers:

1. **View Layer** - UI components (Text, Buttons, Keyboards, Layouts)
2. **Page Layer** - Complete message templates
3. **Activity Layer** - Business logic and state management

---

## View System

Views are the building blocks of UI. All views have:
- `visible` parameter for conditional rendering
- `resolve(lang, params)` method that returns rendered content
- I18n support through `key` parameter
- Params support for `{placeholder}` formatting

### Core Views

#### Text
Simple text view with i18n and formatting support.

```python
from naiogram.core import Text

# Simple text
text = Text("Hello, World!")

# With i18n key
text = Text("Welcome!", key="welcome.message")

# With params
text = Text("Hello, {name}!", params={"name": "Ali"})
text.resolve('uz', {"name": "Ali"})  # → "Hello, Ali!"

# With visibility
text = Text("Admin only", visible=False)
text.resolve('uz')  # → None (hidden)
```

### Button Views

#### InlineButton
Inline button with various action types.

```python
from naiogram.core import InlineButton

# With callback data
btn = InlineButton("Click me", callback_data="action_id")

# With URL
btn = InlineButton("Visit", url="https://example.com")

# With i18n
btn = InlineButton("Back", callback_data="back", key="buttons.back")

# Result: {"text": "Back", "callback_data": "back"}
```

**Properties:**
- `callback_data` - Callback data for button
- `url` - URL to open
- `switch_inline_query` - Switch to inline mode
- `switch_inline_query_current_chat` - Switch to inline in current chat
- `pay` - Payment button
- `login_url` - Login URL

#### ReplyButton
Reply keyboard button with special requests.

```python
from naiogram.core import ReplyButton

# Simple button
btn = ReplyButton("Home")

# Request contact
btn = ReplyButton("Share Contact", request_contact=True)

# Request location
btn = ReplyButton("Share Location", request_location=True)

# Request poll
btn = ReplyButton("Create Poll", request_poll={"type": "quiz"})

# With web app
btn = ReplyButton("Open App", web_app={"url": "https://example.com"})
```

### Advanced Views

#### Dots
Adds prefix/suffix to wrapped view's text.

```python
from naiogram.core import Dots, Text, List

# Single view with bullet
view = Dots(Text("Item 1"))
view.resolve('uz')  # → "• Item 1"

# Custom prefix/suffix
view = Dots(Text("Important"), prefix="⚠️ ", suffix=" ⚠️")

# Wrap list items
items = List([
    Dots(Text("First")),
    Dots(Text("Second")),
    Dots(Text("Third"))
])
# Result:
# • First
# • Second
# • Third
```

#### Numbers
Adds sequential numbering to wrapped view's text.

```python
from naiogram.core import Numbers, Text, List

# Auto-numbered list
items = List([
    Numbers(Text("First")),
    Numbers(Text("Second")),
    Numbers(Text("Third"))
])
# Result:
# 1. First
# 2. Second
# 3. Third

# Custom offset
Numbers(Text("Item"), offset=10)  # → "10. Item"

# Reverse numbering
Numbers(Text("Item"), offset=3, reverse=True)  # → "3. Item" (counts down)

# Custom format
Numbers(Text("Item"), format="({n}) ")  # → "(1) Item"
```

### Container Views

#### Layout
Static container for organizing multiple views.

```python
from naiogram.core import Layout, Text

# Simple layout
layout = Layout([
    Text("Title"),
    Text("Description"),
    Text("Footer")
])
layout.resolve('uz')  # → ["Title", "Description", "Footer"]

# With separator
layout = Layout([
    Text("Line 1"),
    Text("Line 2")
], separator="\n\n")
layout.resolve('uz')  # → "Line 1\n\nLine 2"

# Nested layouts
layout = Layout([
    Text("Header"),
    Layout([
        Text("Item 1"),
        Text("Item 2")
    ], separator=", ")
], separator="\n")
# Result: "Header\nItem 1, Item 2"
```

#### List
Dynamic container with numbering/prefix support.

```python
from naiogram.core import List, Text

# Simple list
items = List([
    Text("Apple"),
    Text("Banana"),
    Text("Orange")
])

# With numbering
items = List([
    Text("First"),
    Text("Second"),
    Text("Third")
], numbered=True)
# Result:
# 1. First
# 2. Second
# 3. Third

# With custom offset
items = List([...], numbered=True, offset=10)
# Result:
# 10. First
# 11. Second
# 12. Third

# With prefix (instead of numbers)
items = List([...], prefix="✓ ")
# Result:
# ✓ First
# ✓ Second
# ✓ Third

# Visibility filtering (only counts visible items)
items = List([
    Text("One"),
    Text("Hidden", visible=False),
    Text("Two")
], numbered=True)
# Result:
# 1. One
# 2. Two (not 3!)
```

### Keyboard Views

#### InlineRow
Horizontal row of inline buttons.

```python
from naiogram.core import InlineRow, InlineButton

# Simple row
row = InlineRow([
    InlineButton("Yes", callback_data="yes"),
    InlineButton("No", callback_data="no")
])

# From Layout/List
row = InlineRow(
    Layout([
        InlineButton("Opt 1", callback_data="1"),
        InlineButton("Opt 2", callback_data="2")
    ])
)

# Result: [{"text": "Yes", "callback_data": "yes"}, {...}]
```

**Validation:**
- ✅ Accepts: InlineButton, Layout/List containing InlineButtons
- ❌ Rejects: ReplyButton (raises ValueError)

#### ReplyRow
Horizontal row of reply buttons.

```python
from naiogram.core import ReplyRow, ReplyButton

# Simple row
row = ReplyRow([
    ReplyButton("Home"),
    ReplyButton("Settings")
])

# Result: [{"text": "Home"}, {"text": "Settings"}]
```

**Validation:**
- ✅ Accepts: ReplyButton, Layout/List containing ReplyButtons
- ❌ Rejects: InlineButton (raises ValueError)

#### InlineKeyboard
Complete inline keyboard structure.

```python
from naiogram.core import InlineKeyboard, InlineRow, InlineButton

# Simple keyboard
keyboard = InlineKeyboard([
    InlineRow([
        InlineButton("Button 1", callback_data="1"),
        InlineButton("Button 2", callback_data="2")
    ]),
    InlineRow([
        InlineButton("Back", callback_data="back")
    ])
])

# Result: [[{...}, {...}], [{...}]]

# From Layout/List
keyboard = InlineKeyboard(
    List([
        InlineRow([...]),
        InlineRow([...])
    ])
)

# Complex structure
keyboard = InlineKeyboard([
    List([
        InlineRow([
            InlineButton("Opt 1", callback_data="1"),
            InlineButton("Opt 2", callback_data="2")
        ]),
        InlineRow([
            InlineButton("Opt 3", callback_data="3")
        ])
    ], numbered=True),
    InlineRow([
        InlineButton("Back", callback_data="back")
    ])
])
```

#### ReplyKeyboard
Complete reply keyboard structure.

```python
from naiogram.core import ReplyKeyboard, ReplyRow, ReplyButton

# Simple keyboard
keyboard = ReplyKeyboard([
    ReplyRow([
        ReplyButton("Home"),
        ReplyButton("Settings")
    ]),
    ReplyRow([
        ReplyButton("Share Contact", request_contact=True)
    ])
], resize_keyboard=True)

# Result:
# {
#     "keyboard": [[{...}, {...}], [{...}]],
#     "resize_keyboard": true
# }

# With options
keyboard = ReplyKeyboard(
    [...],
    resize_keyboard=True,
    one_time_keyboard=True,
    selective=False
)
```

**Options:**
- `resize_keyboard` - Resize keyboard to fit buttons
- `one_time_keyboard` - Hide after use
- `selective` - Show only to specific users

---

## Page System

Page is a complete message template that combines all view components. It's NOT a View - it's a higher-level template.

### Basic Page

```python
from naiogram.core import Page, Text

# Simple text page
page = Page(
    layout=Text("Welcome to the bot!")
)

message = page.render('uz')
# → {"text": "Welcome to the bot!"}
```

### Page with Inline Keyboard

```python
from naiogram.core import Page, Layout, Text, InlineKeyboard, InlineRow, InlineButton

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
# → {
#     "text": "Choose an option:\n\nCurrent balance: $1000",
#     "inline_keyboard": [[...], [...]]
# }
```

### Full Page

```python
page = Page(
    layout=Layout([
        Text("🏪 Product Catalog"),
        Text(""),
        List([
            Text("Laptop - $999"),
            Text("Phone - $699"),
            Text("Tablet - $499")
        ], numbered=True)
    ]),
    inline_keyboard=InlineKeyboard([
        InlineRow([
            InlineButton("View Details", callback_data="details"),
            InlineButton("Add to Cart", callback_data="cart")
        ])
    ]),
    reply_keyboard=ReplyKeyboard([
        ReplyRow([
            ReplyButton("🏠 Home"),
            ReplyButton("📦 Orders")
        ])
    ])
)

message = page.render('uz')
# → {
#     "text": "🏪 Product Catalog\n\n1. Laptop - $999\n2. Phone - $699\n3. Tablet - $499",
#     "inline_keyboard": [[...]],
#     "reply_keyboard": {...}
# }
```

### Page with Dynamic State

Page uses state from Activity for dynamic content:

```python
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

# Activity passes its state to page
state = {
    "name": "Ali",
    "balance": 5000,
    "level": "Premium"
}

message = page.render('uz', state=state)
# → {
#     "text": "👤 User Profile\n\nName: Ali\nBalance: $5000\nLevel: Premium",
#     "inline_keyboard": [[...]]
# }
```

### Page Components

A Page can have three components:

1. **layout** - Main message content (Text or Layout)
2. **inline_keyboard** - Optional inline keyboard
3. **reply_keyboard** - Optional reply keyboard

```python
page = Page(
    layout=...,              # Required: main content
    inline_keyboard=...,     # Optional: inline buttons
    reply_keyboard=...       # Optional: reply keyboard
)
```

### Page Rendering

Page renders complete Telegram message structure:

```python
message = page.render(lang, state)

# Returns dict:
{
    "text": "...",                    # Always present if layout exists
    "inline_keyboard": [[...]],       # Present if inline_keyboard exists
    "reply_keyboard": {...}           # Present if reply_keyboard exists
}
```

---

## I18n System

### Singleton Pattern

I18n uses singleton pattern with lazy loading:

```python
from naiogram.core import I18n

# Get singleton instance
i18n = I18n.get_instance()

# Translate key
text = i18n.translate('uz', 'welcome.message')
```

### File Structure

```
src/res/i18n/
├── default/
│   └── default.json          # Source of truth
├── preview/
│   ├── uz.json
│   ├── en.json
│   └── ru.json
└── production/
    ├── uz.json
    ├── en.json
    └── ru.json
```

### Translation Files

**default/default.json** (source):
```json
{
    "welcome": {
        "message": "Welcome to the bot!",
        "greeting": "Hello, {name}!"
    },
    "buttons": {
        "back": "Back",
        "next": "Next",
        "cancel": "Cancel"
    }
}
```

**production/uz.json**:
```json
{
    "welcome": {
        "message": "Botga xush kelibsiz!",
        "greeting": "Salom, {name}!"
    },
    "buttons": {
        "back": "Orqaga",
        "next": "Keyingi",
        "cancel": "Bekor qilish"
    }
}
```

---

## Complete Example

Putting it all together - a complete product catalog page:

```python
from naiogram.core import (
    Page, Layout, List, Text,
    InlineKeyboard, InlineRow, InlineButton,
    ReplyKeyboard, ReplyRow, ReplyButton,
    Numbers
)

# Create page template
catalog_page = Page(
    # Main content
    layout=Layout([
        Text("🏪 {shop_name}"),
        Text(""),
        Text("📦 Available Products:"),
        Text(""),
        List([
            Text("{product_1} - ${price_1}"),
            Text("{product_2} - ${price_2}"),
            Text("{product_3} - ${price_3}")
        ], numbered=True),
        Text(""),
        Text("Total items: {total}")
    ]),
    
    # Inline buttons for actions
    inline_keyboard=InlineKeyboard([
        InlineRow([
            InlineButton("🛒 Add to Cart", callback_data="add_cart"),
            InlineButton("ℹ️ Details", callback_data="details")
        ]),
        InlineRow([
            InlineButton("« Back", callback_data="back", key="buttons.back")
        ])
    ]),
    
    # Reply keyboard for navigation
    reply_keyboard=ReplyKeyboard([
        ReplyRow([
            ReplyButton("🏠 Home", key="buttons.home"),
            ReplyButton("📦 My Orders")
        ]),
        ReplyRow([
            ReplyButton("⚙️ Settings")
        ])
    ], resize_keyboard=True)
)

# Render with state from Activity
state = {
    "shop_name": "Tech Store",
    "product_1": "Laptop",
    "price_1": 999,
    "product_2": "Phone",
    "price_2": 699,
    "product_3": "Tablet",
    "price_3": 499,
    "total": 3
}

message = catalog_page.render('uz', state=state)

# Result:
# {
#     "text": "🏪 Tech Store\n\n📦 Available Products:\n\n1. Laptop - $999\n2. Phone - $699\n3. Tablet - $499\n\nTotal items: 3",
#     "inline_keyboard": [[...]],
#     "reply_keyboard": {...}
# }
```

---

## Architecture Summary

```
┌─────────────────────────────────────────┐
│           Activity Layer                │
│  (Business Logic, State Management)     │
└────────────────┬────────────────────────┘
                 │
                 │ passes state
                 ▼
┌─────────────────────────────────────────┐
│            Page Layer                   │
│  (Complete Message Templates)           │
│  - render(lang, state) → dict           │
└────────────────┬────────────────────────┘
                 │
                 │ uses components
                 ▼
┌─────────────────────────────────────────┐
│            View Layer                   │
│  (UI Building Blocks)                   │
│  - Text, Buttons, Keyboards             │
│  - Layouts, Lists, Advanced views       │
│  - resolve(lang, params) → Any          │
└─────────────────────────────────────────┘
```

### Layer Responsibilities

1. **View Layer**
   - Pure UI components
   - No business logic
   - No state (only params for formatting)
   - Returns rendered content

2. **Page Layer**
   - Message templates
   - Combines views
   - No internal state
   - Uses Activity state for rendering

3. **Activity Layer** (to be implemented)
   - Business logic
   - State management
   - Event handling
   - Uses Pages to render UI

---

## View Hierarchy

```
View (abstract)
├── Text
├── InlineButton
├── ReplyButton
├── Dots (wrapper)
├── Numbers (wrapper)
├── Layout (container)
├── List (container)
├── InlineRow
├── ReplyRow
├── InlineKeyboard
└── ReplyKeyboard

Page (not a View!)
├── layout: Text | Layout
├── inline_keyboard: InlineKeyboard
└── reply_keyboard: ReplyKeyboard
```

---

## Best Practices

### 1. Use I18n Keys

Always use i18n keys for user-facing text:

```python
# ✅ Good
Text("Welcome!", key="welcome.message")
InlineButton("Back", callback_data="back", key="buttons.back")

# ❌ Bad
Text("Welcome!")  # Hardcoded text
```

### 2. Keep Views Pure

Views should not contain business logic:

```python
# ✅ Good - Activity manages state
page = Page(
    layout=Text("Balance: ${balance}")
)
message = page.render('uz', state={"balance": activity.get_balance()})

# ❌ Bad - View has business logic
class BalanceText(Text):
    def resolve(self, lang, params):
        balance = database.get_balance()  # Business logic!
        return f"Balance: ${balance}"
```

### 3. Use Visibility for Conditional UI

```python
# ✅ Good
Layout([
    Text("User Panel"),
    Text("Admin Panel", visible=user.is_admin)
])

# ❌ Bad
if user.is_admin:
    Layout([Text("User Panel"), Text("Admin Panel")])
else:
    Layout([Text("User Panel")])
```

### 4. Structure Complex Pages

Break down complex pages into logical sections:

```python
page = Page(
    layout=Layout([
        # Header section
        Layout([
            Text("📊 Dashboard"),
            Text("Last updated: {timestamp}")
        ]),
        
        Text(""),
        
        # Stats section
        Layout([
            Text("📈 Statistics:"),
            List([
                Text("Users: {users}"),
                Text("Revenue: ${revenue}")
            ], prefix="  • ")
        ]),
        
        Text(""),
        
        # Actions section
        Layout([
            Text("🎯 Quick Actions:"),
            Numbers([
                Text("Export data"),
                Text("View reports")
            ])
        ])
    ]),
    inline_keyboard=...
)
```

---

## Development Workflow

### 1. Development (page.py)

During development, use direct text:

```python
# home/page.py
from naiogram.core import Page, Text, InlineKeyboard, InlineRow, InlineButton

class HomePage:
    def __init__(self):
        self.page = Page(
            layout=Text("Welcome to the bot!"),
            inline_keyboard=InlineKeyboard([
                InlineRow([
                    InlineButton("Start", callback_data="start")
                ])
            ])
        )
```

### 2. Production (fixed.py)

Run `naiogram i18n fix` to auto-add i18n keys:

```bash
naiogram i18n fix home
```

Generated fixed.py:

```python
# home/fixed.py (auto-generated)
from naiogram.core import Page, Text, InlineKeyboard, InlineRow, InlineButton

class HomePage:
    def __init__(self):
        self.page = Page(
            layout=Text("Welcome to the bot!", key="home.welcome"),
            inline_keyboard=InlineKeyboard([
                InlineRow([
                    InlineButton("Start", callback_data="start", key="home.start")
                ])
            ])
        )
```

### 3. Translation

Add translations to i18n files:

```json
{
    "home": {
        "welcome": "Botga xush kelibsiz!",
        "start": "Boshlash"
    }
}
```

---

## Testing

### View Tests

```python
def test_text_with_params():
    text = Text("Hello, {name}!")
    result = text.resolve('uz', {"name": "Ali"})
    assert result == "Hello, Ali!"

def test_layout_with_separator():
    layout = Layout([
        Text("Line 1"),
        Text("Line 2")
    ], separator="\n\n")
    result = layout.resolve('uz')
    assert result == "Line 1\n\nLine 2"
```

### Page Tests

```python
def test_page_render():
    page = Page(
        layout=Text("Hello, {name}!"),
        inline_keyboard=InlineKeyboard([
            InlineRow([
                InlineButton("Click", callback_data="click")
            ])
        ])
    )
    
    message = page.render('uz', state={"name": "Ali"})
    
    assert message["text"] == "Hello, Ali!"
    assert "inline_keyboard" in message
    assert len(message["inline_keyboard"]) == 1
```

---

## Next Steps

1. **Activity System** - Implement business logic layer
2. **ViewBuilder Integration** - Connect Activity with Pages
3. **Event Handling** - Process callbacks and messages
4. **State Persistence** - Save/restore activity state
5. **Navigation** - Move between pages/activities

---

*Documentation Version: 1.0*
*Last Updated: January 2026*

