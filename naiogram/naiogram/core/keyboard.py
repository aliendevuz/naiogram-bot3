"""
Keyboard Rows - InlineRow and ReplyRow for organizing buttons.

These views organize buttons into rows for Telegram keyboards.
Also includes InlineKeyboard and ReplyKeyboard for complete keyboard structures.
"""

from typing import Any, Dict, List as ListType, Optional, Union
from .view import View
from .button import InlineButton, ReplyButton
from .layout import Layout, List


class InlineRow(View):
    """Inline keyboard row that organizes InlineButtons horizontally.
    
    InlineRow creates a horizontal row of inline buttons.
    Used to build inline keyboards with multiple buttons per row.
    
    Features:
    - Accepts InlineButton instances
    - Accepts Layout/List containing only InlineButtons
    - Does NOT accept Text or ReplyButton
    - Returns list of button dicts for Telegram API
    
    Examples:
        # Simple row with 2 buttons
        row = InlineRow([
            InlineButton("Yes", callback_data="yes", key="btn.yes"),
            InlineButton("No", callback_data="no", key="btn.no")
        ])
        row.resolve('uz')  # → [{'text': 'Ha', 'callback_data': 'yes'}, ...]
        
        # Row from Layout
        row = InlineRow([
            Layout([
                InlineButton("Back", callback_data="back", key="btn.back"),
                InlineButton("Next", callback_data="next", key="btn.next")
            ])
        ])
        
        # Row from numbered List
        row = InlineRow([
            List([
                Layout([InlineButton("Opt 1", callback_data="opt1")]),
                Layout([InlineButton("Opt 2", callback_data="opt2")])
            ], numbered=True)
        ])
    """
    
    def __init__(
        self,
        items: ListType[Union[InlineButton, Layout, List]],
        visible: bool = True
    ):
        """
        Args:
            items: List of InlineButtons, or Layouts/Lists containing InlineButtons
            visible: Whether this row should be rendered (default: True)
        """
        super().__init__(visible=visible)
        self.items = items
    
    def _validate_and_extract_buttons(
        self,
        resolved: Any,
        path: str = "item"
    ) -> ListType[Dict[str, Any]]:
        """Validate that resolved content contains only InlineButtons.
        
        Recursively extracts button dicts from nested structures.
        Raises ValueError if non-button content found.
        
        Args:
            resolved: Resolved view content
            path: Current path for error messages
            
        Returns:
            Flattened list of button dicts
            
        Raises:
            ValueError: If content contains Text or ReplyButton
        """
        if resolved is None:
            return []
        
        # Single button dict
        if isinstance(resolved, dict):
            # Check if it's a button (has 'text' and action keys)
            if 'text' in resolved:
                # Validate it's InlineButton (has callback_data, url, etc.)
                has_inline_action = any(
                    k in resolved for k in 
                    ['callback_data', 'url', 'switch_inline_query', 
                     'switch_inline_query_current_chat', 'pay', 'login_url']
                )
                if not has_inline_action:
                    raise ValueError(
                        f"{path}: InlineRow can only contain InlineButtons, "
                        f"not ReplyButtons or Text"
                    )
                return [resolved]
            return []
        
        # String (Text) - not allowed
        if isinstance(resolved, str):
            raise ValueError(
                f"{path}: InlineRow cannot contain Text elements. "
                f"Use only InlineButtons."
            )
        
        # List - recursively process
        if isinstance(resolved, list):
            buttons = []
            for i, item in enumerate(resolved):
                buttons.extend(
                    self._validate_and_extract_buttons(item, f"{path}[{i}]")
                )
            return buttons
        
        return []
    
    def resolve(
        self, 
        lang: str, 
        params: Optional[Dict[str, Any]] = None
    ) -> Optional[ListType[Dict[str, Any]]]:
        """Resolve row to list of button dicts.
        
        Returns None if not visible.
        Returns flattened list of InlineButton dicts.
        
        Args:
            lang: Language code for translation
            params: Parameters to pass to buttons
            
        Returns:
            List of button dicts, or None if not visible
            
        Raises:
            ValueError: If row contains non-InlineButton content
        """
        if not self.visible:
            return None
        
        all_buttons = []
        
        for i, item in enumerate(self.items):
            resolved = item.resolve(lang, params)
            buttons = self._validate_and_extract_buttons(resolved, f"item[{i}]")
            all_buttons.extend(buttons)
        
        return all_buttons if all_buttons else None
    
    def __repr__(self):
        return f"InlineRow({len(self.items)} items)"


