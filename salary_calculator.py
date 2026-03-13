print("===== Salary Calculator (India - New Regime) =====")

ctc = float(input("Enter your Annual CTC (in lakhs): "))
ctc = ctc * 100000  # convert lakhs to rupees

# Monthly Gross
monthly_gross = ctc / 12

# Basic Salary assumed 40% of CTC
basic = ctc * 0.40

# Employee PF (12% of basic)
pf = basic * 0.12 / 12

# New Regime Tax Calculation (simplified)
taxable_income = ctc

tax = 0

if taxable_income <= 300000:
    tax = 0
elif taxable_income <= 600000:
    tax = (taxable_income - 300000) * 0.05
elif taxable_income <= 900000:
    tax = 15000 + (taxable_income - 600000) * 0.10
elif taxable_income <= 1200000:
    tax = 45000 + (taxable_income - 900000) * 0.15
elif taxable_income <= 1500000:
    tax = 90000 + (taxable_income - 1200000) * 0.20
else:
    tax = 150000 + (taxable_income - 1500000) * 0.30

monthly_tax = tax / 12

# Final In-Hand
in_hand = monthly_gross - pf - monthly_tax

print("\n----- Salary Breakdown -----")
print("Monthly Gross:", round(monthly_gross, 2))
print("PF Deduction:", round(pf, 2))
print("Monthly Tax:", round(monthly_tax, 2))
print("Estimated In-Hand Salary:", round(in_hand, 2))