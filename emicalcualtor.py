print("===== EMI Calculator =====")

# Taking input
loan_amount = float(input("Enter Loan Amount (₹): "))
annual_interest_rate = float(input("Enter Annual Interest Rate (%): "))
loan_tenure_years = float(input("Enter Loan Tenure (in years): "))

# Converting values
monthly_interest_rate = annual_interest_rate / (12 * 100)
number_of_months = loan_tenure_years * 12

# EMI Formula
emi = (loan_amount * monthly_interest_rate * (1 + monthly_interest_rate) ** number_of_months) / \
      ((1 + monthly_interest_rate) ** number_of_months - 1)

# Total Payment & Interest
total_payment = emi * number_of_months
total_interest = total_payment - loan_amount

# Output
print("\n----- EMI Details -----")
print("Monthly EMI: ₹", round(emi, 2))
print("Total Payment: ₹", round(total_payment, 2))
print("Total Interest Payable: ₹", round(total_interest, 2))