class ReplyRow(View):
    """Reply keyboard row that organizes ReplyButtons horizontally.
    
    ReplyRow creates a horizontal row of reply buttons.
    Used to build reply keyboards with multiple buttons per row.
    
    Features:
    - Accepts ReplyButton instances
    - Accepts Layout/List containing only ReplyButtons
    - Does NOT accept Text or InlineButton
    - Returns list of button dicts for Telegram API
    
    Examples:
        # Simple row with 2 buttons
        row = ReplyRow([
            ReplyButton("Yes", key="btn.yes"),
            ReplyButton("No", key="btn.no")
        ])
        row.resolve('uz')  # → [{'text': 'Ha'}, {'text': 'Yo\'q'}]
        
        # Row with special buttons
        row = ReplyRow([
            ReplyButton("Share Contact", request_contact=True),
            ReplyButton("Share Location", request_location=True)
        ])
        
        # Row from Layout
        row = ReplyRow([
            Layout([
                ReplyButton("Menu", key="btn.menu"),
                ReplyButton("Back", key="btn.back")
            ])
        ])
    """
    
    def __init__(
        self,
        items: ListType[Union[ReplyButton, Layout, List]],
        visible: bool = True
    ):
        """
        Args:
            items: List of ReplyButtons, or Layouts/Lists containing ReplyButtons
            visible: Whether this row should be rendered (default: True)
        """
        super().__init__(visible=visible)
        self.items = items
    
    def _validate_and_extract_buttons(
        self,
        resolved: Any,
        path: str = "item"
    ) -> ListType[Dict[str, Any]]:
        """Validate that resolved content contains only ReplyButtons.
        
        Recursively extracts button dicts from nested structures.
        Raises ValueError if non-button content found.
        
        Args:
            resolved: Resolved view content
            path: Current path for error messages
            
        Returns:
            Flattened list of button dicts
            
        Raises:
            ValueError: If content contains Text or InlineButton
        """
        if resolved is None:
            return []
        
        # Single button dict
        if isinstance(resolved, dict):
            # Check if it's a button (has 'text')
            if 'text' in resolved:
                # Validate it's ReplyButton (has request_* or web_app, or just text)
                has_inline_action = any(
                    k in resolved for k in 
                    ['callback_data', 'url', 'switch_inline_query', 
                     'switch_inline_query_current_chat', 'pay', 'login_url']
                )
                if has_inline_action:
                    raise ValueError(
                        f"{path}: ReplyRow can only contain ReplyButtons, "
                        f"not InlineButtons"
                    )
                return [resolved]
            return []
        
        # String (Text) - not allowed
        if isinstance(resolved, str):
            raise ValueError(
                f"{path}: ReplyRow cannot contain Text elements. "
                f"Use only ReplyButtons."
            )
        
        # List - recursively process
        if isinstance(resolved, list):
            buttons = []
            for i, item in enumerate(resolved):
                buttons.extend(
                    self._validate_and_extract_buttons(item, f"{path}[{i}]")
                )
            return buttons
        
        return []
    
    def resolve(
        self, 
        lang: str, 
        params: Optional[Dict[str, Any]] = None
    ) -> Optional[ListType[Dict[str, Any]]]:
        """Resolve row to list of button dicts.
        
        Returns None if not visible.
        Returns flattened list of ReplyButton dicts.
        
        Args:
            lang: Language code for translation
            params: Parameters to pass to buttons
            
        Returns:
            List of button dicts, or None if not visible
            
        Raises:
            ValueError: If row contains non-ReplyButton content
        """
        if not self.visible:
            return None
        
        all_buttons = []
        
        for i, item in enumerate(self.items):
            resolved = item.resolve(lang, params)
            buttons = self._validate_and_extract_buttons(resolved, f"item[{i}]")
            all_buttons.extend(buttons)
        
        return all_buttons if all_buttons else None
    
    def __repr__(self):
        return f"ReplyRow({len(self.items)} items)"


