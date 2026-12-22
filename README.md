
# Banking Operations and Credit Risk Analytics System

A Python-based banking application designed to simulate core banking operations and analyse financial and credit risk metrics.

The project combines customer account management, transaction processing, loan management, credit risk modelling, and banking financial analytics in one integrated application.

## Features

### 1. Core Banking Operations
- Customer registration and account management
- Savings and current accounts
- Deposits and withdrawals
- Fund transfers between accounts
- Transaction history and account balance tracking

### 2. Loan Management
- Loan application and eligibility assessment
- EMI calculation
- Loan amortisation schedules
- Interest and principal breakdown
- Loan repayment tracking

### 3. Credit Risk Analytics
- Customer financial profile analysis
- Debt-to-income ratio calculation
- Probability of Default (PD) estimation
- Machine learning-based credit risk classification
- Expected Credit Loss (ECL) calculation

### 4. Banking Financial Analytics
- Interest income and expense analysis
- Net Interest Margin (NIM)
- Loan portfolio analysis
- Basic liquidity analysis
- Interactive financial dashboards

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| SQLite | Relational database |
| Pandas | Data manipulation |
| NumPy | Numerical computation |
| Scikit-learn | Machine learning |
| Streamlit | Interactive application |
| Plotly | Data visualisation |

## Project Structure

```text
banking_analytics/
│
├── data/
│   └── .gitkeep
│
├── database.py
├── banking.py
├── loans.py
├── credit_risk.py
├── analytics.py
├── app.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd banking_analytics
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize the database

```bash
python database.py
```

### 5. Launch the application

```bash
streamlit run app.py
```

## Banking Concepts Covered

- Banking assets and liabilities
- Deposit and lending operations
- Simple and compound interest
- Loan amortisation
- Credit risk and default probability
- Expected Credit Loss
- Net Interest Margin
- Liquidity analysis

## Disclaimer

This project is developed for educational and analytical purposes. It is a simplified banking simulation and is not intended for processing real financial transactions or making actual lending decisions.

## Development Status

Currently under development. Features and documentation will be updated as modules are implemented.
