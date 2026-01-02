"""
Layout and List - Advanced structured views.

Layout: Static container that preserves order and supports nesting.
List: Dynamic list that can contain complex Layouts.
"""

from typing import Any, Dict, List as ListType, Optional, Union
from .view import View


class Layout(View):
    """Static layout container with nested structure support.
    
    Layout is a structured container that holds multiple views in a specific order.
    It supports nesting - layouts can contain other layouts.
    
    Features:
    - Preserves view order
    - Supports nesting (layouts within layouts)
    - Can mix any view types (Text, Buttons, Dots, Numbers, etc.)
    - Returns structured data when resolved
    
    Examples:
        # Simple layout
        header = Layout([
            Text("Welcome!", key="welcome.title"),
            Text("Please choose an option:", key="welcome.subtitle")
        ])
        header.resolve('uz')  # → ["Xush kelibsiz!", "Iltimos tanlang:"]
        
        # Nested layout
        menu = Layout([
            Text("Main Menu", key="menu.title"),
            Layout([  # Nested layout
                Text("Option 1"),
                Text("Option 2")
            ]),
            InlineButton("Back", callback_data="back", key="btn.back")
        ])
        
        # Complex structure
        card = Layout([
            Text("Product: {name}"),
            Text("Price: ${price}"),
            Layout([
                InlineButton("Buy", callback_data="buy_{id}"),
                InlineButton("Details", callback_data="details_{id}")
            ])
        ])
        card.resolve('uz', params={"name": "iPhone", "price": 999, "id": "123"})
    """
    
    def __init__(
        self,
        items: ListType[View],
        separator: Optional[str] = None,
        visible: bool = True
    ):
        """
        Args:
            items: List of views to organize in layout
            separator: Optional separator to join string results (default: None)
                      If provided, string items will be joined with this separator
            visible: Whether this layout should be rendered (default: True)
        """
        super().__init__(visible=visible)
        self.items = items
        self.separator = separator
    
    def resolve(
        self, 
        lang: str, 
        params: Optional[Dict[str, Any]] = None
    ) -> Optional[Union[ListType[Any], str]]:
        """Resolve all items in layout preserving structure.
        
        Returns None if not visible.
        Returns list of resolved items (preserving nested structure).
        If separator is provided, joins string items into single string.
        
        Args:
            lang: Language code for translation
            params: Parameters to pass to all child views
            
        Returns:
            List of resolved items (or joined string if separator provided), 
            or None if not visible
        """
        if not self.visible:
            return None
        
        results = []
        
        for item in self.items:
            resolved = item.resolve(lang, params)
            
            if resolved is not None:
                results.append(resolved)
        
        if not results:
            return None
        
        # If separator provided and all results are strings, join them
        if self.separator is not None:
            # Check if all results are strings (not dicts or lists)
            if all(isinstance(r, str) for r in results):
                return self.separator.join(results)
        
        return results
    
    def __repr__(self):
        sep_str = f", separator={self.separator!r}" if self.separator else ""
        return f"Layout({len(self.items)} items{sep_str})"


class List(View):
    """Advanced list view that can contain complex Layouts.
    
    List is more advanced than Dots/Numbers - it can handle complex structures
    where each item is a Layout containing multiple views.
    
    Features:
    - Can contain Layouts (complex structured items)
    - Optional prefix/numbering for each item
    - Supports nesting and complex structures
    - Each item can have different internal structure
    
    Examples:
        # List of simple texts (like Dots but more flexible)
        items = [
            Layout([Text("Item 1")]),
            Layout([Text("Item 2")]),
            Layout([Text("Item 3")])
        ]
        list_view = List(items)
        
        # List of complex layouts
        products = [
            Layout([
                Text("iPhone 15"),
                Text("$999"),
                InlineButton("Buy", callback_data="buy_1")
            ]),
            Layout([
                Text("Samsung S24"),
                Text("$899"),
                InlineButton("Buy", callback_data="buy_2")
            ])
        ]
        list_view = List(products, numbered=True)
        # Each item will be numbered: 1. [iPhone, $999, {button}], 2. [...]
        
        # With custom prefix
        list_view = List(products, prefix="→ ")
    """
    
    def __init__(
        self,
        items: ListType[Union[Layout, View]],
        numbered: bool = False,
        offset: int = 1,
        reverse: bool = False,
        prefix: Optional[str] = None,
        format: str = "{n}. ",
        visible: bool = True
    ):
        """
        Args:
            items: List of Layouts or Views
            numbered: If True, add numbers to each item (default: False)
            offset: Starting number for numbering (default: 1)
            reverse: If True, count in reverse (default: False)
            prefix: Optional prefix for each item (alternative to numbered)
            format: Number format string with {n} placeholder (default: "{n}. ")
            visible: Whether this list should be rendered (default: True)
        """
        super().__init__(visible=visible)
        self.items = items
        self.numbered = numbered
        self.offset = offset
        self.reverse = reverse
        self.prefix = prefix
        self.format = format
    
    def _add_prefix_to_first_text(
        self, 
        resolved_item: Any, 
        prefix: str
    ) -> Any:
        """Add prefix to the first text element in resolved item.
        
        Handles different structures:
        - String: add prefix directly
        - Dict (button): add prefix to 'text' key
        - List: recursively find first text/button and add prefix
        """
        if isinstance(resolved_item, str):
            return f"{prefix}{resolved_item}"
        elif isinstance(resolved_item, dict) and 'text' in resolved_item:
            resolved_item = resolved_item.copy()
            resolved_item['text'] = f"{prefix}{resolved_item['text']}"
            return resolved_item
        elif isinstance(resolved_item, list) and resolved_item:
            # Find first text or button in list and add prefix
            modified = False
            result = []
            for item in resolved_item:
                if not modified and (isinstance(item, str) or 
                                    (isinstance(item, dict) and 'text' in item)):
                    result.append(self._add_prefix_to_first_text(item, prefix))
                    modified = True
                else:
                    result.append(item)
            return result
        
        return resolved_item
    
    def resolve(
        self, 
        lang: str, 
        params: Optional[Dict[str, Any]] = None
    ) -> Optional[ListType[Any]]:
        """Resolve all items in list with optional numbering/prefix.
        
        Returns None if not visible.
        Returns list where each element is a resolved Layout.
        
        Args:
            lang: Language code for translation
            params: Parameters to pass to all child items
            
        Returns:
            List of resolved items with prefixes/numbers, or None if not visible
        """
        if not self.visible:
            return None
        
        results = []
        visible_count = 0  # Count only visible items for numbering
        
        for item in self.items:
            resolved = item.resolve(lang, params)
            
            if resolved is not None:
                # Add prefix or number if needed
                if self.numbered:
                    # Calculate number based on visible items count
                    if self.reverse:
                        num = self.offset - visible_count
                    else:
                        num = self.offset + visible_count
                    prefix = self.format.format(n=num)
                    resolved = self._add_prefix_to_first_text(resolved, prefix)
                elif self.prefix:
                    resolved = self._add_prefix_to_first_text(resolved, self.prefix)
                
                results.append(resolved)
                visible_count += 1
        
        return results if results else None
    
    def __repr__(self):
        style = "numbered" if self.numbered else f"prefix={self.prefix!r}" if self.prefix else "plain"
        return f"List({len(self.items)} items, {style})"
