"""Base Application class for Naiogram bots"""

import logging
from typing import Optional, Dict, Any


class Application:
    """Base application class for Telegram bots built with Naiogram framework.
    
    This class provides the foundation for bot applications, handling:
    - Configuration management
    - Logging setup
    - Lifecycle management (startup, shutdown)
    - Plugin/middleware registration
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the application.
        
        Args:
            config: Optional configuration dictionary
        """
        self.config = config or {}
        self.logger = self._setup_logger()
        self._running = False
        
    def _setup_logger(self) -> logging.Logger:
        """Setup application logger."""
        logger = logging.getLogger('naiogram')
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            logger.setLevel(logging.INFO)
        return logger
    
    def start(self):
        """Start the application."""
        if self._running:
            self.logger.warning("Application is already running")
            return
        
        self.logger.info("Starting Naiogram application...")
        self._running = True
        self.on_startup()
        
    def stop(self):
        """Stop the application."""
        if not self._running:
            self.logger.warning("Application is not running")
            return
            
        self.logger.info("Stopping Naiogram application...")
        self.on_shutdown()
        self._running = False
        
    def on_startup(self):
        """Hook called when application starts. Override in subclass."""
        pass
        
    def on_shutdown(self):
        """Hook called when application stops. Override in subclass."""
        pass
    
    @property
    def is_running(self) -> bool:
        """Check if application is running."""
        return self._running
