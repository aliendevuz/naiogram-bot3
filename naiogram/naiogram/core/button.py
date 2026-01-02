"""
Button - View elements for Telegram inline and reply keyboards.

Pure presentation components - handle button rendering with i18n support.
"""

from typing import Any, Dict, Optional
from .view import View


class InlineButton(View):
    """Inline keyboard button with i18n support.
    
    Telegram inline button that appears below messages with callback/url actions.
    
    Properties (only ONE action property should be set):
    - callback_data: Data sent back to bot when clicked
    - url: HTTP/HTTPS URL to open
    - switch_inline_query: Switch to inline mode with query
    - switch_inline_query_current_chat: Switch to inline mode in current chat
    - pay: Payment button (value should be True)
    - login_url: Telegram Login URL
    
    Examples:
        # Callback button
        InlineButton("Click me", callback_data="action_1", key="button.click")
        
        # URL button
        InlineButton("Open website", url="https://example.com", key="button.website")
        
        # Dynamic text with i18n
        btn = InlineButton(_back, callback_data="go_back", key="buttons.back")
        btn.resolve('uz')  # → {"text": "Orqaga", "callback_data": "go_back"}
    """
    
    def __init__(
        self,
        text: str,
        callback_data: Optional[str] = None,
        url: Optional[str] = None,
        switch_inline_query: Optional[str] = None,
        switch_inline_query_current_chat: Optional[str] = None,
        pay: Optional[bool] = None,
        login_url: Optional[str] = None,
        key: Optional[str] = None,
        i18n=None,
        visible: bool = True
    ):
        """
        Args:
            text: Button text (can be i18n variable)
            callback_data: Callback data to send
            url: URL to open
            switch_inline_query: Inline query to switch to
            switch_inline_query_current_chat: Inline query in current chat
            pay: Payment button flag
            login_url: Telegram login URL
            key: Optional i18n key for text translation
            i18n: Optional I18n instance (auto-created if None)
            visible: Whether this button should be rendered (default: True)
        """
        super().__init__(visible=visible)
        self.text = text
        self.callback_data = callback_data
        self.url = url
        self.switch_inline_query = switch_inline_query
        self.switch_inline_query_current_chat = switch_inline_query_current_chat
        self.pay = pay
        self.login_url = login_url
        self.key = key
        self._i18n = i18n
        
        # Validate: only one action property
        actions = [
            callback_data, url, switch_inline_query,
            switch_inline_query_current_chat, pay, login_url
        ]
        non_none_actions = [a for a in actions if a is not None]
        if len(non_none_actions) > 1:
            raise ValueError(
                "InlineButton can have only ONE action property "
                "(callback_data, url, switch_inline_query, etc.)"
            )
    
    def resolve(self, lang: str, params: Optional[Dict[str, Any]] = None) -> Optional[Dict[str, Any]]:
        """Resolve button to dictionary representation.
        
        Translates button text and returns button data dict.
        Returns None if button is not visible.
        
        Args:
            lang: Language code for text translation
            params: Optional dict for {placeholder} formatting in text
            
        Returns:
            Button dict with translated text and action properties, or None if not visible
        """
        # Check visibility first
        if not self.visible:
            return None
        
        # Lazy load I18n if needed
        if self.key and self._i18n is None:
            from .i18n import I18n
            self._i18n = I18n.get_instance()
        
        # Get translated text
        if self.key and self._i18n:
            try:
                text = self._i18n.get(lang, self.key)
            except (KeyError, Exception):
                text = self.text
        else:
            text = self.text
        
        # Apply formatting if needed
        if params and '{' in text:
            try:
                text = text.format(**params)
            except (KeyError, ValueError):
                pass
        
        # Build button dict
        button = {"text": text}
        
        if self.callback_data is not None:
            button["callback_data"] = self.callback_data
        if self.url is not None:
            button["url"] = self.url
        if self.switch_inline_query is not None:
            button["switch_inline_query"] = self.switch_inline_query
        if self.switch_inline_query_current_chat is not None:
            button["switch_inline_query_current_chat"] = self.switch_inline_query_current_chat
        if self.pay is not None:
            button["pay"] = self.pay
        if self.login_url is not None:
            button["login_url"] = self.login_url
        
        return button
    
    def __repr__(self):
        key_part = f", key={self.key!r}" if self.key else ""
        action = "callback_data" if self.callback_data else \
                 "url" if self.url else \
                 "switch_inline_query" if self.switch_inline_query else \
                 "other"
        return f"InlineButton({self.text!r}, {action}=...{key_part})"


