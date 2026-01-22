import os

# Target URLs
URLS = {
    "Aldi": "https://www.aldi.us/weekly-specials/our-weekly-ads/",
    "ShopRite": "https://www.shoprite.com/sm/pickup/rsid/3000/digital-coupon",
    # "ShopRite": "https://shop.shoprite.com/weekly-circular",
    "H-Mart": "https://www.hmart.com/weekly-ads/new-york-new-jersey"
}

# Filter Logic (The "High Performance Protocol")
DEAL_FILTERS = {
    "targets": ["Beef", "Steak", "Roast", "Salmon", "Mackerel", "Sardines", "Eggs", "Cabbage"],
    "max_price_per_lb": {
        "beef": 6.99,
        "fish": 7.99,
        "eggs": 4.00,
        "default": 10.00
    },
    "forbidden_keywords": ["Breaded", "Pre-marinated", "Slider", "Patty"]
}

# Deal Score Thresholds for PRIORITY_BUY
PRIORITY_THRESHOLDS = {
    "Chuck Roast": {"price": 5.99, "store": "ShopRite"},
    "Salmon": {"price": 7.99, "store": "H-Mart"}
}

# Environment
NJ_ZIP = os.getenv("NJ_ZIP_CODE", "07030")
