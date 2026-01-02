# Naiogram Bot Framework

Modern, type-safe Telegram bot framework built on aiogram with a structured 3-layer architecture.

## Features

✨ **Structured Architecture** - Clean separation of concerns (View → Page → Activity)  
🌍 **Built-in I18n** - Multi-language support with lazy loading  
🎨 **Rich UI Components** - Text, Buttons, Keyboards, Layouts, Lists  
📄 **Page Templates** - Reusable message templates with dynamic state  
🔍 **Type-Safe** - Full type hints and validation  
⚡ **Developer-Friendly** - Auto-fix tools and clear error messages  
🧪 **Well-Tested** - Comprehensive test coverage

## Quick Start

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd bot3

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install naiogram in development mode
pip install -e naiogram
```

### Configuration

Create a `.env` file or set environment variables:

```bash
BOT_TOKEN=your_telegram_bot_token_here
```

### Run the Bot

```bash
python main.py
```

## Architecture

Naiogram uses a **3-layer architecture** for building Telegram bots:

```
┌─────────────────────────────────────────┐
│         Activity Layer                  │
│  (Business Logic, State Management)     │
└────────────────┬────────────────────────┘
                 │ passes state
                 ▼
┌─────────────────────────────────────────┐
│          Page Layer                     │
│  (Complete Message Templates)           │
└────────────────┬────────────────────────┘
                 │ uses components
                 ▼
┌─────────────────────────────────────────┐
│          View Layer                     │
│  (UI Building Blocks)                   │
└─────────────────────────────────────────┘
```

### Layer Responsibilities

1. **View Layer** - Pure UI components (Text, Buttons, Keyboards, Layouts)
2. **Page Layer** - Complete message templates (combines views)
3. **Activity Layer** - Business logic and state management

## Usage Examples

### Simple Text Page

```python
from naiogram.core import Page, Text

page = Page(
    layout=Text("Welcome to the bot!")
)

message = page.render('en')
# → {"text": "Welcome to the bot!"}
```

### Page with Inline Keyboard

```python
from naiogram.core import (
    Page, Layout, Text,
    InlineKeyboard, InlineRow, InlineButton
)

page = Page(
    layout=Layout([
        Text("Main Menu"),
        Text("Choose an option:")
    ], separator="\n\n"),
    inline_keyboard=InlineKeyboard([
        InlineRow([
            InlineButton("⚙️ Settings", callback_data="settings"),
            InlineButton("ℹ️ About", callback_data="about")
        ]),
        InlineRow([
            InlineButton("❌ Exit", callback_data="exit")
        ])
    ])
)

message = page.render('en')
```

### Dynamic Content with State

```python
from naiogram.core import Page, Layout, Text, InlineKeyboard, InlineRow, InlineButton

profile_page = Page(
    layout=Layout([
        Text("👤 User Profile"),
        Text(""),
        Text("Name: {name}"),
        Text("Balance: ${balance}"),
        Text("Level: {level}")
    ]),
    inline_keyboard=InlineKeyboard([
        InlineRow([
            InlineButton("Edit Profile", callback_data="edit")
        ])
    ])
)

# Render with dynamic state
state = {
    "name": "John Doe",
    "balance": 1000,
    "level": "Premium"
}

message = profile_page.render('en', state=state)
# → {
#     "text": "👤 User Profile\n\nName: John Doe\nBalance: $1000\nLevel: Premium",
#     "inline_keyboard": [[...]]
# }
```

### Complex Page with All Components

```python
from naiogram.core import (
    Page, Layout, List, Text,
    InlineKeyboard, InlineRow, InlineButton,
    ReplyKeyboard, ReplyRow, ReplyButton
)

catalog_page = Page(
    # Main content
    layout=Layout([
        Text("🏪 Product Catalog"),
        Text(""),
        List([
            Text("Laptop - $999"),
            Text("Phone - $699"),
            Text("Tablet - $499")
        ], numbered=True),
        Text(""),
        Text("Total: {total} items")
    ]),
    
    # Inline actions
    inline_keyboard=InlineKeyboard([
        InlineRow([
            InlineButton("🛒 Add to Cart", callback_data="add_cart"),
            InlineButton("ℹ️ Details", callback_data="details")
        ]),
        InlineRow([
            InlineButton("« Back", callback_data="back")
        ])
    ]),
    
    # Reply navigation
    reply_keyboard=ReplyKeyboard([
        ReplyRow([
            ReplyButton("🏠 Home"),
            ReplyButton("📦 Orders")
        ]),
        ReplyRow([
            ReplyButton("⚙️ Settings")
        ])
    ], resize_keyboard=True)
)

message = catalog_page.render('en', state={"total": 3})
```

## View Components

### Text Views

```python
from naiogram.core import Text

# Simple text
Text("Hello, World!")

# With i18n key
Text("Welcome!", key="welcome.message")

