# View System - Clean Architecture Summary

## Key Concept: Separation of Concerns

### ✅ What View DOES (Presentation Layer)
- **Translation:** Get text from i18n
- **Formatting:** Replace `{placeholders}` with params
- **Rendering:** Return final string

### ❌ What View DOES NOT DO
- ❌ Visibility decisions (Activity's job via ViewBuilder)
- ❌ Business state management (Activity's job)
- ❌ Business logic (Activity's job)

## Clean API

```python
from naiogram.core import Text, ViewBuilder

# 1. Create view (pure presentation)
greeting = Text("Hello {name}", key="greet.user")

# 2. Activity decides visibility
state = {"is_logged_in": True}
builder = ViewBuilder(state)
builder.add_if(greeting, condition=lambda s: s.get("is_logged_in"))

# 3. Activity provides formatting params (NOT business state!)
params = {"name": "Ali"}
text = greeting.resolve('uz', params=params)
# → "Salom Ali"
```

## Naming Clarification

### `state` (Business State - Activity Layer)
```python
class ProductsActivity:
    def __init__(self):
        self.state = {  # ← Business state
            "offset": 0,
            "products": [...],
            "is_admin": True
        }
```

### `params` (Formatting Parameters - View Layer)
```python
# View only knows about formatting params
text = Text("Product: {name}, Price: ${price}")
params = {"name": "iPhone", "price": 1500}  # ← Just formatting data
text.resolve('uz', params=params)
```

## Architecture Diagram

```
┌───────────────────────────────────────┐
│  Activity (Business Logic)            │
│  • Manages business STATE             │  ← state: offset, products, etc.
│  • Decides what to show               │
│  • Creates views with PARAMS          │  ← params: {name: "Ali"}
└──────────────┬────────────────────────┘
               │
               │ Uses ViewBuilder
               ▼
┌──────────────────────────────────────┐
│  ViewBuilder (Visibility Logic)      │
│  • Evaluates visibility conditions   │  ← Uses state for visibility
│  • Filters views                     │
│  • Renders visible views             │  ← Passes params to views
└──────────────┬───────────────────────┘
               │
               │ Renders
               ▼
┌──────────────────────────────────────┐
│  View/Text (Pure Presentation)       │
│  • Translates text (i18n)            │
│  • Formats with params               │  ← Only knows params, not state
│  • Returns string                    │
└──────────────────────────────────────┘
```

## Example: Product List

```python
# Activity has business state
class ProductsActivity:
    def __init__(self):
        self.state = {
            "offset": 0,         # ← Business state
            "amount": 5,         # ← Business state
            "products": [...]    # ← Business state
        }
    
    def render(self, lang: str) -> str:
        # Create views (no state knowledge)
        product_view = Text("• {name} - ${price}", key="products.item")
        
        # Builder uses state for visibility
        builder = ViewBuilder(self.state)
        
        # Render each product with params (not state!)
        products = self.state["products"]
        offset = self.state["offset"]
        amount = self.state["amount"]
        
        result = []
        for p in products[offset:offset+amount]:
            # View gets formatting params, not business state
            params = {"name": p["name"], "price": p["price"]}
            result.append(product_view.resolve(lang, params=params))
        
        return "\n".join(result)
```

## Key Distinction

| Concept | Layer | Purpose | Example |
|---------|-------|---------|---------|
| **state** | Activity | Business logic & data | `{"offset": 0, "products": [...]}` |
| **params** | View | String formatting only | `{"name": "Ali", "price": 100}` |

### Why This Matters

```python
# ❌ BAD: View knows about business state
text.resolve('uz', state={"offset": 5, "products": [...]})  # Too much info!

# ✅ GOOD: View only gets formatting params
text.resolve('uz', params={"name": "iPhone"})  # Just what it needs!
```

## Benefits

1. **Clear Responsibility**
   - Activity: business logic + state
   - ViewBuilder: visibility logic
   - View: presentation only

2. **No Coupling**
   - View doesn't know about Activity's state structure
   - View can be reused in different contexts
   - Easy to test independently

3. **Type Safety**
   - `state` = business data (complex structure)
   - `params` = formatting data (simple key-value)
   - No confusion about what goes where

## Quick Reference

```python
# Create pure view
view = Text("Hello {name}", key="greet")

# Activity manages state
activity.state = {"user": {...}, "settings": {...}}

# ViewBuilder checks visibility using state
builder = ViewBuilder(activity.state)
builder.add_if(view, lambda s: s.get("user") is not None)

# View renders with params (NOT state!)
text = view.resolve('uz', params={"name": "Ali"})
```

**Remember:** View is dumb, Activity is smart! 🧠
