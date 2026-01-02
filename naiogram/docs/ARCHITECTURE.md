# Architecture: Separation of Concerns

## Problem (Old Design)

```python
# ❌ BAD: View has business logic
admin_panel = Text(
    "Admin Panel",
    visible_if=lambda s: s.get("is_admin", False)  # View knows about state!
)

if admin_panel.is_visible(state):  # View makes decisions!
    print(admin_panel.resolve('uz'))
```

**Issues:**
- View knows about state structure → **tight coupling**
- View makes visibility decisions → **mixed responsibilities**
- Hard to test presentation separately from logic
- Can't reuse same view with different conditions

## Solution (New Design)

### 3-Layer Architecture

```
┌─────────────────────────────────────┐
│  Activity/Page Layer                │  ← Business Logic
│  - Manages state                    │
│  - Decides what to show             │
│  - Uses ViewBuilder                 │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│  ViewBuilder (Bridge)               │  ← Visibility Logic
│  - Evaluates conditions             │
│  - Filters views                    │
│  - Renders visible views            │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│  View/Text Layer                    │  ← Presentation
│  - Pure rendering                   │
│  - No business logic                │
│  - No state knowledge               │
└─────────────────────────────────────┘
```

## Implementation

### 1. View (Pure Presentation)

```python
from naiogram.core import Text

# View is just data + rendering logic
welcome_text = Text("Welcome", key="home.welcome")
product_text = Text("Product: {name}", key="products.item")

# No business logic, no visibility conditions
# Just knows how to render itself
```

### 2. ViewBuilder (Visibility Logic)

```python
from naiogram.core import ViewBuilder

state = {
    "is_admin": True,
    "products": [...]
}

# Builder manages what's visible
builder = ViewBuilder(state)

# Always visible
builder.add(welcome_text)

# Conditionally visible
builder.add_if(
    admin_panel_text,
    condition=lambda s: s.get("is_admin", False)
)

# Get visible views
visible_views = builder.get_visible()

# Or render directly
rendered = builder.render_joined('uz', separator="\n")
```

### 3. Activity (Business Logic)

```python
class ProductsActivity:
    def __init__(self):
        self.state = {
            "offset": 0,
            "amount": 5,
            "products": [...]
        }
    
    def render(self, lang: str) -> str:
        # Activity decides what to show based on state
        builder = ViewBuilder(self.state)
        
        builder.add(header_text)
        
        # Complex business logic
        if not self.state["products"]:
            builder.add(empty_message)
        else:
            # Render products...
            pass
        
        # Pagination logic
        builder.add_if(
            prev_button,
            condition=lambda s: s.get("offset", 0) > 0
        )
        
        return builder.render_joined(lang)
    
    def next_page(self):
        # Activity methods modify state
        self.state["offset"] += self.state["amount"]
```

## Benefits

### ✅ Separation of Concerns

```python
# Presentation layer (Text)
admin_text = Text("Admin Panel")  # No logic!

# Business logic layer (Activity)
class Dashboard:
    def render(self):
        builder = ViewBuilder(self.state)
        
        # Activity decides visibility
        builder.add_if(
            admin_text,
            condition=lambda s: s.get("is_admin", False)
        )
```

### ✅ Reusability

```python
# Same view, different conditions in different contexts
settings_text = Text("Settings")

# In regular menu
builder1.add(settings_text)  # Always show

# In admin menu
builder2.add_if(
    settings_text,
    condition=lambda s: s.get("has_permission", False)
)
```

### ✅ Testability

```python
# Test view independently
def test_view():
    text = Text("Hello {name}")
    assert text.resolve('uz', {"name": "Ali"}) == "Hello Ali"

# Test logic independently
def test_visibility():
    state = {"is_admin": False}
    builder = ViewBuilder(state)
    builder.add_if(admin_text, lambda s: s.get("is_admin"))
    assert len(builder.get_visible()) == 0  # Not visible
```

### ✅ Maintainability

```python
# Change visibility logic without touching views
# OLD condition
builder.add_if(text, lambda s: s.get("is_admin"))

# NEW condition (added role check)
builder.add_if(
    text,
    lambda s: s.get("is_admin") and s.get("role") == "superadmin"
)

# View (text) unchanged! ✅
```

## Usage Patterns

### Pattern 1: Simple Conditional

```python
builder = ViewBuilder(state)

builder.add(title)  # Always show

builder.add_if(
    premium_feature,
    condition=lambda s: s.get("is_premium", False)
)
```

### Pattern 2: Chaining

```python
rendered = (ViewBuilder(state)
    .add(header)
    .add_if(admin_panel, lambda s: s.get("is_admin"))
    .add_if(premium_badge, lambda s: s.get("is_premium"))
    .render_joined('uz'))
```

### Pattern 3: Complex Logic

```python
builder = ViewBuilder(state)

# Show different views based on state
if state.get("error"):
    builder.add(error_message)
elif state.get("loading"):
    builder.add(loading_spinner)
elif not state.get("items"):
    builder.add(empty_state)
else:
    builder.add(items_list)

# Common footer
builder.add_if(back_button, lambda s: s.get("can_go_back"))
```

### Pattern 4: Pagination

```python
builder = ViewBuilder(state)

builder.add(header)

# Previous button (visible if not first page)
builder.add_if(
    prev_button,
    condition=lambda s: s.get("offset", 0) > 0
)

# Next button (visible if not last page)
builder.add_if(
    next_button,
    condition=lambda s: (
        s.get("offset", 0) + s.get("amount", 0) < len(s.get("items", []))
    )
)
```

## Migration Guide

### Before (Old API)

```python
# Views had visibility logic
admin_text = Text(
    "Admin",
    visible_if=lambda s: s.get("is_admin")
)

# Check visibility directly on view
if admin_text.is_visible(state):
    print(admin_text.resolve('uz'))
```

### After (New API)

```python
# Views are pure
admin_text = Text("Admin")

# Activity manages visibility
builder = ViewBuilder(state)
builder.add_if(
    admin_text,
    condition=lambda s: s.get("is_admin")
)

# Render all visible
print(builder.render_joined('uz'))
```

## Best Practices

### ✅ DO

```python
# Keep views simple
text = Text("Hello {name}", key="greet")

# Put logic in Activity
class MyActivity:
    def render(self):
        builder = ViewBuilder(self.state)
        builder.add_if(text, self.should_show)
    
    def should_show(self, state):
        return state.get("user") is not None
```

### ❌ DON'T

```python
# Don't put logic in views
text = Text("Hello", compute_visibility=...)  # ❌

# Don't check visibility outside Activity
if some_condition:  # ❌ Logic scattered
    builder.add(text)
```

## Testing Strategy

### Test Views (Presentation)

```python
def test_text_rendering():
    text = Text("Hello {name}")
    assert text.resolve('uz', {"name": "Ali"}) == "Hello Ali"
```

### Test Visibility (Logic)

```python
def test_admin_visibility():
    builder = ViewBuilder({"is_admin": False})
    builder.add_if(admin_text, lambda s: s.get("is_admin"))
    assert len(builder.get_visible()) == 0
```

### Test Activity (Integration)

```python
def test_activity_render():
    activity = ProductsActivity()
    result = activity.render('uz')
    assert "Products" in result
```

## Summary

| Aspect | Old Design | New Design |
|--------|-----------|------------|
| **Responsibility** | View has logic | Activity has logic |
| **Coupling** | Tight | Loose |
| **Testability** | Hard | Easy |
| **Reusability** | Low | High |
| **Maintainability** | Low | High |

**Core Principle:** View renders, Activity decides. ✅
