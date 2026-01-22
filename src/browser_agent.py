import asyncio
import time
from playwright.async_api import async_playwright
from .config import NJ_ZIP

class BrowserAgent:
    def __init__(self):
        self.headless = False # Set to False to see what's happening during debug, or True for prod

    async def capture_flyer(self, url: str, store_name: str) -> list[str]:
        """
        Navigates to the URL, handles store selection, and takes screenshots.
        Returns a list of saved image paths.
        """
        screenshot_paths = []
        async with async_playwright() as p:
            # ShopRite often detects bots, so we use a real-looking user agent and viewport
            browser = await p.chromium.launch(headless=self.headless)
            context = await browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
            )
            page = await context.new_page()
            
            print(f"[{store_name}] Navigating to {url}...")
            
            try:
                # ShopRite Retry Logic
                if store_name == "ShopRite":
                    await self._navigate_with_retry(page, url)
                    await self._handle_shoprite(page)
                elif store_name == "Aldi":
                    await page.goto(url, wait_until="domcontentloaded")
                    await self._handle_aldi(page)
                elif store_name == "H-Mart":
                    await page.goto(url, wait_until="domcontentloaded")
                    await self._handle_hmart(page)
                else:
                    await page.goto(url, wait_until="networkidle")

                # Wait for content to load
                await asyncio.sleep(5) 
                
                # Scroll and Screenshot
                # We'll take a few screenshots as we scroll down to capture the "Meat/Seafood" sections usually near the top/middle
                path = f"{store_name}_flyer_1.png"
                await page.screenshot(path=path, full_page=True)
                screenshot_paths.append(path)
                print(f"[{store_name}] Screenshot saved to {path}")

            except Exception as e:
                print(f"[{store_name}] Error: {e}")
            finally:
                await browser.close()
                
        return screenshot_paths

    async def _navigate_with_retry(self, page, url, retries=3):
        for i in range(retries):
            try:
                await page.goto(url, wait_until="domcontentloaded", timeout=30000)
                return
            except Exception:
                print(f"ShopRite navigation failed, retrying ({i+1}/{retries})...")
                await asyncio.sleep(3)
        raise Exception("ShopRite failed to load after retries")

    async def _handle_aldi(self, page):
        # Logic to handle zip popup if present
        # This is speculative specific to Aldi's common patterns
        try:
            # Check for zip input
            # If there's a modal asking for zip
            # Example selector - this handles the common "Locate Store" modal
            if await page.is_visible("input[type='search']"): # Generic guess
               pass
            # Specifically for the Weekly Ads page, it often just requests location if not set
            print("Aldi: Assuming location is detected or manageable manually if generic selectors fail.")
        except:
            pass

    async def _handle_shoprite(self, page):
        # ShopRite is heavy React.
        # Often has a specific "Choose your store" modal on first visit.
        try:
             # Wait for a potential modal
             await asyncio.sleep(5)
        except:
             pass

    async def _handle_hmart(self, page):
        pass
