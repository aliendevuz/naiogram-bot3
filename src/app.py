"""Main application module for hahaha."""

from view.home import HomeActivity
from view.welcome import WelcomeActivity


async def main():
    """Application entry point."""
    print("Starting hahaha...")
    
    # Test WelcomeActivity
    print("=== Testing WelcomeActivity ===")
    welcome = WelcomeActivity()
    
    # Render in English (default)
    text_en = welcome.layout["text"].resolve("en")
    print(f"EN: {text_en}")
    
    # Render in Uzbek
    text_uz = welcome.layout["text"].resolve("uz")
    print(f"UZ: {text_uz}")
    
    print()
    
    # Test HomeActivity
    print("=== Testing HomeActivity ===")
    home = HomeActivity()
    
    # Get state params
    params = home.state
    
    # Test visibility - hide bye_text
    print("Hiding bye_text...")
    home.layout["bye_text"].visible = False
    
    # Render all texts in English
    print("EN texts:")
    for key, text_obj in home.layout.items():
        text = text_obj.resolve("en", params)
        if text is not None:
            print(f"  {key}: {text}")
        else:
            print(f"  {key}: [HIDDEN]")
    
    print()
    
    # Render all texts in Uzbek
    print("UZ texts:")
    for key, text_obj in home.layout.items():
        text = text_obj.resolve("uz", params)
        if text is not None:
            print(f"  {key}: {text}")
        else:
            print(f"  {key}: [HIDDEN]")


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
