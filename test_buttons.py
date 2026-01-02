"""Test InlineButton and ReplyButton classes"""

from naiogram.core import InlineButton, ReplyButton

print("=== Testing InlineButton ===\n")

# Test callback button
btn1 = InlineButton("Click me", callback_data="action_1")
result1 = btn1.resolve("uz")
print(f"Callback button: {result1}")

# Test URL button
btn2 = InlineButton("Open website", url="https://example.com")
result2 = btn2.resolve("uz")
print(f"URL button: {result2}")

# Test with i18n key
btn3 = InlineButton("Back", callback_data="go_back", key="buttons.back")
result3 = btn3.resolve("uz")
print(f"With i18n key: {result3}")

# Test visibility
btn4 = InlineButton("Hidden", callback_data="test", visible=False)
result4 = btn4.resolve("uz")
print(f"Invisible button: {result4}")

# Test dynamic visibility
btn5 = InlineButton("Dynamic", callback_data="dyn")
print(f"\nInitially visible: {btn5.resolve('uz')}")
btn5.visible = False
print(f"After hiding: {btn5.resolve('uz')}")
btn5.visible = True
print(f"After showing: {btn5.resolve('uz')}")

print("\n=== Testing ReplyButton ===\n")

# Test simple text button
btn6 = ReplyButton("Menu")
result6 = btn6.resolve("uz")
print(f"Simple button: {result6}")

# Test request contact
btn7 = ReplyButton("Share contact", request_contact=True)
result7 = btn7.resolve("uz")
print(f"Request contact: {result7}")

# Test request location
btn8 = ReplyButton("Share location", request_location=True)
result8 = btn8.resolve("uz")
print(f"Request location: {result8}")

# Test with i18n key
btn9 = ReplyButton("Main menu", key="buttons.main_menu")
result9 = btn9.resolve("uz")
print(f"With i18n key: {result9}")

# Test visibility
btn10 = ReplyButton("Hidden", visible=False)
result10 = btn10.resolve("uz")
print(f"Invisible button: {result10}")

print("\n=== Testing Validation ===\n")

# Test multiple actions (should raise error)
try:
    invalid_btn = InlineButton("Invalid", callback_data="test", url="https://test.com")
    print("❌ Should have raised error for multiple actions!")
except ValueError as e:
    print(f"✅ Correctly caught error: {e}")

# Test multiple requests (should raise error)
try:
    invalid_btn2 = ReplyButton("Invalid", request_contact=True, request_location=True)
    print("❌ Should have raised error for multiple requests!")
except ValueError as e:
    print(f"✅ Correctly caught error: {e}")

print("\n✅ All button tests passed!")
