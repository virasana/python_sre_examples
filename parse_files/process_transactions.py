# --- Step 1: CSVs as strings ---
accounts_csv = """account_id,customer_name,email,account_type,balance,created_at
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

transactions_csv = """transaction_id,account_id,transaction_type,amount,status,timestamp
50001,1001,deposit,500.00,completed,2026-01-02 09:00:00
50002,1003,withdrawal,100.00,completed,2026-01-02 09:15:22
50003,1006,withdrawal,50.00,failed,2026-01-02 09:20:10
50004,1002,deposit,1200.00,completed,2026-01-02 09:25:45
50005,1009,withdrawal,500.00,completed,2026-01-02 09:30:18
50006,1011,withdrawal,200.00,failed,2026-01-02 09:35:02
50007,1004,deposit,300.00,completed,2026-01-02 09:40:00
50008,1007,withdrawal,100.00,completed,2026-01-02 09:45:55
50009,1015,withdrawal,200.00,failed,2026-01-02 09:50:37
50010,1010,deposit,750.00,completed,2026-01-02 10:00:00
50011,1008,withdrawal,600.00,completed,2026-01-02 10:05:44
50012,1012,deposit,400.00,completed,2026-01-02 10:10:11
50013,1013,withdrawal,2300.00,completed,2026-01-02 10:15:29
50014,9999,deposit,1000.00,failed,2026-01-02 10:20:00
50015,1005,withdrawal,20000.00,failed,2026-01-02 10:25:48
"""

# --- Step 1: CSVs as strings ---
accounts_data = """account_id,customer_name,email,account_type,balance,created_at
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

transactions_data = """transaction_id,account_id,transaction_type,amount,status,timestamp
50001,1001,deposit,500.00,completed,2026-01-02 09:00:00
50002,1003,withdrawal,100.00,completed,2026-01-02 09:15:22
50003,1006,withdrawal,50.00,failed,2026-01-02 09:20:10
50004,1002,deposit,1200.00,completed,2026-01-02 09:25:45
50005,1009,withdrawal,500.00,completed,2026-01-02 09:30:18
50006,1011,withdrawal,200.00,failed,2026-01-02 09:35:02
50007,1004,deposit,300.00,completed,2026-01-02 09:40:00
50008,1007,withdrawal,100.00,completed,2026-01-02 09:45:55
50009,1015,withdrawal,200.00,failed,2026-01-02 09:50:37
50010,1010,deposit,750.00,completed,2026-01-02 10:00:00
50011,1008,withdrawal,600.00,completed,2026-01-02 10:05:44
50012,1012,deposit,400.00,completed,2026-01-02 10:10:11
50013,1013,withdrawal,2300.00,completed,2026-01-02 10:15:29
50014,9999,deposit,1000.00,failed,2026-01-02 10:20:00
50015,1005,withdrawal,20000.00,failed,2026-01-02 10:25:48
"""

import pandas as pd
from io import StringIO
import logging

logging.basicConfig(level=logging.DEBUG, format='%(asctime)sZ %(levelname)s %(message)s')
logger = logging.getLogger(__file__)
logging.getLogger('asyncio').setLevel(logging.INFO)

fraudulent_transactions = []

def has_anomalies(transaction, accounts_df):
    if not transaction['account_id'] in accounts_df.index:
        logger.warning(f"Transaction {transaction['transaction_id']} has invalid account_id {transaction['account_id']}")
        return True
    else:
        return False

def is_fraudulent(transaction, accounts_df, fraudulent_transactions) -> bool:

    amount = transaction['amount']
    account_id = transaction['account_id']
    balance = accounts_df.at[account_id, 'balance']
    transaction_id = transaction['transaction_id']

    if amount > balance:
        logger.warning(f'Fraudulent transaction: {transaction_id}')
        fraudulent_transactions.append(transaction.to_dict())
        return True
    else:
        return False

def process_deposit(transaction, accounts_df):
    amount = transaction['amount']
    account_id = transaction['account_id']
    accounts_df.at[transaction['account_id'], 'balance'] += amount
    logger.debug(f"Deposited into account_id {account_id} for amount {amount}")

def process_withdrawal(transaction, accounts_df):
    if is_fraudulent(transaction, accounts_df, fraudulent_transactions):
        return False
    
    amount = transaction['amount']
    account_id = transaction['account_id']

    accounts_df.at[transaction['account_id'], 'balance'] -= transaction['amount']
    logger.debug(f"Withdrawal from account_id {account_id} for amount {amount}")

############# MAIN #############

# load data
transactions_df = pd.read_csv(StringIO(transactions_data))
accounts_df = pd.read_csv(StringIO(accounts_data))
accounts_df.set_index('account_id', inplace=True) # fast lookups

