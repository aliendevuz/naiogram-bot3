"""
Page - Complete Telegram message template.

Page is not a View - it's a high-level template that combines
Layout, InlineKeyboard, and ReplyKeyboard to create complete messages.
"""

from typing import Any, Dict, Optional, Union
from .layout import Layout
from .keyboard import InlineKeyboard, ReplyKeyboard
from .text import Text


class Page:
    """Complete message page template for Telegram bot.
    
    Page combines all view components into a complete message structure.
    It's not a View itself - it's a template that uses state from Activity
    to render complete Telegram messages.
    
    Components:
    - layout: Main message content (Text, Layout, etc.)
    - inline_keyboard: Optional inline keyboard
    - reply_keyboard: Optional reply keyboard
    
    Features:
    - No internal state (uses Activity state)
    - Renders complete message with all components
    - Supports i18n through all child views
    - Returns Telegram-ready message structure
    
    Examples:
        # Simple text page
        page = Page(
            layout=Text("Welcome!", key="welcome.message")
        )
        message = page.render('uz')
        # → {"text": "Xush kelibsiz!"}
        
        # Page with inline keyboard
        page = Page(
            layout=Layout([
                Text("Choose an option:", key="menu.title"),
                Text("Current balance: ${balance}")
            ], separator="\\n\\n"),
            inline_keyboard=InlineKeyboard([
                InlineRow([
                    InlineButton("Deposit", callback_data="deposit"),
                    InlineButton("Withdraw", callback_data="withdraw")
                ])
            ])
        )
        message = page.render('uz', state={"balance": 1000})
        # → {
        #     "text": "Tanglang:\\n\\nJoriy balans: $1000",
        #     "inline_keyboard": [[...]]
        # }
        
        # Full page with both keyboards
        page = Page(
            layout=Text("Main Menu", key="menu.main"),
            inline_keyboard=InlineKeyboard([...]),
            reply_keyboard=ReplyKeyboard([...])
        )
    """
    
    def __init__(
        self,
        layout: Optional[Union[Text, Layout]] = None,
        inline_keyboard: Optional[InlineKeyboard] = None,
        reply_keyboard: Optional[ReplyKeyboard] = None
    ):
        """
        Args:
            layout: Main message content (Text or Layout)
            inline_keyboard: Optional inline keyboard
            reply_keyboard: Optional reply keyboard
        """
        self.layout = layout
        self.inline_keyboard = inline_keyboard
        self.reply_keyboard = reply_keyboard
    
    def render(
        self, 
        lang: str, 
        state: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Render complete message structure.
        
        Resolves all components and returns Telegram-ready message dict.
        Uses state from Activity for dynamic content.
        
        Args:
            lang: Language code for i18n translation
            state: State dict from Activity (for params/formatting)
            
        Returns:
            Dict with message structure:
            {
                "text": "message text",
                "inline_keyboard": [[...]],  # if present
                "reply_keyboard": {...}      # if present
            }
        """
        result = {}
        
        # Render main content (layout)
        if self.layout:
            resolved_layout = self.layout.resolve(lang, state)
            
            if resolved_layout is not None:
                # Convert to text string
                if isinstance(resolved_layout, str):
                    result["text"] = resolved_layout
                elif isinstance(resolved_layout, list):
                    # Layout returned list - join items
                    text_parts = self._extract_text_parts(resolved_layout)
                    if text_parts:
                        result["text"] = "\n".join(text_parts)
                else:
                    result["text"] = str(resolved_layout)
        
        # Render inline keyboard
        if self.inline_keyboard:
            resolved_inline = self.inline_keyboard.resolve(lang, state)
            if resolved_inline:
                result["inline_keyboard"] = resolved_inline
        
        # Render reply keyboard
        if self.reply_keyboard:
            resolved_reply = self.reply_keyboard.resolve(lang, state)
            if resolved_reply:
                result["reply_keyboard"] = resolved_reply
        
        return result
    
    def _extract_text_parts(self, items: list) -> list:
        """Extract text strings from resolved layout.
        
        Recursively extracts text from nested structures.
        Filters out button dicts and nested lists.
        
        Args:
            items: List of resolved items
            
        Returns:
            List of text strings
        """
        text_parts = []
        
        for item in items:
            if isinstance(item, str):
                text_parts.append(item)
            elif isinstance(item, list):
                # Recursively process nested lists
                nested_parts = self._extract_text_parts(item)
                if nested_parts:
                    text_parts.extend(nested_parts)
            # Skip dicts (buttons)
        
        return text_parts
    
    def __repr__(self):
        components = []
        if self.layout:
            components.append("layout")
        if self.inline_keyboard:
            components.append("inline_keyboard")
        if self.reply_keyboard:
            components.append("reply_keyboard")
        
        components_str = ", ".join(components) if components else "empty"
        return f"Page({components_str})"
