"""
Advanced view wrappers - Dots and Numbers.

These views wrap other views (Text, InlineButton, ReplyButton) and add
prefixes to their text content.
"""

from typing import Any, Dict, List, Optional, Union
from .view import View
from .text import Text
from .button import InlineButton, ReplyButton


class Dots(View):
    """Wrapper view that adds bullet points to items.
    
    Wraps a list of views and adds a prefix/suffix to each item's text.
    Works with Text, InlineButton, and ReplyButton.
    
    Examples:
        # Default bullets
        items = [
            Text("First item", key="list.first"),
            Text("Second item", key="list.second")
        ]
        dots = Dots(items)
        dots.resolve('uz')  # → ["• First item", "• Second item"]
        
        # Custom prefix/suffix
        dots = Dots(items, prefix="→ ", suffix=" ←")
        dots.resolve('uz')  # → ["→ First item ←", "→ Second item ←"]
        
        # With buttons
        buttons = [
            InlineButton("Option 1", callback_data="opt1", key="btn.opt1"),
            InlineButton("Option 2", callback_data="opt2", key="btn.opt2")
        ]
        dots = Dots(buttons, prefix="✓ ")
        # Returns buttons with modified text
    """
    
    def __init__(
        self,
        items: List[View],
        prefix: str = "• ",
        suffix: str = "",
        visible: bool = True
    ):
        """
        Args:
            items: List of views to wrap (Text, InlineButton, ReplyButton)
            prefix: String to prepend to each item's text (default: "• ")
            suffix: String to append to each item's text (default: "")
            visible: Whether this wrapper should be rendered (default: True)
        """
        super().__init__(visible=visible)
        self.items = items
        self.prefix = prefix
        self.suffix = suffix
    
    def resolve(
        self, 
        lang: str, 
        params: Optional[Dict[str, Any]] = None
    ) -> Optional[List[Union[str, Dict[str, Any]]]]:
        """Resolve all items with dot prefixes.
        
        Returns None if not visible.
        Returns list of resolved items (strings for Text, dicts for Buttons).
        Each item's text is modified with prefix/suffix.
        
        Args:
            lang: Language code for translation
            params: Parameters to pass to all child views
            
        Returns:
            List of resolved items with dots, or None if not visible
        """
        if not self.visible:
            return None
        
        results = []
        
        for item in self.items:
            resolved = item.resolve(lang, params)
            
            if resolved is not None:
                # Check if it's a button (dict) or text (string)
                if isinstance(resolved, dict):
                    # Button: modify the 'text' key
                    resolved = resolved.copy()  # Don't modify original
                    resolved['text'] = f"{self.prefix}{resolved['text']}{self.suffix}"
                else:
                    # Text: modify the string directly
                    resolved = f"{self.prefix}{resolved}{self.suffix}"
                
                results.append(resolved)
        
        return results if results else None
    
    def __repr__(self):
        return f"Dots({len(self.items)} items, prefix={self.prefix!r})"


class Numbers(View):
    """Wrapper view that adds sequential numbers to items.
    
    Wraps a list of views and adds numbered prefixes to each item's text.
    Works with Text, InlineButton, and ReplyButton.
    
    Features:
    - offset: Start numbering from a specific number
    - reverse: Number in reverse order (countdown)
    - format: Custom number format string (e.g., "{n}. ", "({n}) ", "[{n}] ")
    
    Examples:
        # Default numbering (1, 2, 3...)
        items = [
            Text("First", key="item.first"),
            Text("Second", key="item.second"),
            Text("Third", key="item.third")
        ]
        numbers = Numbers(items)
        numbers.resolve('uz')  # → ["1. First", "2. Second", "3. Third"]
        
        # Start from 0
        numbers = Numbers(items, offset=0)
        # → ["0. First", "1. Second", "2. Third"]
        
        # Countdown
        numbers = Numbers(items, offset=3, reverse=True)
        # → ["3. Third", "2. Second", "1. First"]
        
        # Custom format
        numbers = Numbers(items, format="({n}) ")
        # → ["(1) First", "(2) Second", "(3) Third"]
        
        # With buttons
        buttons = [
            InlineButton("Red", callback_data="red", key="color.red"),
            InlineButton("Green", callback_data="green", key="color.green")
        ]
        numbers = Numbers(buttons, format="[{n}] ")
        # Returns buttons with numbered text
    """
    
    def __init__(
        self,
        items: List[View],
        offset: int = 1,
        reverse: bool = False,
        format: str = "{n}. ",
        visible: bool = True
    ):
        """
        Args:
            items: List of views to wrap (Text, InlineButton, ReplyButton)
            offset: Starting number (default: 1)
            reverse: If True, number in reverse order (default: False)
            format: Number format string with {n} placeholder (default: "{n}. ")
            visible: Whether this wrapper should be rendered (default: True)
        """
        super().__init__(visible=visible)
        self.items = items
        self.offset = offset
        self.reverse = reverse
        self.format = format
    
    def resolve(
        self, 
        lang: str, 
        params: Optional[Dict[str, Any]] = None
    ) -> Optional[List[Union[str, Dict[str, Any]]]]:
        """Resolve all items with number prefixes.
        
        Returns None if not visible.
        Returns list of resolved items (strings for Text, dicts for Buttons).
        Each item's text is modified with sequential number.
        
        Args:
            lang: Language code for translation
            params: Parameters to pass to all child views
            
        Returns:
            List of resolved items with numbers, or None if not visible
        """
        if not self.visible:
            return None
        
        results = []
        
        for i, item in enumerate(self.items):
            resolved = item.resolve(lang, params)
            
            if resolved is not None:
                # Calculate number
                if self.reverse:
                    # Countdown: offset is the starting (highest) number
                    num = self.offset - i
                else:
                    # Count up: offset is the starting number
                    num = self.offset + i
                
                prefix = self.format.format(n=num)
                
                # Check if it's a button (dict) or text (string)
                if isinstance(resolved, dict):
                    # Button: modify the 'text' key
                    resolved = resolved.copy()  # Don't modify original
                    resolved['text'] = f"{prefix}{resolved['text']}"
                else:
                    # Text: modify the string directly
                    resolved = f"{prefix}{resolved}"
                
                results.append(resolved)
        
        return results if results else None
    
    def __repr__(self):
        reverse_str = ", reverse=True" if self.reverse else ""
        return f"Numbers({len(self.items)} items, offset={self.offset}{reverse_str})"
