# Accounts.AI — REST API Documentation

Accounts.AI exposes a decoupled, modular REST API for seamless integration with mobile apps, external LMS platforms, and enterprise ERP tools.

## 🔐 Authentication API (`/api/auth`)

### `POST /api/auth/login`
Authenticates a user and establishes a session.
* **Request Body**:
  ```json
  {
    "email": "aman@example.com",
    "password": "securepassword"
  }
  ```
* **Response (200 OK)**:
  ```json
  {
    "success": true,
    "role": "student"
  }
  ```

## 📊 Accounting & ERP API (`/api/accounting`, `/api/erp`)

### `POST /api/accounting/journal`
Posts a journal entry into the active company ledger.
* **Request Body**:
  ```json
  {
    "entry_date": "2026-04-01",
    "account_title": "Cash A/c",
    "debit": 1000000.0,
    "credit": 0.0,
    "description": "Capital investment"
  }
  ```
* **Response (200 OK)**:
  ```json
  {
    "success": true,
    "message": "Journal entry added successfully!"
  }
  ```

### `POST /api/simulation/action`
Executes a business simulation action (e.g., buying inventory, paying salary) and triggers automated ledger posting.
