#Zach Brower    7/6/2025
#Lab #5
#Creating a Amortization calculator with user input

def studentLoanAmortization(principal, yearlyInterestRate, numberOfYears):

    monthlyInterestRate = yearlyInterestRate / 12
    totalPayments = numberOfYears * 12
    monthlyPayments = principal * (monthlyInterestRate * (1 + monthlyInterestRate) ** totalPayments) / ((1 + monthlyInterestRate) ** totalPayments - 1)
    monthlyInterestPayment = principal * yearlyInterestRate / 12
    monthlyPrincipalPayment = monthlyPayments - monthlyInterestPayment
    principalBalance = principal - monthlyPrincipalPayment
    print("Period" '\t' "Total Payment Due" '\t' "Computed Interest Due" '\t' "Principal Due" '\t' "Principal Balance")
    for i in range(numberOfYears * 12):
        interestPayments = principal * monthlyInterestRate
        principalPayment = monthlyPayments - interestPayments
        principal -= principalPayment
        if principal < 0:
            principal = 0
        print(f"{i+1:<8}{monthlyPayments:<30.2f}{interestPayments:<20.2f}{principalPayment:<20.2f}{principal:<20.2f}")


    #     print(i * 12)
    pass

def main():
    principal = float(input("Enter the principal as an integer: "))
    yearlyInterestRate = float(input('Enter the yearly interest rate as an interger in decimal form "Example : 0.05" '))
    numberOfYears = int(input("Enter the number of years as an integer "))
    calculation = studentLoanAmortization(principal, yearlyInterestRate, numberOfYears)

if __name__ == "__main__":
    main()