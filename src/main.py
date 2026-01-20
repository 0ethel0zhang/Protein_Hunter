import asyncio
import os
import json
from tabulate import tabulate
from .config import URLS, DEAL_FILTERS, PRIORITY_THRESHOLDS
from .browser_agent import BrowserAgent
from .vision_agent import VisionAgent

class ProteinHunterSwarm:
    def __init__(self):
        self.browser = BrowserAgent()
        self.vision = VisionAgent()
        self.report_data = []

    async def run_mission(self):
        print("Starting weekly protein hunt...")
        
        for store, url in URLS.items():
            print(f"\n--- Mission: {store} ---")
            
            # 1. Capture
            screenshot_paths = await self.browser.capture_flyer(url, store)
            if not screenshot_paths:
                print(f"Failed to capture {store}")
                continue

            # 2. Vision Analysis
            all_deals = []
            for path in screenshot_paths:
                deals = self.vision.analyze_deal(path)
                if deals:
                    all_deals.extend(deals)
            
            # 3. Filter & Score
            for deal in all_deals:
                self.process_deal(store, deal)

        # 4. Report
        self.print_report()

    def process_deal(self, store, deal):
        item_name = deal.get('item', 'Unknown')
        price_str = deal.get('price_per_lb', 0)
        
        # Normalize price
        try:
            # simple cleanup if price comes as string like "$5.99"
            if isinstance(price_str, str):
                cleaned = price_str.replace('$', '').replace('/lb', '').split(' ')[0]
                price = float(cleaned)
            else:
                price = float(price_str)
        except:
             return # Skip if no price

        # Filter Forbidden
        for keyword in DEAL_FILTERS['forbidden_keywords']:
            if keyword.lower() in item_name.lower():
                return

        # Check Targets
        is_target = False
        target_category = None
        for target in DEAL_FILTERS['targets']:
            if target.lower() in item_name.lower():
                is_target = True
                # Categorize for price limits
                if any(x in target.lower() for x in ['beef', 'steak', 'roast']):
                    target_category = 'beef'
                elif any(x in target.lower() for x in ['salmon', 'mackerel', 'sardines', 'fish']):
                    target_category = 'fish'
                elif 'eggs' in target.lower():
                    target_category = 'eggs'
                break
        
        if not is_target:
            return

        # Check Price Limits
        limit = DEAL_FILTERS['max_price_per_lb'].get(target_category, DEAL_FILTERS['max_price_per_lb'].get('default', 100))
        if price > limit:
            return

        # Verdict
        verdict = "Normal Price"
        # Priority Logic
        # "If Chuck Roast is < $5.99/lb at ShopRite..."
        if store == "ShopRite" and "chuck roast" in item_name.lower() and price < 5.99:
            verdict = "🚨 BUY 10 LBS (Freezer Load)"
        elif store == "H-Mart" and "salmon" in item_name.lower() and price < 7.99:
             verdict = "✅ BUY"
        elif store == "H-Mart" and "mackerel" in item_name.lower() and price < 4.00: # Example logic from prompt
             verdict = "✅ Buy for Weekend"
        elif price < limit * 0.8: # Generic "good deal" if 20% below max
             verdict = "✅ Good Price"

        self.report_data.append([store, item_name, f"${price}/lb", verdict])

    def print_report(self):
        print("\n\n=== 🛒 WEEKLY PROTEIN BRIEFING ===")
        headers = ["Store", "Item", "Price", "Verdict"]
        print(tabulate(self.report_data, headers=headers, tablefmt="grid"))
        # Here you could add email/slack sending logic
        
if __name__ == "__main__":
    swarm = ProteinHunterSwarm()
    asyncio.run(swarm.run_mission())
