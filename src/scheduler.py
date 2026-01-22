import schedule
import time
import asyncio
from .main import ProteinHunterSwarm

def job():
    print("⏰ Detected Monday 8:00 AM! Launching Swarm...")
    swarm = ProteinHunterSwarm()
    asyncio.run(swarm.run_mission())

def start_scheduler():
    # Schedule for Monday at 8:00 AM
    schedule.every().monday.at("08:00").do(job)
    
    print("Agent Swarm Scheduler Active. Waiting for Monday 8:00 AM...")
    print("(For testing, you can run 'python -m src.main' to trigger immediately)")
    
    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    start_scheduler()