# With params
Text("Hello, {name}!", params={"name": "Alice"})

# With visibility
Text("Admin only", visible=False)
```

### Buttons

```python
from naiogram.core import InlineButton, ReplyButton

# Inline button with callback
InlineButton("Click me", callback_data="action")

# Inline button with URL
InlineButton("Visit", url="https://example.com")

# Reply button
ReplyButton("Home")

# Reply button with contact request
ReplyButton("Share Contact", request_contact=True)

# Reply button with location request
ReplyButton("Share Location", request_location=True)
```

### Layouts and Lists

```python
from naiogram.core import Layout, List, Text

# Layout with separator
Layout([
    Text("Line 1"),
    Text("Line 2"),
    Text("Line 3")
], separator="\n\n")

# Numbered list
List([
    Text("First item"),
    Text("Second item"),
    Text("Third item")
], numbered=True)

# List with custom prefix
List([
    Text("Apple"),
    Text("Banana"),
    Text("Orange")
], prefix="✓ ")
```

### Advanced Views

```python
from naiogram.core import Dots, Numbers, Text

# Add bullet points
Dots(Text("Important item"))
# → "• Important item"

# Add numbering
Numbers(Text("Step one"))
# → "1. Step one"

# Custom format
Numbers(Text("Item"), format="({n}) ")
# → "(1) Item"
```

### Keyboards

```python
from naiogram.core import InlineKeyboard, InlineRow, InlineButton

# Complete inline keyboard
keyboard = InlineKeyboard([
    InlineRow([
        InlineButton("Option 1", callback_data="opt1"),
        InlineButton("Option 2", callback_data="opt2")
    ]),
    InlineRow([
        InlineButton("Back", callback_data="back")
    ])
])

# Reply keyboard
from naiogram.core import ReplyKeyboard, ReplyRow, ReplyButton

keyboard = ReplyKeyboard([
    ReplyRow([
        ReplyButton("Home"),
        ReplyButton("Settings")
    ])
], resize_keyboard=True, one_time_keyboard=True)
```

## Internationalization (I18n)

### File Structure

```
src/res/i18n/
├── default/
│   └── default.json      # Source of truth (English)
├── preview/
│   ├── uz.json           # Uzbek (preview)
│   ├── en.json
│   └── ru.json
└── production/
    ├── uz.json           # Uzbek (production)
    ├── en.json           # English
    └── ru.json           # Russian
```

### Translation Files

**default/default.json:**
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

**production/uz.json:**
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

### Using I18n

```python
from naiogram.core import Text, InlineButton

# Text with i18n key
text = Text("Welcome!", key="welcome.message")
text.resolve('uz')  # → "Botga xush kelibsiz!"
text.resolve('en')  # → "Welcome!"

# Button with i18n key
button = InlineButton("Back", callback_data="back", key="buttons.back")
```

### Auto-Fix Tool

Convert hardcoded text to i18n keys automatically:

```bash
# Fix specific page
naiogram i18n fix home

# This converts:
Text("Welcome!")
# To:
Text("Welcome!", key="home.welcome")
```

## CLI Commands

### Create New Project

```bash
# Create basic template
naiogram create mybot --template basic

# Create clean template (recommended)
naiogram create mybot --template clean
```

### I18n Tools

```bash
# Auto-add i18n keys to page.py
naiogram i18n fix <page_name>

# Example
naiogram i18n fix home
# Converts: home/page.py → home/fixed.py
```

## Project Structure

```
bot3/
├── main.py                    # Entry point
├── requirements.txt           # Dependencies
├── naiogram/                  # Framework package
│   └── core/
│       ├── view.py           # Base View class
│       ├── text.py           # Text view
│       ├── button.py         # Button views
│       ├── keyboard.py       # Keyboard views
│       ├── layout.py         # Layout/List containers
│       ├── advanced.py       # Dots/Numbers wrappers
│       ├── page.py           # Page templates
│       ├── i18n.py           # I18n singleton
│       └── application.py    # Application core
├── src/
│   ├── app.py                # Main application
│   ├── config/               # Configuration
│   ├── core/                 # Core logic
│   ├── data/                 # Data layer
│   ├── res/
│   │   ├── i18n/            # Translations
│   │   │   ├── default/
│   │   │   ├── preview/
│   │   │   └── production/
│   │   └── img/             # Images
│   └── view/                # Page views
│       ├── home/
│       │   ├── __init__.py
│       │   └── page.py
│       └── welcome/
│           ├── __init__.py
│           └── page.py
└── docs/
    └── PROJECT_STRUCTURE.md  # Detailed documentation
```

## Development Workflow

### 1. Create a Page (Development)

Create `view/profile/page.py`:

```python
from naiogram.core import Page, Layout, Text, InlineKeyboard, InlineRow, InlineButton

