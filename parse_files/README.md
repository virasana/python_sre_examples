# Python Coding Challenge: Banking Data Analysis

This is a progressive coding challenge using three CSV files: `log.csv`, `accounts.csv`, and `transactions.csv`. Each step builds on the previous one and tests Python skills, including file I/O, data aggregation, error handling, and reporting.

---

## Step 1: Log Analysis
**Goal:** Practice CSV reading, filtering, and basic reporting.

**Tasks:**
1. Read `log.csv`.
2. Count the number of log entries by `level` (e.g., INFO, ERROR, WARNING).
3. Extract all `ERROR` messages and count the frequency of each message.
4. Print the **top 5 most frequent error messages**.
5. Bonus: Output a CSV `error_summary.csv` with columns: `message` and `count`.

**Skills tested:** `csv` or `pandas`, `defaultdict`/`Counter`, sorting, filtering, file writing.

---

## Step 2: Account Balances
**Goal:** Practice numeric operations, filtering, and aggregation.

**Tasks:**
1. Read `accounts.csv`.
2. Identify all accounts with a **balance less than 1000**.
3. Compute the **total sum of all balances**.
4. Bonus: Generate a new CSV `low_balance_accounts.csv` with columns: `account_id`, `customer_name`, `balance`.

**Skills tested:** numeric operations, filtering, file writing, basic aggregation.

---

## Step 3: Transactions Processing
**Goal:** Practice joining datasets, updating balances, and detecting anomalies.

**Tasks:**
1. Read `accounts.csv` and `transactions.csv`.
2. Apply each transaction to the corresponding account:
   - `deposit` → add amount to balance
   - `withdrawal` → subtract amount
3. Flag any transaction where the withdrawal **would overdraw the account** and store it in a list.
4. Output a **final balances CSV** (`final_accounts.csv`) with updated balances.
5. Output a **fraudulent transactions CSV** (`fraud_transactions.csv`) with transactions that overdraw an account.

**Skills tested:** merging datasets, looping through records, conditional logic, error/fraud detection, writing CSVs.

---

## Step 4 (Advanced / Optional): Transaction Summaries
**Goal:** Analyze transaction patterns and export structured summaries.

**Tasks:**
1. Compute total deposits and withdrawals per account.
2. Find the account with the **highest net deposits** and **highest withdrawals**.
3. Generate a report in JSON format (`transaction_summary.json`) structured like:
   ```json
   {
     "1001": {"deposits": 1500, "withdrawals": 200, "final_balance": 5300},
     "1002": {"deposits": 200, "withdrawals": 500, "final_balance": 2700},
     ...
   }


## Extra Twist

Add robust error handling:

Skip malformed rows.

Handle missing accounts in transactions.csv.

Log issues in error_log.txt.

Keep per-category statistics using defaultdict or similar structures:

Number of transactions per account

Number of log entries per service

Count of failed vs completed transactions

Optional: compute additional metrics:

Average deposit and withdrawal amounts

Daily transaction totals

Detect duplicate or suspicious entries



## Notes for Interview

You may use either the standard library or pandas, but show clear logic and clean code.

Focus on correctness first, then efficiency and readability.

Consider edge cases like:

Missing accounts in transactions.csv

Zero or negative balances

Failed or incomplete transactions

Repeated log messages

Organize code into functions or classes to demonstrate software engineering practices.

Be prepared to discuss how your solution could scale with large datasets.