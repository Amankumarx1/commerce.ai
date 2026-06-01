# Accounts.AI — Professional Accounting Workflow Architecture

The platform operates on a guided, continuous ERP accounting lifecycle that connects theoretical concepts directly to enterprise financial statements.

```mermaid
graph TD
    A[Business Transaction / Simulation Action] -->|Validates Rules| B(Journal Voucher Posting)
    B -->|Automated T-Account Balancing| C(Ledger Accounts)
    C -->|Extracts Closing Balances| D(Trial Balance Generation)
    D -->|Classifies & Adjusts| E(Final Accounts Builder)
    E -->|Calculates GP| F[Trading Account]
    E -->|Calculates NP| G[Profit & Loss Account]
    E -->|Tallies Assets = Liab + Cap| H[Balance Sheet]
    F --> I[Dashboard Analytics & KPI Ratios]
    G --> I
    H --> I
```

## 🔄 Core Workflow Phases

1. **Transaction Inception**: Actions initiated in `/simulation/business` automatically generate real-time journal vouchers.
2. **Ledger Posting**: The `LedgerEngine` dynamically routes debits and credits into respective T-accounts, maintaining running balances.
3. **Trial Balance Verification**: The `TrialBalanceEngine` aggregates ledger balances and flags mathematical discrepancies or single-sided omissions.
4. **Final Accounts Extraction**: The interactive drag-and-drop builder allows students to classify accounts into Trading, P&L, and Balance Sheet zones, instantly validating against GAAP standards.
