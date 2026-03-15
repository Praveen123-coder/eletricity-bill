import schedule
import time
from datetime import datetime

def reminder():
    today = datetime.now().day
    
    # Run only on 1st day of month
    if today == 1:
        print("Electricity bill reminder! Please pay your bill.")

schedule.every().day.at("09:53").do(reminder)

while True:
    schedule.run_pending()
    time.sleep(60)
