# Naiogram

A simple CLI tool for creating Telegram bot projects with predefined templates and powerful i18n support.

## Installation

```bash
pip install naiogram
```

## Usage

### Create a New Project

Create a new project from a template:

```bash
naiogram template <template_name> <project_name> [destination]
```

#### Available Templates

- **clean** — Full project structure with organized folders for config, core, data, views, and i18n resources.

#### Examples

Create a project in the current directory:

```bash
naiogram template clean mybot
```

Create a project in a specific directory:

```bash
naiogram template clean mybot /path/to/project
```

### I18n Commands

Naiogram provides powerful internationalization tools with support for **nested folder structures**.

#### Collect i18n Strings

Scan `page.py` files and extract module-level strings starting with `_` into `default.json`:

```bash
naiogram i18n collect [path]
```

**Example:**
```bash
# Scan src/view (default)
naiogram i18n collect

# Scan custom path
naiogram i18n collect my/views
```

**Nested Structure Support:**

For nested folders like `src/view/admin/home/page.py`, the keys will be namespaced:

```python
# src/view/admin/home/page.py
_name = "Admin Name"
_title = "Admin Home"
```

**Result in `default.json`:**
```json
{
    "admin": {
        "home": {
            "name": "Admin Name",
            "title": "Admin Home"
        }
    }
}
```

**Output:**
```
✅ Collected 7 keys from 3 pages
📝 Wrote src/res/i18n/default/default.json

📂 Structure:
📁 admin/
  📄 home (2 keys)
📄 home (4 keys)
📄 welcome (1 keys)
```

#### Fix Text() Calls

Auto-generate `fixed.py` files with proper i18n keys:

```bash
naiogram i18n fix [path]
```

**Example:**
```bash
# Fix all pages in src/view (default)
naiogram i18n fix

# Fix pages in custom path
naiogram i18n fix my/views
```

**What it does:**

1. Finds all `page.py` files recursively
2. Extracts Activity classes
3. Adds `key` parameter to `Text()` calls based on nested path
4. Creates `fixed.py` with proper keys
5. Updates `__init__.py` to import from `fixed.py`

**Example transformation:**

```python
# BEFORE: src/view/admin/home/page.py
from naiogram.core import Text

_name = "Admin Name"

class HomeActivity:
    def __init__(self):
        self.layout = Text(_name)
```

**After running `naiogram i18n fix`:**

```python
# AFTER: src/view/admin/home/fixed.py
from naiogram.core import Text

_name = "Admin Name"

class HomeActivity:
    def __init__(self):
        self.layout = Text(_name, key="admin.home.name")
```

**Nested path to key mapping:**
- `src/view/home/page.py` → `home.name`
- `src/view/admin/home/page.py` → `admin.home.name`
- `src/view/admin/settings/user/page.py` → `admin.settings.user.name`

**Output:**
```
📝 Found 3 page.py file(s)

Processing: src\view\admin\home\page.py
  Key prefix: admin.home
  ✓ Found 1 Activity class(es): HomeActivity
  ✓ Fixed 1 Text() call(s)
  ✓ Created: src\view\admin\home\fixed.py
  ✓ Updated: src\view\admin\home\__init__.py

✅ Processed 3 file(s), 5 Text() call(s) fixed
```

#### Convert Language

Convert `default.json` to a specific language file:

```bash
naiogram i18n convert <lang> [--default path/to/default.json]
```

**Example:**
```bash
# Convert to Uzbek
naiogram i18n convert uz

# Convert with custom default.json path
naiogram i18n convert ru --default my/custom/default.json
```

## Clean Template Structure

```
mybot/
├── main.py              # Entry point
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
└── src/
    ├── app.py           # Main application
    ├── config/          # Configuration
    ├── core/            # Core logic
    ├── data/            # Data layer
    ├── res/
    │   ├── i18n/        # Internationalization
    │   │   ├── default/
    │   │   │   └── default.json    # Source of truth
    │   │   ├── preview/
    │   │   │   ├── uz.json
    │   │   │   ├── en.json
    │   │   │   └── ru.json
    │   │   └── production/
    │   │       ├── uz.json
    │   │       ├── en.json
    │   │       └── ru.json
    │   └── img/         # Images
    └── view/            # Views/pages (supports nesting)
        ├── home/
        │   ├── __init__.py
        │   ├── page.py       # Development
        │   └── fixed.py      # Production (auto-generated)
        ├── welcome/
        └── admin/           # Nested folders supported!
            ├── home/
            │   ├── __init__.py
            │   ├── page.py
            │   └── fixed.py
            └── settings/
```

## I18n Workflow

### 1. Development Phase

Write your pages with simple variable names:

```python
# src/view/admin/home/page.py
from naiogram.core import Text

_title = "Admin Dashboard"
_welcome = "Welcome, {name}!"

class HomeActivity:
    def __init__(self):
        self.layout = [
            Text(_title),
            Text(_welcome)
        ]
```

### 2. Collect Strings

Extract all i18n strings:

```bash
naiogram i18n collect
```

This creates `src/res/i18n/default/default.json`:

```json
{
    "admin": {
        "home": {
            "title": "Admin Dashboard",
            "welcome": "Welcome, {name}!"
        }
    }
}
```

### 3. Fix Keys

Generate production-ready files:

```bash
naiogram i18n fix
```

Creates `src/view/admin/home/fixed.py` with proper keys:

```python
Text(_title, key="admin.home.title")
Text(_welcome, key="admin.home.welcome")
```

### 4. Translate

Add translations to language files:

```json
// src/res/i18n/production/uz.json
{
    "admin": {
        "home": {
            "title": "Administrator paneli",
            "welcome": "Xush kelibsiz, {name}!"
        }
    }
}
```

### 5. Use in Production

Import from `fixed.py`:

```python
from view.admin.home import HomeActivity

activity = HomeActivity()
message = activity.render('uz', state={"name": "Ali"})
```

## Features

✨ **Nested Folder Support** - Organize views in any folder structure  
🌍 **I18n Ready** - Built-in internationalization with auto-key generation  
🔧 **Auto-Fix Tools** - Convert development code to production automatically  
📦 **Clean Templates** - Well-organized project structure  
🚀 **Easy to Use** - Simple CLI commands for common tasks

## License

MIT License - see [LICENSE](LICENSE) for details.
