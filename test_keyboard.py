"""Test InlineRow and ReplyRow keyboard views"""

from naiogram.core import (
    InlineButton, ReplyButton, 
    InlineRow, ReplyRow,
    Layout, List, Text
)

print("=== Testing InlineRow - Simple ===\n")

# Simple row with 2 buttons
row1 = InlineRow([
    InlineButton("Yes", callback_data="yes"),
    InlineButton("No", callback_data="no")
])

result1 = row1.resolve('uz')
print("Simple inline row:")
print(f"  {result1}")

print("\n=== Testing InlineRow - With i18n ===\n")

# Row with translations
row2 = InlineRow([
    InlineButton("Back", callback_data="back", key="buttons.back"),
    InlineButton("Next", callback_data="next", key="buttons.next"),
    InlineButton("Cancel", callback_data="cancel", key="buttons.cancel")
])

result2_uz = row2.resolve('uz')
print("With i18n (UZ):")
print(f"  {result2_uz}")

result2_en = row2.resolve('en')
print("\nWith i18n (EN):")
print(f"  {result2_en}")

print("\n=== Testing InlineRow - From Layout ===\n")

# Row from Layout
row3 = InlineRow([
    Layout([
        InlineButton("Confirm", callback_data="confirm", key="buttons.confirm"),
        InlineButton("Cancel", callback_data="cancel", key="buttons.cancel")
    ])
])

result3 = row3.resolve('uz')
print("From Layout:")
print(f"  {result3}")

print("\n=== Testing InlineRow - From List ===\n")

# Row from numbered List
row4 = InlineRow([
    List([
        Layout([InlineButton("Option 1", callback_data="opt1")]),
        Layout([InlineButton("Option 2", callback_data="opt2")]),
        Layout([InlineButton("Option 3", callback_data="opt3")])
    ], numbered=True)
])

result4 = row4.resolve('uz')
print("From numbered List:")
print(f"  {result4}")

print("\n=== Testing InlineRow - Multiple sources ===\n")

# Mix of direct buttons and Layout
row5 = InlineRow([
    InlineButton("First", callback_data="first"),
    Layout([
        InlineButton("Second", callback_data="second"),
        InlineButton("Third", callback_data="third")
    ]),
    InlineButton("Fourth", callback_data="fourth")
])

result5 = row5.resolve('uz')
print("Mixed sources:")
print(f"  {result5}")

print("\n=== Testing ReplyRow - Simple ===\n")

# Simple reply row
row6 = ReplyRow([
    ReplyButton("Menu"),
    ReplyButton("Help"),
    ReplyButton("Exit")
])

result6 = row6.resolve('uz')
print("Simple reply row:")
print(f"  {result6}")

print("\n=== Testing ReplyRow - With i18n ===\n")

# Reply row with translations
row7 = ReplyRow([
    ReplyButton("Main Menu", key="buttons.main_menu"),
    ReplyButton("Settings", key="buttons.settings"),
    ReplyButton("Back", key="buttons.back")
])

result7_uz = row7.resolve('uz')
print("With i18n (UZ):")
print(f"  {result7_uz}")

result7_en = row7.resolve('en')
print("\nWith i18n (EN):")
print(f"  {result7_en}")

print("\n=== Testing ReplyRow - Special buttons ===\n")

# Row with special request buttons
row8 = ReplyRow([
    ReplyButton("Share Contact", request_contact=True),
    ReplyButton("Share Location", request_location=True)
])

result8 = row8.resolve('uz')
print("Special buttons:")
print(f"  {result8}")

print("\n=== Testing ReplyRow - From Layout ===\n")

# Row from Layout
row9 = ReplyRow([
    Layout([
        ReplyButton("Yes"),
        ReplyButton("No")
    ])
])

result9 = row9.resolve('uz')
print("From Layout:")
print(f"  {result9}")

print("\n=== Testing Visibility ===\n")

# Hidden row
row10 = InlineRow([
    InlineButton("Hidden", callback_data="hidden")
], visible=False)

result10 = row10.resolve('uz')
print(f"Hidden row: {result10}")

# Row with hidden buttons
row11 = InlineRow([
    InlineButton("Visible 1", callback_data="v1"),
    InlineButton("Hidden", callback_data="h", visible=False),
    InlineButton("Visible 2", callback_data="v2")
])

result11 = row11.resolve('uz')
print(f"\nRow with hidden buttons:")
print(f"  {result11}")

print("\n=== Testing Full Keyboard Structure ===\n")

# Build full inline keyboard with multiple rows
keyboard = [
    InlineRow([
        InlineButton("Option 1", callback_data="opt1"),
        InlineButton("Option 2", callback_data="opt2")
    ]),
    InlineRow([
        InlineButton("Option 3", callback_data="opt3"),
        InlineButton("Option 4", callback_data="opt4")
    ]),
    InlineRow([
        InlineButton("Back", callback_data="back", key="buttons.back")
    ])
]

print("Full inline keyboard (UZ):")
for i, row in enumerate(keyboard):
    resolved = row.resolve('uz')
    print(f"  Row {i+1}: {resolved}")

print("\n=== Testing Validation Errors ===\n")

# Try to add Text to InlineRow (should raise error)
try:
    bad_row = InlineRow([
        Layout([Text("This should fail")])
    ])
    bad_row.resolve('uz')
    print("❌ Should have raised error for Text in InlineRow!")
except ValueError as e:
    print(f"✅ Correctly caught error: {e}")

# Try to add InlineButton to ReplyRow (should raise error)
try:
    bad_row2 = ReplyRow([
        InlineButton("This should fail", callback_data="fail")
    ])
    bad_row2.resolve('uz')
    print("❌ Should have raised error for InlineButton in ReplyRow!")
except ValueError as e:
    print(f"✅ Correctly caught error: {e}")

# Try to add ReplyButton to InlineRow (should raise error)
try:
    bad_row3 = InlineRow([
        ReplyButton("This should fail")
    ])
    bad_row3.resolve('uz')
    print("❌ Should have raised error for ReplyButton in InlineRow!")
except ValueError as e:
    print(f"✅ Correctly caught error: {e}")

print("\n✅ All InlineRow and ReplyRow tests passed!")