class InlineKeyboard(View):
    """Complete inline keyboard with multiple rows.
    
    InlineKeyboard creates a full inline keyboard structure for Telegram.
    Contains multiple InlineRow instances, each representing a row of buttons.
    
    Features:
    - Accepts InlineRow instances
    - Accepts Layout/List containing InlineRows
    - Returns nested list structure for Telegram API
    - Filters out empty/hidden rows automatically
    
    Examples:
        # Simple keyboard with 2 rows
        keyboard = InlineKeyboard([
            InlineRow([
                InlineButton("Yes", callback_data="yes"),
                InlineButton("No", callback_data="no")
            ]),
            InlineRow([
                InlineButton("Back", callback_data="back", key="btn.back")
            ])
        ])
        keyboard.resolve('uz')  # → [[{btn1}, {btn2}], [{btn3}]]
        
        # Keyboard from Layout
        keyboard = InlineKeyboard([
            Layout([
                InlineRow([btn1, btn2]),
                InlineRow([btn3])
            ])
        ])
        
        # Dynamic keyboard with List
        keyboard = InlineKeyboard([
            List([
                Layout([InlineRow([btn1])]),
                Layout([InlineRow([btn2])])
            ], numbered=True)
        ])
    """
    
    def __init__(
        self,
        rows: ListType[Union[InlineRow, Layout, List]],
        visible: bool = True
    ):
        """
        Args:
            rows: List of InlineRows, or Layouts/Lists containing InlineRows
            visible: Whether this keyboard should be rendered (default: True)
        """
        super().__init__(visible=visible)
        self.rows = rows
    
    def _extract_rows(
        self,
        resolved: Any,
        path: str = "item"
    ) -> ListType[ListType[Dict[str, Any]]]:
        """Extract button rows from resolved content.
        
        Recursively processes nested structures to extract InlineRows.
        Each row should be a list of button dicts.
        
        Args:
            resolved: Resolved view content
            path: Current path for error messages
            
        Returns:
            List of rows (each row is a list of button dicts)
        """
        if resolved is None:
            return []
        
        # Single row (list of button dicts)
        if isinstance(resolved, list):
            # Check if it's a row of buttons (list of dicts with 'text')
            if resolved and all(
                isinstance(item, dict) and 'text' in item 
                for item in resolved
            ):
                return [resolved]
            
            # It's a nested structure - recursively process
            rows = []
            for i, item in enumerate(resolved):
                rows.extend(self._extract_rows(item, f"{path}[{i}]"))
            return rows
        
        return []
    
    def resolve(
        self, 
        lang: str, 
        params: Optional[Dict[str, Any]] = None
    ) -> Optional[ListType[ListType[Dict[str, Any]]]]:
        """Resolve keyboard to nested list structure.
        
        Returns None if not visible.
        Returns list of rows, where each row is a list of button dicts.
        Format: [[{btn}, {btn}], [{btn}], ...]
        
        Args:
            lang: Language code for translation
            params: Parameters to pass to buttons
            
        Returns:
            Nested list structure for Telegram inline_keyboard, or None if not visible
        """
        if not self.visible:
            return None
        
        all_rows = []
        
        for i, row_item in enumerate(self.rows):
            resolved = row_item.resolve(lang, params)
            rows = self._extract_rows(resolved, f"row[{i}]")
            all_rows.extend(rows)
        
        return all_rows if all_rows else None
    
    def __repr__(self):
        return f"InlineKeyboard({len(self.rows)} rows)"


