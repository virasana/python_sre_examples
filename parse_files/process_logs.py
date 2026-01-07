from collections import defaultdict
from io import StringIO
import csv
from datetime import datetime

logs_csv_content = """
timestamp,level,service,message
2026-01-01 07:55:01,INFO,auth,Authentication service started
2026-01-01 07:56:12,INFO,api,API server listening on port 8080
2026-01-01 08:01:23,ERROR,auth,Failed login attempt for user admin
2026-01-01 08:03:45,WARNING,db,Database response time slow
2026-01-01 08:05:10,INFO,auth,User john.doe logged in
2026-01-01 08:07:55,ERROR,api,Unhandled exception in request handler
2026-01-01 08:09:30,ERROR,auth,Failed login attempt for user admin
2026-01-01 08:11:02,INFO,transactions,Transaction processor started
2026-01-01 08:15:47,WARNING,transactions,Transaction processing delay detected
2026-01-01 08:18:09,ERROR,db,Database connection timeout
2026-01-01 08:20:33,INFO,auth,User jane.smith logged in
2026-01-01 08:25:19,ERROR,api,Invalid request payload
2026-01-01 08:30:01,INFO,api,Health check passed
2026-01-01 08:35:42,ERROR,transactions,Transaction failed due to insufficient funds
2026-01-01 08:40:00,INFO,system,Daily maintenance completed
"""


def count_all_logs():
    logs_reader = csv.DictReader(StringIO(logs_csv_content.strip()))
    current_hour = None
    unique_hour_values = 0
    count_logs = 0

    for row in logs_reader:
        # hour = row['timestamp'][:13].replace(' ', '-')
        hour = datetime.strptime(row['timestamp'], '%Y-%m-%d %H:%M:%S').replace(minute=0, second=0)
        count_logs += 1 
        if hour != current_hour:
            current_hour = hour
            unique_hour_values += 1
        
    print(f'Average logs per hour: {count_logs}/{unique_hour_values} = {count_logs / unique_hour_values}')

def count_level_logs():
    logs_reader = csv.DictReader(StringIO(logs_csv_content.strip()))
    levels = defaultdict(lambda: defaultdict(int))
    for row in logs_reader:
        hour = datetime.strptime(row['timestamp'], '%Y-%m-%d %H:%M:%S').replace(minute=0, second=0)
        levels[row['level']][str(hour)] += 1

    averages = [
        (level, sum(hours.values()) / len(hours))
        for level, hours in levels.items()
    ]

    for level, average in averages:
        print(f'{level:<10}', f'{average:>18.2}')

count_all_logs()
count_level_logs()
        
    

