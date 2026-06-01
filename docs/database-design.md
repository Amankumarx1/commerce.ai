# Accounts.AI — Database Design & Multi-Company Architecture

Accounts.AI utilizes a highly normalized relational database schema designed to support multi-tenant isolation, role-based access control (RBAC), and complex financial reporting.

## 🗄️ Core Entity-Relationship Model

```mermaid
erDiagram
    COMPANIES ||--o{ COMPANY_USERS : has
    COMPANIES ||--o{ COMPANY_SETTINGS : configures
    USERS ||--o{ COMPANY_USERS : belongs_to
    USERS ||--o{ JOURNAL_ENTRIES : creates
    USERS ||--o{ VOUCHERS : records
    VOUCHERS ||--|{ VOUCHER_LINES : contains
    USERS ||--o{ STUDENT_PROGRESS : tracks
```

## 📋 Key Schema Tables

* `companies`: Stores unique corporate entities, GSTIN, and business classifications.
* `company_users`: Mapping table establishing RBAC (`owner`, `accountant`, `auditor`) for multi-tenant isolation.
* `journal_entries`: Persistent transaction log capturing entry dates, account titles, debits, credits, and narrations.
* `vouchers` & `voucher_lines`: Master-detail tables supporting complex multi-debit/multi-credit accounting entries.
* `student_progress`: Gamification tracking table logging XP, quiz scores, and module completion timestamps.
