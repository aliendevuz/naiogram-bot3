

import json
import os
from typing import Any, Dict


class I18n:
    """I18n loader that prefers `prod` (or `prev`) translations but relies on
    `default` keys as the source of truth.

    Singleton pattern - only one instance is created and reused.

    Behavior:
    - Loads `src/res/i18n/default/default.json` as the canonical key structure.
    - When asked for a language (e.g. `uz`) it attempts to read `production/{lang}.json`.
      If the file is missing or its keys don't match the default structure, the
      default structure is copied into `production/{lang}.json` and then read from.
    - When `use_prev=True` is passed to `get`, the same logic is applied to
      `preview/{lang}.json` (used for preview/editing by the owner).

    Usage:
        i = I18n.get_instance()  # Singleton
        s = i.get('uz', 'products.back')
        s = i.get('uz', 'products.back', use_prev=True)
    """
    
    _instance = None
    
    @classmethod
    def get_instance(cls):
        """Get singleton instance of I18n.
        
        Returns:
            Singleton I18n instance
        """
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance
    
    def __new__(cls):
        """Singleton pattern - return same instance."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        # Only initialize once with default root
        if hasattr(self, '_initialized'):
            return
        self._initialized = True
        self._root = "src/res/i18n"
        self._load_i18n()
    
    def _load_i18n(self):
        """Load i18n files from current root path."""
        self.default_path = os.path.join(self._root, "default", "default.json")
        self.prod_dir = os.path.join(self._root, "production")
        self.prev_dir = os.path.join(self._root, "preview")

        if not os.path.exists(self.default_path):
            raise FileNotFoundError(f"Default i18n not found: {self.default_path}")

        self._default = self._read_json(self.default_path)
    
    @property
    def root(self) -> str:
        """Get current i18n root path."""
        return self._root
    
    @root.setter
    def root(self, path: str):
        """Set new i18n root path and reload files.
        
        Args:
            path: New root directory path
        """
        self._root = path
        self._load_i18n()

    # ---- helpers ----
    def _read_json(self, path: str) -> Dict[str, Any]:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_json(self, path: str, data: Dict[str, Any]):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def _structure_matches(self, a: Any, b: Any) -> bool:
        """Return True if `b` has the same key structure as `a` (recursively).
        Non-dict values are considered leaves.
        """
        if not isinstance(a, dict):
            return not isinstance(b, dict)
        if not isinstance(b, dict):
            return False
        a_keys = set(a.keys())
        b_keys = set(b.keys())
        if a_keys != b_keys:
            return False
        for k in a_keys:
            if not self._structure_matches(a[k], b[k]):
                return False
        return True

    def _ensure_lang_file(self, lang: str, target_dir: str) -> str:
        """Ensure `{target_dir}/{lang}.json` exists and matches default structure.
        If missing or mismatched, copy default structure into it. Returns the file path.
        """
        os.makedirs(target_dir, exist_ok=True)
        path = os.path.join(target_dir, f"{lang}.json")
        if not os.path.exists(path):
            self._write_json(path, self._default)
            return path

        try:
            data = self._read_json(path)
        except Exception:
            # if file corrupted, replace with default
            self._write_json(path, self._default)
            return path

        if not self._structure_matches(self._default, data):
            # structure mismatch: replace with default
            self._write_json(path, self._default)

        return path

    def _get_by_dotted(self, data: Dict[str, Any], dotted: str):
        parts = dotted.split(".") if dotted else []
        cur = data
        for p in parts:
            if not isinstance(cur, dict) or p not in cur:
                raise KeyError(f"Key not found: {dotted}")
            cur = cur[p]
        return cur

    # ---- public API ----
    def get(self, lang: str, dotted_key: str, use_prev: bool = False) -> str:
        """Return the string for `dotted_key` in language `lang`.

        - If `use_prev=True` will try `prev/{lang}.json` first (creating/copying
          from default when needed) and return the value from there.
        - Otherwise will use `prod/{lang}.json` (same copy-on-mismatch behavior).

        The default structure is always used as the authoritative keys; if a
        requested key does not exist, KeyError is raised.
        """
        target_dir = self.prev_dir if use_prev else self.prod_dir
        lang_path = self._ensure_lang_file(lang, target_dir)
        data = self._read_json(lang_path)

        try:
            return self._get_by_dotted(data, dotted_key)
        except KeyError:
            # fallback to default (shouldn't happen if structure matched),
            # but provide a safe fallback to default translation
            try:
                return self._get_by_dotted(self._default, dotted_key)
            except KeyError:
                raise
