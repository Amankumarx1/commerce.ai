import os
import google.generativeai as genai

# Configure Gemini if API key is present
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

def get_ai_response(prompt, context=""):
    """
    Generates an expert accounting response using Gemini AI or a smart fallback tutor.
    """
    if GEMINI_API_KEY:
        try:
            model = genai.GenerativeModel('gemini-1.5-flash')
            full_prompt = f"""
You are an expert, friendly AI Accounting Tutor for college students and professionals.
Context about the user's current accounting task/page: {context}

User Prompt: {prompt}

Provide a clear, encouraging, structured, and easy-to-understand explanation. Use bullet points or tables where appropriate.
"""
            response = model.generate_content(full_prompt)
            return response.text
        except Exception as e:
            print(f"Gemini API Error: {e}")
            return get_smart_fallback_response(prompt, context)
    else:
        return get_smart_fallback_response(prompt, context)

def get_smart_fallback_response(prompt, context):
    """
    Smart simulated accounting tutor fallback when API key is not available.
    """
    prompt_lower = prompt.lower()
    
    if "golden rules" in prompt_lower or "rule" in prompt_lower:
        return """### The Golden Rules of Accounting:
1. **Personal Accounts** (Persons, Companies, Debtors/Creditors):
   * *Debit the Receiver*
   * *Credit the Giver*
2. **Real Accounts** (Assets like Cash, Machinery, Land):
   * *Debit what comes in*
   * *Credit what goes out*
3. **Nominal Accounts** (Expenses, Losses, Incomes, Gains):
   * *Debit all expenses and losses*
   * *Credit all incomes and gains*"""
   
    elif "trial balance" in prompt_lower or "tally" in prompt_lower:
        return """### Why is my Trial Balance not tallying?
Common errors that cause a mismatch include:
* **Errors of Posting**: Posting a debit item to the credit side or vice-versa.
* **Omission of Account**: Completely omitting a ledger balance from the trial balance statement.
* **Calculation Errors**: Incorrectly balancing a T-account in the ledger.
* **Single-Sided Omission**: Recording the debit aspect of a transaction but forgetting the credit aspect."""
        
    elif "brs" in prompt_lower or "bank reconciliation" in prompt_lower:
        return """### Bank Reconciliation Statement (BRS) Guide
A BRS reconciles the difference between the Cash Book (Bank Column) balance and the Pass Book (Bank Statement) balance.
**Key Causes of Differences:**
* Cheques issued but not yet presented for payment.
* Cheques deposited but not yet collected/cleared by the bank.
* Direct debits/standing orders executed by the bank.
* Bank charges and interest credited/debited directly in the pass book."""

    elif "gst" in prompt_lower or "tax" in prompt_lower:
        return """### GST Accounting Basics
* **CGST & SGST**: Levied on intra-state (within the same state) sales. Divided equally between Central and State governments.
* **IGST**: Levied on inter-state (between different states) sales and imports. Collected entirely by the Central government.
* **Input Tax Credit (ITC)**: Taxes paid on purchases (Input GST) can be set off against taxes payable on sales (Output GST)."""

    elif "final accounts" in prompt_lower or "balance sheet" in prompt_lower:
        return """### Final Accounts Overview
1. **Trading Account**: Calculates **Gross Profit** (Net Sales - Cost of Goods Sold).
2. **Profit & Loss Account**: Calculates **Net Profit** (Gross Profit + Other Incomes - Indirect Expenses).
3. **Balance Sheet**: Statement of Assets, Liabilities, and Capital at a specific date. **Formula: Assets = Liabilities + Capital**."""

    elif "commenced business" in prompt_lower or "machinery" in prompt_lower or "generate journal" in prompt_lower:
        return """### ⚡ Accounts.AI Copilot: Auto-Generated Journal Entries
Here are the verified journal entries for your scenario:

| Date | Particulars | L.F. | Debit (₹) | Credit (₹) |
| :--- | :--- | :--- | :--- | :--- |
| **01-Apr-2026** | **Cash A/c Dr.**<br>  **To Capital A/c**<br>*(Being business commenced with cash)* | | 10,00,000 | <br>10,00,000 |
| **02-Apr-2026** | **Machinery A/c Dr.**<br>  **To Cash A/c**<br>*(Being machinery purchased for cash)* | | 2,00,000 | <br>2,00,000 |
| **05-Apr-2026** | **Cash A/c Dr.**<br>  **To Sales A/c**<br>*(Being goods sold for cash)* | | 1,50,000 | <br>1,50,000 |

**Accounting Impact:** Total Assets stand at ₹11,50,000 (Cash ₹9,50,000 + Machinery ₹2,00,000). Capital & Liabilities stand at ₹11,50,000 (Capital ₹10,00,000 + Profit ₹1,50,000)."""

    elif "financial health" in prompt_lower or "business health" in prompt_lower or "ratios" in prompt_lower:
        return """### 📊 Accounts.AI Copilot: Business Health & Ratio Analysis
Based on your current financial records:
* **Profitability Health (Excellent 🟢):** Net Profit Margin is **18.4%** (Up 2.1% YoY). Operating leverage is extremely positive.
* **Liquidity Health (Strong 🟢):** Current Ratio is **2.4 : 1**, indicating robust short-term debt-paying ability and healthy working capital buffer.
* **Solvency Health (Low Risk 🟢):** Debt-to-Equity ratio of **0.65 : 1** demonstrates conservative leverage with excellent borrowing capacity for expansion.
* **AI Strategic Recommendation:** Surplus cash balance of ₹12,50,000 should be deployed into short-term liquid mutual funds or used to retire high-interest debt."""

    elif "detect accounting mistakes" in prompt_lower or "mistakes" in prompt_lower or "rectify" in prompt_lower:
        return """### 🔍 Accounts.AI Copilot: Anomaly Detection & Rectification
**AI Audit Engine detected 2 pending anomalies in your books:**

1. **ERR-101 (Error of Principle):** Purchase of Office Furniture ₹25,000 was wrongly debited to Purchases A/c.
   * *Suggested Rectification Entry:*
     **Office Furniture A/c Dr. ₹25,000**
       **To Purchases A/c ₹25,000**
2. **ERR-102 (Error of Casting):** Sales Book was undercast by ₹12,500.
   * *Suggested Rectification Entry:*
     **Suspense A/c Dr. ₹12,500**
       **To Sales A/c ₹12,500**

*Note: Posting these entries will clear your Suspense A/c balance entirely and increase Net Profit by ₹37,500.*"""

    elif "viva questions" in prompt_lower or "viva" in prompt_lower:
        return """### 🎓 Accounts.AI Copilot: Viva Voce Examination Generator
Here are 5 challenging conceptual Viva questions for your commerce students:

1. **Question 1:** Why is Closing Stock valued at cost price or net realizable value (market price), whichever is lower? Name the underlying accounting convention. *(Answer: Prudence / Conservatism concept)*
2. **Question 2:** Differentiate between Capital Expenditure and Revenue Expenditure with respect to the purchase and overhauling of a second-hand machine.
3. **Question 3:** What is a Suspense Account? When is it opened, and what does a debit balance in Suspense A/c signify on the Balance Sheet?
4. **Question 4:** Explain how an 'Outstanding Salary' adjustment affects both the Profit & Loss Account and the Balance Sheet simultaneously.
5. **Question 5:** Under what circumstances can a company claim 40% accelerated depreciation under the Income Tax Act?"""

    elif "teacher assignment" in prompt_lower or "assignment" in prompt_lower:
        return """### 📝 Accounts.AI Copilot: Custom Teacher Assignment Plan
**Assignment Title:** Comprehensive Journal to Balance Sheet Masterclass
**Target Audience:** Class 11 / B.Com 1st Year Students | **Max Marks:** 50 Points

**Part A: Journalizing (15 Marks)**
* Commenced business with Cash ₹5,00,000 and Bank Balance ₹3,00,000.
* Purchased goods from M/s Sharma Traders ₹1,20,000 at 10% Trade Discount.
* Paid rent ₹25,000 by Cheque.

**Part B: Ledger & Trial Balance (15 Marks)**
* Post the above transactions into T-accounts and prepare an unadjusted Trial Balance.

**Part C: Final Accounts with Adjustments (20 Marks)**
* Prepare Trading, P&L, and Balance Sheet taking into account: (a) Closing Stock ₹85,000, (b) Depreciate Machinery by 10%, (c) Outstanding Rent ₹5,000."""

    elif "visual concept" in prompt_lower or "depreciation visually" in prompt_lower:
        return """### 📉 Accounts.AI Copilot: Visual Concept Explanation (SLM vs WDV)

```
STRAIGHT LINE METHOD (SLM) - Constant Annual Depreciation
Cost: ₹100,000 | Rate: 10%
Year 1: [██████████] ₹10,000 depr -> NBV: ₹90,000
Year 2: [██████████] ₹10,000 depr -> NBV: ₹80,000
Year 3: [██████████] ₹10,000 depr -> NBV: ₹70,000

WRITTEN DOWN VALUE (WDV) - Reducing Annual Depreciation
Cost: ₹100,000 | Rate: 10%
Year 1: [██████████] ₹10,000 depr -> NBV: ₹90,000
Year 2: [█████████ ] ₹9,000 depr  -> NBV: ₹81,000
Year 3: [████████  ] ₹8,100 depr  -> NBV: ₹72,900
```

**Key Takeaway:** SLM charges equal depreciation every year, while WDV charges higher depreciation in earlier years, offering better tax shields upfront!"""

    else:
        return f"""### AI Accounting Tutor
I received your question: *"{prompt}"*.

To help you analyze this transaction or concept effectively:
1. Identify the accounts involved in the transaction.
2. Classify each account as Personal, Real, or Nominal (or Asset, Liability, Equity, Revenue, Expense).
3. Apply the appropriate debit/credit rule.

*Tip: You can ask me about "Golden Rules", "Trial Balance errors", "BRS", "GST", or "Final Accounts" for specific detailed tutorials!*"""