class ProfilePage:
    def __init__(self):
        self.page = Page(
            layout=Layout([
                Text("User Profile"),
                Text("Name: {name}"),
                Text("Email: {email}")
            ]),
            inline_keyboard=InlineKeyboard([
                InlineRow([
                    InlineButton("Edit", callback_data="edit"),
                    InlineButton("Back", callback_data="back")
                ])
            ])
        )
    
    def render(self, lang, state):
        return self.page.render(lang, state)
```

### 2. Auto-Add I18n Keys (Production)

```bash
naiogram i18n fix profile
```

Generates `view/profile/fixed.py` with i18n keys:

```python
self.page = Page(
    layout=Layout([
        Text("User Profile", key="profile.title"),
        Text("Name: {name}", key="profile.name"),
        Text("Email: {email}", key="profile.email")
    ]),
    inline_keyboard=InlineKeyboard([
        InlineRow([
            InlineButton("Edit", callback_data="edit", key="profile.edit"),
            InlineButton("Back", callback_data="back", key="profile.back")
        ])
    ])
)
```

### 3. Add Translations

Add to `src/res/i18n/production/uz.json`:

```json
{
    "profile": {
        "title": "Foydalanuvchi profili",
        "name": "Ism: {name}",
        "email": "Email: {email}",
        "edit": "Tahrirlash",
        "back": "Orqaga"
    }
}
```

### 4. Use in Activity

```python
from view.profile.page import ProfilePage

class ProfileActivity:
    def __init__(self):
        self.page = ProfilePage()
        self.state = {
            "name": "John Doe",
            "email": "john@example.com"
        }
    
    def show(self, lang='en'):
        return self.page.render(lang, self.state)
```

## Testing

Run tests:

```bash
# Test specific component
python test_page.py
python test_keyboards.py
python test_layout.py

# All tests
python -m pytest
```

## Best Practices

### 1. Use I18n Keys

✅ **Good:**
```python
Text("Welcome!", key="welcome.message")
InlineButton("Back", callback_data="back", key="buttons.back")
```

❌ **Bad:**
```python
Text("Welcome!")  # Hardcoded text
```

### 2. Keep Views Pure

✅ **Good:**
```python
# Activity manages state
page = Page(layout=Text("Balance: ${balance}"))
message = page.render('en', state={"balance": 1000})
```

❌ **Bad:**
```python
# View has business logic
class BalanceText(Text):
    def resolve(self, lang, params):
        balance = database.get_balance()  # Business logic in view!
        return f"Balance: ${balance}"
```

### 3. Use Visibility for Conditionals

✅ **Good:**
```python
Layout([
    Text("User Panel"),
    Text("Admin Panel", visible=user.is_admin)
])
```

❌ **Bad:**
```python
if user.is_admin:
    Layout([Text("User Panel"), Text("Admin Panel")])
else:
    Layout([Text("User Panel")])
```

### 4. Structure Complex Pages

```python
page = Page(
    layout=Layout([
        # Header
        Layout([
            Text("Dashboard"),
            Text("Updated: {timestamp}")
        ]),
        
        Text(""),
        
        # Stats
        Layout([
            Text("Statistics:"),
            List([...], prefix="• ")
        ]),
        
        Text(""),
        
        # Actions
        Layout([
            Text("Quick Actions:"),
            Numbers([...])
        ])
    ]),
    inline_keyboard=...
)
```

## API Reference

See [docs/PROJECT_STRUCTURE.md](docs/PROJECT_STRUCTURE.md) for detailed API documentation.

### Core Classes

- **View** - Abstract base class for all UI components
- **Text** - Text view with i18n and params
- **InlineButton** - Inline button (callback_data, url, etc.)
- **ReplyButton** - Reply button (request_contact, etc.)
- **Dots** - Prefix/suffix wrapper
- **Numbers** - Sequential numbering wrapper
- **Layout** - Static container with separator
- **List** - Dynamic container with numbering/prefix
- **InlineRow** - Horizontal row of inline buttons
- **ReplyRow** - Horizontal row of reply buttons
- **InlineKeyboard** - Complete inline keyboard
- **ReplyKeyboard** - Complete reply keyboard
- **Page** - Complete message template
- **I18n** - Internationalization singleton

## Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch
3. Write tests for new features
4. Ensure all tests pass
5. Submit a pull request

## License

MIT License - see LICENSE file for details.

## Support

- **Documentation:** [docs/PROJECT_STRUCTURE.md](docs/PROJECT_STRUCTURE.md)
- **Issues:** GitHub Issues
- **Discussions:** GitHub Discussions

## Roadmap

- [x] View system (Text, Buttons, Keyboards, Layouts)
- [x] Page templates
- [x] I18n support with auto-fix tool
- [ ] Activity system
- [ ] ViewBuilder integration
- [ ] Event handling
- [ ] State persistence
- [ ] Navigation system
- [ ] Middleware support
- [ ] Plugin architecture

---

**Built with ❤️ using Python and aiogram**

