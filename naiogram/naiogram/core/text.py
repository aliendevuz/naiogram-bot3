"""
Text - View element for displaying translatable text.

Pure presentation component - only handles text rendering with i18n support.
"""

from typing import Any, Dict, Optional
from .view import View


class Text(View):
    """Text view with i18n support.
    
    A pure presentation component that handles translation and string formatting.
    It does NOT handle:
    - Visibility logic (handled by Activity/ViewBuilder)
    - Business state management (handled by Activity)
    - Business logic or decisions
    
    Can accept:
    1. Plain string: Text("Hello") - no translation
    2. i18n key: Text(_welcome, key="home.welcome") - translatable
    3. Template with placeholders: Text("Hello {name}") - formatted during resolve
    
    Examples:
        # Plain text
        Text("Static text")
        
        # Translatable (will be auto-converted by fix script)
        Text(_welcome, key="home.welcome")
        
        # With placeholders (formatted during render)
        text = Text("Hello {name}", key="greet.user")
        text.resolve('uz', params={"name": "Ali"})  # → "Salom Ali"
    """
    
    def __init__(
        self,
        value: str,
        key: Optional[str] = None,
        i18n=None,
        visible: bool = True
    ):
        """
        Args:
            value: Default text value (used if key is None or i18n fails)
            key: Optional i18n key (e.g., "home.welcome")
            i18n: Optional I18n instance (auto-created if None)
            visible: Whether this text should be rendered (default: True)
        """
        super().__init__(visible=visible)
        self.value = value
        self.key = key
        self._i18n = i18n  # Will be lazy-loaded if needed
    
    def set_i18n(self, i18n):
        """Inject i18n instance for translation lookup.
        
        Called by framework during initialization.
        """
        self._i18n = i18n
    
    def resolve(self, lang: str, params: Optional[Dict[str, Any]] = None) -> Optional[str]:
        """Resolve text to final string.
        
        Translates text and formats it with provided parameters.
        View doesn't know about business state - params are just for {placeholder} formatting.
        Returns None if text is not visible.
        
        Logic:
        1. Check visibility - return None if not visible
        2. If key is provided and i18n available, get translation
        3. Otherwise use default value
        4. If params provided and text contains {placeholders}, format it
        
        Args:
            lang: Language code
            params: Optional dict for formatting {placeholders} (e.g., {"name": "Ali"})
                   NOT business state - just string formatting parameters.
            
        Returns:
            Translated and formatted text, or None if not visible
        """
        # Check visibility first
        if not self.visible:
            return None
        
        # Lazy load I18n if needed
        if self.key and self._i18n is None:
            from .i18n import I18n
            self._i18n = I18n.get_instance()
        
        # Get text (translated or default)
        if self.key and self._i18n:
            try:
                text = self._i18n.get(lang, self.key)
            except (KeyError, Exception):
                # Fallback to default value if translation fails
                text = self.value
        else:
            text = self.value
        
        # Apply formatting if needed
        if params and '{' in text:
            try:
                text = text.format(**params)
            except (KeyError, ValueError):
                # If formatting fails, return as-is
                pass
        
        return text
    
    def __repr__(self):
        key_part = f", key={self.key!r}" if self.key else ""
        return f"Text({self.value!r}{key_part})"
