from src.view.home import _welcome, _name

# Test basic text
print("Basic text:", _welcome.resolve('uz', {}))

# Test with params
print("With params:", _name.resolve('uz', {'name': 'Ibrohim'}))

# Test if singleton works
from src.view.home import _bye
print("\nSingleton test:", _welcome._i18n is _bye._i18n)
