# Accounts.AI — AI-Powered Commerce Operating System & ERP Simulator

Accounts.AI is an enterprise-grade, high-fidelity accounting educational portal, virtual commerce laboratory, and multi-user ERP simulation ecosystem. Built with a pristine Flask MVC architecture, SQLite/PostgreSQL persistent storage, and an AI Copilot engine, it combines the professional capabilities of Tally, ERPNext, Notion, Duolingo, and an AI Tutor into a single connected learning platform.

## 🚀 Key Features

* **Multi-Company ERP Architecture**: Instantly switch between corporate entities, maintain separate books of accounts, and manage multi-company reporting.
* **Complete Suite of 8 ERP Modules**:
  1. **Inventory Management**: Stock ledger, inward/outward logs, FIFO/LIFO valuation, and low stock alerts.
  2. **Payroll System**: Employee salary rolls, PF/ESI statutory calculations, and salary slip generation.
  3. **Banking Module**: NEFT/RTGS simulation, cheque handling, passbook sync, and AI Bank Reconciliation Statement (BRS) auto-matching.
  4. **Debtors & Creditors**: Accounts Receivable/Payable aging schedules, overdue alerts, and automated payment reminders.
  5. **Asset Management**: Fixed asset registers, SLM/WDV depreciation calculations, and AI tax audit recommendations.
  6. **GST Filing Center**: GSTR-1 & GSTR-3B preparation, ITC reconciliation, and cash challan disbursements.
  7. **Audit & Rectification**: Trial balance error tracking, suspense account resolution, and one-click AI rectification entry posting.
  8. **Budget Planning**: Departmental allocations, actual spending tracking, variance analysis, and AI surplus reallocation strategies.
* **Accounts.AI Copilot**: Bilingual (Hindi/English) AI assistant supporting voice interaction simulation, auto-generating journal entries from prompts, analyzing financial health ratios, detecting accounting mistakes, generating viva questions, and creating custom teacher assignments.
* **Interactive Financial Intelligence Dashboard**: Real-time KPI cards for profitability, liquidity, solvency ratios, comparative statements, and AI financial health insights.
* **Virtual Commerce Practical Examination Engine**: Timed exam workspace (45 mins) with auto-evaluation, anti-cheating tab-lock guard, and AI Viva Voce questioning.
* **Commerce League & Institutional Leaderboards**: National rankings, institutional tracking, achievement badges, and verifiable fintech certificates.
* **Advanced ERP Experience**: Keyboard-first navigation with Command Palette (`Ctrl + K`) and Floating Quick-Entry Voucher Popup (`Alt + V`).

## 📁 Professional Directory Structure

```
Accounts.AI/
│
├── app.py
├── config.py
├── requirements.txt
├── .env
├── README.md
│
├── database/ (Schema, Seeding, Connection, Migrations, Models)
├── api/ (Decoupled REST API Endpoints)
├── services/ (Core Business Logic & Simulation Engines)
├── utils/ (Helpers, Decorators, Constants, Formatter, PDF Generator)
├── templates/ (High-Fidelity Glassmorphic Jinja2 Templates)
├── static/ (CSS Design System, Modular JS Engines, Icons, Media)
├── tests/ (Comprehensive Unit & Integration Test Suites)
└── docs/ (API Docs, Workflow Architecture, Database Design, Deployment Guide)
```

## 🛠️ Installation & Quick Start

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-org/Accounts.AI.git
   cd Accounts.AI
   ```

2. **Create a virtual environment & install dependencies**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**:
   Copy `.env.example` to `.env` (or use the provided `.env`) and add your Gemini API Key if available:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

4. **Initialize & Seed Database**:
   ```bash
   python database/seed.py
   ```

5. **Run the Development Server**:
   ```bash
   python app.py
   ```
   Open `http://localhost:5000` in your browser to experience the future of commerce education.

## 🛡️ License
Proprietary & Confidential. Copyright © 2026 Accounts.AI. All rights reserved.
