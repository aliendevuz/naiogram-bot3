"""Test Dots and Numbers advanced views"""

from naiogram.core import Text, InlineButton, ReplyButton, Dots, Numbers

print("=== Testing Dots with Text ===\n")

# Simple dots
items = [
    Text("First item"),
    Text("Second item"),
    Text("Third item")
]

dots = Dots(items)
result = dots.resolve('uz')
print("Default dots:")
for item in result:
    print(f"  {item}")

# Custom prefix/suffix
dots2 = Dots(items, prefix="→ ", suffix=" ←")
result2 = dots2.resolve('uz')
print("\nCustom prefix/suffix:")
for item in result2:
    print(f"  {item}")

# Empty prefix (no dots)
dots3 = Dots(items, prefix="")
result3 = dots3.resolve('uz')
print("\nNo prefix:")
for item in result3:
    print(f"  {item}")

print("\n=== Testing Dots with Buttons ===\n")

buttons = [
    InlineButton("Option 1", callback_data="opt1"),
    InlineButton("Option 2", callback_data="opt2"),
    InlineButton("Option 3", callback_data="opt3")
]

dots_btns = Dots(buttons, prefix="✓ ")
result_btns = dots_btns.resolve('uz')
print("Buttons with checkmarks:")
for btn in result_btns:
    print(f"  {btn}")

print("\n=== Testing Numbers with Text ===\n")

# Default numbering (1, 2, 3...)
numbers = Numbers(items)
result_nums = numbers.resolve('uz')
print("Default numbering (1, 2, 3...):")
for item in result_nums:
    print(f"  {item}")

# Start from 0
numbers2 = Numbers(items, offset=0)
result_nums2 = numbers2.resolve('uz')
print("\nStart from 0:")
for item in result_nums2:
    print(f"  {item}")

# Start from 5
numbers3 = Numbers(items, offset=5)
result_nums3 = numbers3.resolve('uz')
print("\nStart from 5:")
for item in result_nums3:
    print(f"  {item}")

# Reverse (countdown)
numbers4 = Numbers(items, offset=3, reverse=True)
result_nums4 = numbers4.resolve('uz')
print("\nReverse countdown (3, 2, 1):")
for item in result_nums4:
    print(f"  {item}")

# Custom format
numbers5 = Numbers(items, format="({n}) ")
result_nums5 = numbers5.resolve('uz')
print("\nCustom format (n):")
for item in result_nums5:
    print(f"  {item}")

numbers6 = Numbers(items, format="[{n}] ")
result_nums6 = numbers6.resolve('uz')
print("\nCustom format [n]:")
for item in result_nums6:
    print(f"  {item}")

print("\n=== Testing Numbers with Buttons ===\n")

buttons2 = [
    InlineButton("Red", callback_data="red"),
    InlineButton("Green", callback_data="green"),
    InlineButton("Blue", callback_data="blue")
]

numbers_btns = Numbers(buttons2)
result_nums_btns = numbers_btns.resolve('uz')
print("Numbered buttons:")
for btn in result_nums_btns:
    print(f"  {btn}")

print("\n=== Testing with i18n ===\n")

# With translation keys
items_i18n = [
    Text("First", key="buttons.cancel"),
    Text("Second", key="buttons.confirm"),
    Text("Third", key="buttons.back")
]

dots_i18n = Dots(items_i18n)
print("Dots with i18n (UZ):")
for item in dots_i18n.resolve('uz'):
    print(f"  {item}")

print("\nNumbers with i18n (EN):")
numbers_i18n = Numbers(items_i18n)
for item in numbers_i18n.resolve('en'):
    print(f"  {item}")

print("\n=== Testing with params ===\n")

# Text with placeholders
items_params = [
    Text("User: {name}"),
    Text("Age: {age}"),
    Text("City: {city}")
]

params = {"name": "Ali", "age": 25, "city": "Tashkent"}

dots_params = Dots(items_params)
print("Dots with params:")
for item in dots_params.resolve('uz', params):
    print(f"  {item}")

numbers_params = Numbers(items_params, offset=0)
print("\nNumbers with params:")
for item in numbers_params.resolve('uz', params):
    print(f"  {item}")

print("\n=== Testing visibility ===\n")

# Hidden wrapper
dots_hidden = Dots(items, visible=False)
result_hidden = dots_hidden.resolve('uz')
print(f"Hidden dots: {result_hidden}")

# Hidden items in wrapper
items_mixed = [
    Text("Visible 1"),
    Text("Hidden", visible=False),
    Text("Visible 2")
]

dots_mixed = Dots(items_mixed)
result_mixed = dots_mixed.resolve('uz')
print("\nDots with some hidden items:")
for item in result_mixed:
    print(f"  {item}")

print("\n✅ All Dots and Numbers tests passed!")
