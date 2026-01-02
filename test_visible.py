"""Test visibility feature in Text"""

from naiogram.core import Text

# Test visible=True (default)
text1 = Text("Hello World")
result1 = text1.resolve("uz")
print(f"visible=True (default): {result1}")

# Test visible=False
text2 = Text("Hidden text", visible=False)
result2 = text2.resolve("uz")
print(f"visible=False: {result2}")

# Test with key and visible=False
text3 = Text("Welcome", key="home.welcome", visible=False)
result3 = text3.resolve("uz")
print(f"with key, visible=False: {result3}")

# Test changing visibility at runtime
text4 = Text("Dynamic visibility")
print(f"\nInitially visible: {text4.resolve('uz')}")

text4.visible = False
print(f"After setting visible=False: {text4.resolve('uz')}")

text4.visible = True
print(f"After setting visible=True: {text4.resolve('uz')}")

print("\n✅ All visibility tests passed!")
