# NJ Protein Hunter Agent Swarm 🥩

An autonomous agent swarm that monitors NJ grocery store flyers (ShopRite, Aldi, H-Mart) for high-value protein deals using Playwright and Gemini 2.0 Flash Vision.

## Prerequisites

- Python 3.10+
- A Google Cloud API Key with access to Gemini 2.0 Flash (Vision)

## Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    playwright install chromium
    ```

2.  **Configuration**:
    - Copy `.env.example` to `.env`:
      ```bash
      cp .env.example .env
      ```
    - Edit `.env` and add your `GEMINI_API_KEY`.
    - Update `src/config.py` if you want to change target stores or price thresholds.

## Usage

### Run Immediate Scan (Manual Trigger)
To run the swarm immediately (good for testing):
```bash
python -m src.main
```

### Run Scheduler (Weekly Loop)
To keep the agent running and checking every Wednesday at 8:00 AM:
```bash
python -m src.scheduler
```

## Architecture

- **`BrowserAgent`** (`src/browser_agent.py`): Uses Playwright to navigate complex grocery sites, handle robust store selection (stubbed), and capture high-res screenshots.
- **`VisionAgent`** (`src/vision_agent.py`): Uploads screenshots to Gemini 2.0 Flash to extract strict deal data (Item, Price, Unit).
- **`ProteinHunterSwarm`** (`src/main.py`): Orchestrates the agents, applies the "High Performance Protocol" filters (Price/lb limits, forbidden keywords), and calculates "PRIORITY BUY" scores.

## Troubleshooting

- **ShopRite Timeouts**: The site is heavy on JS. The `BrowserAgent` includes retry logic. If it fails, check your internet connection or increase the `timeout` in `browser_agent.py`.
- **Aldi Zip Code**: If Aldi fails to show local prices, you may need to manually run the browser in non-headless mode once to set the cookie, or update the `_handle_aldi` method with specific selectors for your region's popup.
