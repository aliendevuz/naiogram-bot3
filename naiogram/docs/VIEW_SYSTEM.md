# View System

Declarative UI system with i18n support and conditional visibility.

## Core Classes

### View (Abstract Base)

Base class for all UI elements with visibility control.

```python
from naiogram.core import View

class MyView(View):
    def resolve(self, lang: str, state: dict = None) -> str:
        return "rendered text"
```

**Features:**
- `visible_if`: Lambda for conditional visibility
- `is_visible(state)`: Check if element should render
- `resolve(lang, state)`: Abstract method for rendering

### Text (Concrete Implementation)

Text view with i18n and state formatting support.

```python
from naiogram.core import Text

# Plain text (no translation)
text = Text("Hello World")

# With i18n key (translatable)
text = Text(_welcome, key="home.welcome")

# With state formatting
text = Text(_greeting, key="profile.greeting")
result = text.resolve('uz', state={"name": "Ali"})
```

**Constructor:**
```python
Text(
    value: str,              # Default/fallback text
    key: str = None,         # i18n key (e.g., "home.welcome")
    visible_if: callable = None  # Visibility condition
)
```

## Usage Patterns

### 1. Simple Translatable Text

```python
_welcome = "Welcome"
_start = "🚀 Start"

header = Text(_welcome, key="home.welcome")
button = Text(_start, key="buttons.start")

# Setup i18n
i18n = I18n()
header.set_i18n(i18n)

# Render
uz_text = header.resolve('uz')  # Xush kelibsiz
ru_text = header.resolve('ru')  # Добро пожаловать
```

### 2. Dynamic Content with State

```python
_greeting = "Hello, {name}! You have {count} messages."

text = Text(_greeting, key="profile.greeting")

state = {"name": "Ali", "count": 5}
result = text.resolve('uz', state=state)
# → "Hello, Ali! You have 5 messages."
```

### 3. Conditional Visibility

```python
# Show only if user is admin
admin_panel = Text(
    "⚙️ Admin Panel",
    key="admin.panel",
    visible_if=lambda s: s.get("is_admin", False)
)

user_state = {"is_admin": False}
if admin_panel.is_visible(user_state):
    print(admin_panel.resolve('uz'))  # Won't print
```

### 4. Pagination Buttons

```python
prev_btn = Text(
    "⏮️ Previous",
    key="buttons.prev",
    visible_if=lambda s: s.get("page", 1) > 1
)

next_btn = Text(
    "Next ⏭️",
    key="buttons.next",
    visible_if=lambda s: s.get("page", 1) < s.get("total_pages", 1)
)

# Page 1 of 3
state = {"page": 1, "total_pages": 3}
print(prev_btn.is_visible(state))  # False (first page)
print(next_btn.is_visible(state))  # True (more pages ahead)
```

### 5. Empty State Handling

```python
empty_msg = Text(
    "No products available",
    key="products.empty",
    visible_if=lambda s: len(s.get("products", [])) == 0
)

state_empty = {"products": []}
if empty_msg.is_visible(state_empty):
    print(empty_msg.resolve('uz'))
```

## Integration with I18n

Text views automatically use i18n for translation:

```python
from naiogram.core import I18n, Text

# Setup
i18n = I18n()
text = Text(_welcome, key="home.welcome")
text.set_i18n(i18n)

# Resolve uses production translations
prod_text = text.resolve('uz')

# For preview mode (admin testing)
i18n_prev = I18n()
text.set_i18n(i18n_prev)
# Note: Preview mode is at I18n level, not Text level
```

## Auto-Fix Workflow

In the future, `naiogram fix` command will auto-convert:

```python
# Before (developer writes)
Text(_welcome)

# After (auto-fixed)
Text(_welcome, key="home.welcome")
```

This enables:
1. Developer writes clean code with `_variables`
2. `naiogram i18n collect` extracts keys
3. `naiogram fix` adds `key=` parameters
4. Runtime uses keys for translation lookup

## Best Practices

### ✅ DO

```python
# Use _variables for translatable text
_title = "Welcome to Bot"
title = Text(_title, key="home.title")

# Use descriptive state keys
state = {"user_name": "Ali", "item_count": 5}

# Use lambda for simple conditions
visible_if=lambda s: s.get("is_premium", False)

# Handle missing state gracefully
text = "Items: {count}"  # Will work even if count missing
```

### ❌ DON'T

```python
# Don't skip key for user-facing text
Text("Welcome")  # Should have key for translation

# Don't use complex logic in visible_if
visible_if=lambda s: do_complex_calculation(s)  # Too heavy

# Don't format without state check
text = "Hello {name}"  # Will fail if state is None
```

## Testing

```python
# Unit test visibility
state = {"admin": True}
assert admin_panel.is_visible(state)

# Mock state for preview
mock_state = {
    "products": [],
    "page": 1,
    "total_pages": 3
}

# Test rendering
result = text.resolve('uz', mock_state)
assert "expected text" in result
```

## Future Enhancements

1. **Auto-fix script**: `Text(_var)` → `Text(_var, key="path.var")`
2. **Layout system**: Compose multiple Text views
3. **Validation**: Check if all keys exist in i18n files
4. **Type hints**: Better IDE support for state structure
5. **Rich text**: Support for Markdown/HTML formatting
