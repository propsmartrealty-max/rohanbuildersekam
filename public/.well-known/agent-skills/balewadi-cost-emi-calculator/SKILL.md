---
name: balewadi-cost-emi-calculator
description: Calculate Maharashtra PMC stamp duty (6% or 5% sole female rebate), ₹30,000 registration, 5% GST, and APF bank home loan EMIs for Rohan Ekam Balewadi.
---

# Balewadi All-In Cost & Home Loan EMI Skill

Use this skill to compute statutory Pune Municipal Corporation (PMC) purchase taxes and 80% LTV home loan EMIs for Rohan Ekam residences.

## MCP Tools (`POST https://rohanbuildersekam.com/mcp`)
- `calculate_all_in_cost`: Inputs `{ basePriceInr: number, femaleCoOwner?: boolean }`
- `calculate_home_loan_emi`: Inputs `{ propertyPriceInr: number, downPaymentPercent?: number, annualInterestRate?: number, tenureYears?: number }`

## Reference Rates (2026)
- **PMC Stamp Duty**: 6% standard, 5% sole female buyer
- **Registration Fee**: ₹30,000 capped
- **GST**: 5%
- **APF Banks**: SBI, HDFC Bank, ICICI Bank, Axis Bank, Kotak Mahindra Bank, Tata Capital
