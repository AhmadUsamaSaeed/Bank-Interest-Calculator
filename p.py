
# ### 🧩 11. **Bank Interest Calculator**

# Ask for principal, rate, and time.
# Calculate and print **simple interest** and **compound interest**.

# *(Concepts: Math, Functions)*

# ---
# 🧩 Bank Interest Calculator

# Function to calculate Simple Interest
def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100

# Function to calculate Compound Interest
def compound_interest(principal, rate, time):
    # Formula: A = P * (1 + r/100)^t
    amount = principal * (1 + rate / 100) ** time
    return amount - principal  # CI = A - P

# --- Input Section ---
print("🏦 Welcome to the Bank Interest Calculator\n")

try:
    principal = float(input("Enter the principal amount (₹): "))
    rate = float(input("Enter the annual interest rate (%): "))
    time = float(input("Enter the time period (in years): "))

    # --- Calculations ---
    si = simple_interest(principal, rate, time)
    ci = compound_interest(principal, rate, time)

    # --- Output Section ---
    print("\n📊 Interest Summary")
    print("----------------------------")
    print(f"Principal Amount  : ₹{principal}")
    print(f"Rate of Interest  : {rate}%")
    print(f"Time Period       : {time} years")
    print(f"Simple Interest   : ₹{si:.2f}")
    print(f"Compound Interest : ₹{ci:.2f}")
    print("----------------------------")

except ValueError:
    print("❌ Please enter valid numeric values.")