# process transactions
for _, tx in transactions_df.iterrows():
    if has_anomalies(tx, accounts_df):
        continue
    
    match tx['transaction_type']:
        case 'deposit':
            process_deposit(tx, accounts_df)
        case 'withdrawal':
            process_withdrawal(tx, accounts_df)
        case _:
            logger.warning(f'Unknown transaction type for transaction: {tx}')


# write csv
accounts_df.to_csv('accounts_updated.csv')
if fraudulent_transactions:
    fraud_df = pd.DataFrame(fraudulent_transactions)
    fraud_df.to_csv('fraud_updated.csv')

logger.debug('Completed processing.')


# import pandas as pd
# import logging
# from io import StringIO  # Assuming data is coming from a string in memory

# # --- Configure logging ---
# logging.basicConfig(
#     level=logging.DEBUG,  # Show DEBUG and higher messages
#     format='%(levelname)s: %(message)s'
# )

# # --- Helper Functions ---

# def process_deposit(acct_id, amount):
#     logging.debug(f"Processing deposit of {amount} to account {acct_id}")
#     accounts_df.at[acct_id, 'balance'] += amount

# def update_fraudulent_transactions(acct_id, amount) -> bool:
#     """
#     This function checks if a withdrawal would overdraw the account.
#     - Returns **True** if no fraud is detected (valid transaction).
#     - Returns **False** if fraud is detected (insufficient balance to process the withdrawal).
#     The fraud_transactions list is updated if fraud is detected.
#     """
#     current_balance = accounts_df.at[acct_id, 'balance']
#     logging.debug(f"Checking fraud for withdrawal of {amount} from account {acct_id}, current balance: {current_balance}")
    
#     if current_balance < amount:
#         fraud_transactions.append({
#             'transaction_id': tx['transaction_id'],
#             'account_id': acct_id,
#             'transaction_type': 'withdrawal',
#             'amount': amount,
#             'balance': current_balance
#         })
#         logging.warning(f"Fraudulent transaction detected for account {acct_id} (tx {tx['transaction_id']})")
#         return False  # Fraud detected (cannot process withdrawal)
    
#     return True  # No fraud detected (valid withdrawal)

# def process_withdrawal(acct_id, amount):
#     logging.debug(f"Processing withdrawal of {amount} from account {acct_id}")
#     accounts_df.at[acct_id, 'balance'] -= amount

# def has_anomalies(acct_id, tx_id) -> bool:
#     """
#     This function checks for anomalies (e.g., missing accounts in the accounts DataFrame).
#     - Logs the anomaly and returns **False** if the account doesn't exist.
#     - Returns **True** if no anomaly is detected.
#     """
#     if acct_id not in accounts_df.index:
#         logging.warning(f"Transaction {tx_id} references unknown account {acct_id}")
#         return True  # Anomaly detected, return True (problem found)
    
#     return False  # No anomaly detected

# ####################### Main ############################

# # --- Mutable Data Structures ---
# fraud_transactions = []  # Mutable list for fraudulent transactions
# accounts_df = pd.read_csv(StringIO(accounts_csv))  # Mutable version of accounts DataFrame
# accounts_df.set_index('account_id', inplace=True)  # Enable fast lookup

# # Load and then filter completed transactions
# transactions_df = pd.read_csv(StringIO(transactions_csv))  # Transactions DataFrame
# transactions_df = transactions_df[transactions_df['status'] == 'completed']

# # --- Process anomalies, fraud, withdrawals, deposits
# for _, tx in transactions_df.iterrows():
#     acct_id = tx['account_id']
    
#     # Check for anomalies (e.g., missing account)
#     if has_anomalies(acct_id, tx['transaction_id']):
#         continue  # Skip this transaction if an anomaly is detected

#     # Use match/case for transaction type (after fraud check)
#     match tx['transaction_type']:
#         case 'deposit':
#             process_deposit(acct_id, tx['amount'])
#         case 'withdrawal':
#             if not update_fraudulent_transactions(acct_id, tx['amount']):
#                 continue  # Skip this fraudulent transaction if it's overdrawn
            
#             process_withdrawal(acct_id, tx['amount'])
#         case _:
#             logging.error(f"Unknown transaction type for tx {tx['transaction_id']}: {tx['transaction_type']}")

# # --- Step 4: Output results ---
# # Write the final balances to a CSV
# accounts_df.to_csv('final_accounts.csv')

# # Write the fraudulent transactions to a CSV if there are any
# if fraud_transactions:
#     fraud_df = pd.DataFrame(fraud_transactions)
#     fraud_df.to_csv('fraud_transactions.csv', index=False)

# # --- Final logging output ---
# logging.info("Transactions processed. Final balances and fraudulent transactions written to CSV.")