class ReplyKeyboard(View):
    """Complete reply keyboard with multiple rows.
    
    ReplyKeyboard creates a full reply keyboard structure for Telegram.
    Contains multiple ReplyRow instances, each representing a row of buttons.
    
    Features:
    - Accepts ReplyRow instances
    - Accepts Layout/List containing ReplyRows
    - Returns nested list structure for Telegram API
    - Supports resize_keyboard, one_time_keyboard, selective options
    - Filters out empty/hidden rows automatically
    
    Examples:
        # Simple keyboard with 2 rows
        keyboard = ReplyKeyboard([
            ReplyRow([
                ReplyButton("Menu"),
                ReplyButton("Help")
            ]),
            ReplyRow([
                ReplyButton("Exit")
            ])
        ])
        keyboard.resolve('uz')  # → [[{btn1}, {btn2}], [{btn3}]]
        
        # One-time keyboard
        keyboard = ReplyKeyboard([
            ReplyRow([btn1, btn2])
        ], one_time_keyboard=True)
        
        # Resizable keyboard
        keyboard = ReplyKeyboard([
            ReplyRow([btn1, btn2, btn3])
        ], resize_keyboard=True)
    """
    
    def __init__(
        self,
        rows: ListType[Union[ReplyRow, Layout, List]],
        resize_keyboard: bool = True,
        one_time_keyboard: bool = False,
        selective: bool = False,
        visible: bool = True
    ):
        """
        Args:
            rows: List of ReplyRows, or Layouts/Lists containing ReplyRows
            resize_keyboard: Request clients to resize keyboard (default: True)
            one_time_keyboard: Hide keyboard after button press (default: False)
            selective: Show keyboard only to specific users (default: False)
            visible: Whether this keyboard should be rendered (default: True)
        """
        super().__init__(visible=visible)
        self.rows = rows
        self.resize_keyboard = resize_keyboard
        self.one_time_keyboard = one_time_keyboard
        self.selective = selective
    
    def _extract_rows(
        self,
        resolved: Any,
        path: str = "item"
    ) -> ListType[ListType[Dict[str, Any]]]:
        """Extract button rows from resolved content.
        
        Recursively processes nested structures to extract ReplyRows.
        Each row should be a list of button dicts.
        
        Args:
            resolved: Resolved view content
            path: Current path for error messages
            
        Returns:
            List of rows (each row is a list of button dicts)
        """
        if resolved is None:
            return []
        
        # Single row (list of button dicts)
        if isinstance(resolved, list):
            # Check if it's a row of buttons (list of dicts with 'text')
            if resolved and all(
                isinstance(item, dict) and 'text' in item 
                for item in resolved
            ):
                return [resolved]
            
            # It's a nested structure - recursively process
            rows = []
            for i, item in enumerate(resolved):
                rows.extend(self._extract_rows(item, f"{path}[{i}]"))
            return rows
        
        return []
    
    def resolve(
        self, 
        lang: str, 
        params: Optional[Dict[str, Any]] = None
    ) -> Optional[Dict[str, Any]]:
        """Resolve keyboard to Telegram reply keyboard structure.
        
        Returns None if not visible.
        Returns dict with 'keyboard' and options for Telegram ReplyKeyboardMarkup.
        
        Args:
            lang: Language code for translation
            params: Parameters to pass to buttons
            
        Returns:
            Dict with keyboard structure and options, or None if not visible
        """
        if not self.visible:
            return None
        
        all_rows = []
        
        for i, row_item in enumerate(self.rows):
            resolved = row_item.resolve(lang, params)
            rows = self._extract_rows(resolved, f"row[{i}]")
            all_rows.extend(rows)
        
        if not all_rows:
            return None
        
        result = {
            "keyboard": all_rows,
            "resize_keyboard": self.resize_keyboard
        }
        
        if self.one_time_keyboard:
            result["one_time_keyboard"] = True
        
        if self.selective:
            result["selective"] = True
        
        return result
    
    def __repr__(self):
        opts = []
        if self.resize_keyboard:
            opts.append("resize")
        if self.one_time_keyboard:
            opts.append("one_time")
        if self.selective:
            opts.append("selective")
        opts_str = f", {', '.join(opts)}" if opts else ""
        return f"ReplyKeyboard({len(self.rows)} rows{opts_str})"

