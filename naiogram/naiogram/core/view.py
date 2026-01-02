"""
View - Base class for all UI elements.

Pure presentation layer - only handles rendering, no business logic.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional


class View(ABC):
    """Abstract base class for all view elements.
    
    View is a pure presentation component that only knows how to render itself.
    It does NOT handle:
    - Visibility logic (handled by Activity/Page)
    - State management (handled by Activity)
    - User interactions (handled by Activity)
    
    It ONLY handles:
    - Rendering text with i18n support
    - Formatting strings with provided parameters
    """
    
    def __init__(self, visible: bool = True):
        """Initialize view with visibility state.
        
        Args:
            visible: Whether this view should be rendered (default: True)
        """
        self.visible = visible
    
    @abstractmethod
    def resolve(self, lang: str, params: Optional[Dict[str, Any]] = None) -> Optional[str]:
        """Resolve this view to final string representation.
        
        Translates the text and formats it with provided parameters.
        Returns None if view is not visible.
        
        Args:
            lang: Language code (e.g., 'uz', 'ru', 'en')
            params: Optional dict for {placeholder} formatting (e.g., {"name": "Ali"})
                   This is NOT business state - just formatting parameters.
            
        Returns:
            Rendered string (translated and formatted), or None if not visible
        """
        pass
