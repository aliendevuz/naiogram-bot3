# I18n System - Internationalization

Naiogram i18n system provides three-tier translation management:

## Architecture

```
src/res/i18n/
├── default/      # Canonical keys and default translations
│   └── uz.json
├── production/   # Live bot translations
│   └── uz.json
└── preview/      # Admin testing translations
    └── uz.json
```

## Workflow

### 1. Development: Collect Translations

Extract `_variables` from page files:

```bash
naiogram i18n collect
```

This scans `src/view/**/page.py` files and creates `default/default.json`:

```python
# src/view/home/page.py
_welcome = "Welcome"
_bye = "Goodbye"
```

Creates:
```json
{
  "home": {
    "welcome": "Welcome",
    "bye": "Goodbye"
  }
}
```

### 2. Create Language Files

Convert default to specific languages:

```bash
naiogram i18n convert uz  # Creates default/uz.json
naiogram i18n convert ru  # Creates default/ru.json
naiogram i18n convert en  # Creates default/en.json
```

Edit `default/uz.json`:
```json
{
  "home": {
    "welcome": "Xush kelibsiz",
    "bye": "Xayr!"
  }
}
```

### 3. Runtime: Load Translations

```python
from naiogram.core import I18n

i = I18n()

# Production mode (for live bot)
text = i.get('uz', 'home.welcome')  # → "Xush kelibsiz"

# Preview mode (for admin testing)
text = i.get('uz', 'home.welcome', use_prev=True)
```

## Auto-Recovery Features

The I18n class automatically handles:

### Missing Files
If `production/uz.json` doesn't exist, it's created from `default/uz.json`:
```python
i.get('uz', 'home.welcome')  # Creates production/uz.json automatically
```

### Corrupted Files
If JSON is invalid, the file is replaced:
```python
# production/uz.json contains: {invalid json
i.get('uz', 'home.welcome')  # Replaces with default structure
```

### Structure Mismatch
If keys don't match default structure, the file is replaced:
```python
# production/uz.json has wrong keys
i.get('uz', 'home.welcome')  # Replaces with correct structure
```

## Admin Preview Workflow

1. **Developer creates default translations:**
   - `naiogram i18n collect` → `default/default.json`
   - `naiogram i18n convert uz` → `default/uz.json`

2. **Deploy to production:**
   - Copy `default/uz.json` → `production/uz.json`

3. **Admin edits translations:**
   - Admin panel edits `preview/uz.json`
   - Bot owner tests: `i.get('uz', 'key', use_prev=True)`

4. **Approve changes:**
   - Copy `preview/uz.json` → `production/uz.json`

## Example Usage

```python
from naiogram.core import I18n

i18n = I18n()

# In message handlers
async def start_handler(message):
    lang = message.from_user.language_code  # 'uz', 'ru', etc.
    
    welcome = i18n.get(lang, 'home.welcome')
    await message.answer(welcome)

# In admin panel (preview mode)
async def preview_translation(key):
    preview_text = i18n.get('uz', key, use_prev=True)
    return preview_text
```

## Key Structure

Use dotted notation for nested keys:
```json
{
  "home": {
    "welcome": "Xush kelibsiz",
    "menu": {
      "settings": "Sozlamalar"
    }
  }
}
```

Access: `i18n.get('uz', 'home.menu.settings')`

## Error Handling

If key doesn't exist, `KeyError` is raised:
```python
try:
    text = i18n.get('uz', 'nonexistent.key')
except KeyError:
    text = "Translation not found"
```

## Best Practices

1. **Always define in default first:** Add new keys to `page.py` files, run `collect`
2. **Keep structure consistent:** Don't manually edit key structure in prod/prev
3. **Test in preview:** Use `use_prev=True` before deploying to production
4. **Version control default only:** Don't commit `production/` or `preview/` folders
