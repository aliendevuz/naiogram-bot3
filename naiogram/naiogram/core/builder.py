"""
ViewBuilder - Helper for building views with conditional visibility.

This is where visibility logic lives - Activity uses it to decide which views to show.
"""

from typing import Any, Callable, Dict, List, Optional
from .view import View


class ViewBuilder:
    """Helper class for building conditional views.
    
    Activity/Page uses this to manage which views are visible based on state.
    This separates presentation (View) from business logic (visibility rules).
    
    Example:
        builder = ViewBuilder(state)
        
        # Add always-visible view
        builder.add(header_text)
        
        # Add conditionally-visible view
        builder.add_if(
            admin_panel_text,
            condition=lambda s: s.get("is_admin", False)
        )
        
        # Get visible views
        visible_views = builder.get_visible()
    """
    
    def __init__(self, state: Dict[str, Any]):
        """
        Args:
            state: Current state dictionary
        """
        self.state = state
        self._items: List[tuple[View, Optional[Callable]]] = []
    
    def add(self, view: View) -> 'ViewBuilder':
        """Add always-visible view.
        
        Args:
            view: View to add
            
        Returns:
            Self for chaining
        """
        self._items.append((view, None))
        return self
    
    def add_if(
        self,
        view: View,
        condition: Callable[[Dict[str, Any]], bool]
    ) -> 'ViewBuilder':
        """Add conditionally-visible view.
        
        Args:
            view: View to add
            condition: Lambda that receives state and returns bool
            
        Returns:
            Self for chaining
        """
        self._items.append((view, condition))
        return self
    
    def get_visible(self) -> List[View]:
        """Get list of views that should be visible given current state.
        
        Returns:
            List of visible views
        """
        visible = []
        for view, condition in self._items:
            if condition is None or condition(self.state):
                visible.append(view)
        return visible
    
    def render_all(self, lang: str, params: Optional[Dict[str, Any]] = None) -> List[str]:
        """Render all visible views to strings.
        
        Views are rendered with optional params for {placeholder} formatting.
        Note: params are NOT business state - just formatting parameters.
        
        Args:
            lang: Language code
            params: Optional formatting parameters (e.g., {"name": "Ali"})
            
        Returns:
            List of rendered strings
        """
        return [
            view.resolve(lang, params)
            for view in self.get_visible()
        ]
    
    def render_joined(self, lang: str, params: Optional[Dict[str, Any]] = None, separator: str = "\n") -> str:
        """Render all visible views and join them.
        
        Args:
            lang: Language code
            params: Optional formatting parameters (e.g., {"name": "Ali"})
            separator: String to join with (default: newline)
            
        Returns:
            Single joined string
        """
        return separator.join(self.render_all(lang, params))