class ReplyButton(View):
    """Reply keyboard button with i18n support.
    
    Telegram reply button that appears as keyboard below input field.
    
    Properties (only ONE request property should be set):
    - request_contact: Request user's phone number
    - request_location: Request user's location
    - request_poll: Request poll creation
    - web_app: Web app configuration
    
    Examples:
        # Simple text button
        ReplyButton("Menu", key="button.menu")
        
        # Request contact
        ReplyButton("Share contact", request_contact=True, key="button.contact")
        
        # Request location
        ReplyButton("Share location", request_location=True, key="button.location")
    """
    
    def __init__(
        self,
        text: str,
        request_contact: Optional[bool] = None,
        request_location: Optional[bool] = None,
        request_poll: Optional[Dict[str, Any]] = None,
        web_app: Optional[Dict[str, str]] = None,
        key: Optional[str] = None,
        i18n=None,
        visible: bool = True
    ):
        """
        Args:
            text: Button text (can be i18n variable)
            request_contact: Request user's phone number
            request_location: Request user's location
            request_poll: Request poll (dict with poll config)
            web_app: Web app config (dict with 'url' key)
            key: Optional i18n key for text translation
            i18n: Optional I18n instance (auto-created if None)
            visible: Whether this button should be rendered (default: True)
        """
        super().__init__(visible=visible)
        self.text = text
        self.request_contact = request_contact
        self.request_location = request_location
        self.request_poll = request_poll
        self.web_app = web_app
        self.key = key
        self._i18n = i18n
        
        # Validate: only one request property
        requests = [request_contact, request_location, request_poll, web_app]
        non_none_requests = [r for r in requests if r is not None]
        if len(non_none_requests) > 1:
            raise ValueError(
                "ReplyButton can have only ONE request property "
                "(request_contact, request_location, request_poll, web_app)"
            )
    
    def resolve(self, lang: str, params: Optional[Dict[str, Any]] = None) -> Optional[Dict[str, Any]]:
        """Resolve button to dictionary representation.
        
        Translates button text and returns button data dict.
        Returns None if button is not visible.
        
        Args:
            lang: Language code for text translation
            params: Optional dict for {placeholder} formatting in text
            
        Returns:
            Button dict with translated text and request properties, or None if not visible
        """
        # Check visibility first
        if not self.visible:
            return None
        
        # Lazy load I18n if needed
        if self.key and self._i18n is None:
            from .i18n import I18n
            self._i18n = I18n.get_instance()
        
        # Get translated text
        if self.key and self._i18n:
            try:
                text = self._i18n.get(lang, self.key)
            except (KeyError, Exception):
                text = self.text
        else:
            text = self.text
        
        # Apply formatting if needed
        if params and '{' in text:
            try:
                text = text.format(**params)
            except (KeyError, ValueError):
                pass
        
        # Build button dict
        button = {"text": text}
        
        if self.request_contact is not None:
            button["request_contact"] = self.request_contact
        if self.request_location is not None:
            button["request_location"] = self.request_location
        if self.request_poll is not None:
            button["request_poll"] = self.request_poll
        if self.web_app is not None:
            button["web_app"] = self.web_app
        
        return button
    
    def __repr__(self):
        key_part = f", key={self.key!r}" if self.key else ""
        request = "request_contact" if self.request_contact else \
                  "request_location" if self.request_location else \
                  "request_poll" if self.request_poll else \
                  "web_app" if self.web_app else \
                  "none"
        return f"ReplyButton({self.text!r}, {request}{key_part})"
