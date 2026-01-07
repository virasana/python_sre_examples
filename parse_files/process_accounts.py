import pandas as pd
import io

# The CSV data as a multi-line string
data = """account_id,customer_name,email,account_type,balance,created_at
1001,John Doe,john.doe@email.com,checking,5200.50,2024-03-15
1002,Jane Smith,jane.smith@email.com,savings,8400.00,2023-11-22
1003,Bob Lee,bob.lee@email.com,checking,250.75,2025-01-10
1004,Alice Brown,alice.brown@email.com,checking,1250.00,2024-07-01
1005,Chris Green,chris.green@email.com,savings,15000.00,2022-06-18
1006,Diana Prince,diana.prince@email.com,checking,0.00,2025-09-09
1007,Evan Wright,evan.wright@email.com,savings,320.20,2024-12-02
1008,Fiona Hall,fiona.hall@email.com,checking,4100.00,2023-05-14
1009,George King,george.king@email.com,checking,980.00,2025-02-28
1010,Hannah Scott,hannah.scott@email.com,savings,6700.00,2023-08-03
1011,Ian Moore,ian.moore@email.com,checking,75.00,2025-10-21
1012,Julia Adams,julia.adams@email.com,savings,890.50,2024-01-30
1013,Kevin Patel,kevin.patel@email.com,checking,2300.00,2022-12-19
1014,Laura Chen,laura.chen@email.com,savings,5400.00,2023-04-25
1015,Michael Ross,michael.ross@email.com,checking,160.00,2025-06-05
"""

df = pd.read_csv(io.StringIO(data))

print('Low balance accounts')
low_balance_accounts = df[df['balance'] < 1000]
print(low_balance_accounts)

print('Total balance')
total_balance = df['balance'].sum()
print(total_balance)

print('Write - and read a file')
low_balance_accounts[['account_id', 'customer_name', 'balance']].to_csv('output.csv', index=False)

with open('output.csv') as f:
    for line in f:
        print(line, end='')




