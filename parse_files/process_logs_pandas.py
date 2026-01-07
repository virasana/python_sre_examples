log_csv = """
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

from io import StringIO
import pandas as pd

csv_reader = StringIO(log_csv)
df = pd.read_csv(csv_reader, parse_dates=['timestamp'])

# add new column, 'hour'
df['hour'] = df['timestamp'].dt.floor('h')

# log count per level per hour
hourly_logs = df.groupby(['level', 'hour']).size().reset_index(name='count')

print('Hourly Logs')
print(hourly_logs)

# average hourly logs
avg_logs = hourly_logs.groupby('level')['count'].mean().reset_index(name='average')

print('Average Logs')
print(avg_logs.to_string(index=False))

# from io import StringIO
# import pandas as pd

# # read csv
# csv_reader = StringIO(log_csv)
# df = pd.read_csv(csv_reader, parse_dates=['timestamp'])
# df['hour'] = df['timestamp'].dt.floor('h')
# print(df)

# # group by level, hours => count
# print('Hourly Level Logs - Without Missing Values')
# hourly_level_logs = df.groupby(['hour', 'level']).size().reset_index(name='count')
# print(hourly_level_logs)

# # # add missing hours => some hours did not produce logs => record hour as zero!
# # all_hours = pd.date_range(
# #     start = df['hour'].min(),
# #     end = df['hour'].max(),
# #     freq='h'
# # )

# # all_levels = df['level'].unique()

# # full_index = pd.MultiIndex.from_product(
# #     [all_hours, all_levels],
# #     names=['hour','level']
# # )

# # hourly_level_logs = (
# #     hourly_level_logs.set_index(['hour', 'level'])
# #     .reindex(full_index, fill_value=0)
# #     .reset_index()
# # )

# # print('Hourly Level Logs Complete')
# # print(hourly_level_logs)


# # group hourly level logs => average (mean)
# average_level_logs = hourly_level_logs.groupby('level')['count'].mean().reset_index(name='avg_per_hour')
# print(average_level_logs)

############################################################################

# # THE PROPER WAY TO DO THIS - PERFORMANT AND CLEAN Big-O friendly

# from io import StringIO
# import pandas as pd

# # --- Input logs ---
# log_csv = """
# timestamp,level,service,message
# 2026-01-01 07:55:01,INFO,auth,Authentication service started
# 2026-01-01 07:56:12,INFO,api,API server listening on port 8080
# 2026-01-01 08:01:23,ERROR,auth,Failed login attempt for user admin
# 2026-01-01 08:03:45,WARNING,db,Database response time slow
# 2026-01-01 08:05:10,INFO,auth,User john.doe logged in
# 2026-01-01 08:07:55,ERROR,api,Unhandled exception in request handler
# 2026-01-01 08:09:30,ERROR,auth,Failed login attempt for user admin
# 2026-01-01 08:11:02,INFO,transactions,Transaction processor started
# 2026-01-01 08:15:47,WARNING,transactions,Transaction processing delay detected
# 2026-01-01 08:18:09,ERROR,db,Database connection timeout
# 2026-01-01 08:20:33,INFO,auth,User jane.smith logged in
# 2026-01-01 08:25:19,ERROR,api,Invalid request payload
# 2026-01-01 08:30:01,INFO,api,Health check passed
# 2026-01-01 08:35:42,ERROR,transactions,Transaction failed due to insufficient funds
# 2026-01-01 08:40:00,INFO,system,Daily maintenance completed
# """

# # --- Read CSV ---
# csv_reader = StringIO(log_csv)
# df = pd.read_csv(csv_reader, parse_dates=['timestamp'])

# # --- Floor timestamps to the hour ---
# df['hour'] = df['timestamp'].dt.floor('h')

# # --- Total number of hours in the window (denominator) ---
# total_hours = df['hour'].nunique()

# # --- Total log counts per level (numerator) ---
# total_logs_per_level = df.groupby('level').size().reset_index(name='total_count')

# # --- Compute average logs per hour including zeros ---
# average_level_logs = total_logs_per_level.copy()
# average_level_logs['avg_per_hour'] = average_level_logs['total_count'] / total_hours

# print("Average logs per hour including zero hours:\n")
# print(average_level_logs)

# # --- Optional: histogram / time series counts ---
# hourly_counts = df.groupby(['hour', 'level']).size().reset_index(name='count')
# pivot = hourly_counts.pivot(index='hour', columns='level', values='count').fillna(0)

# print("\nCounts per hour (for histogram):\n")
# print(pivot)
