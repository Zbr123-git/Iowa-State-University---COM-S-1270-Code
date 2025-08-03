#Zach Brower    7/2/2025
#Lab 4
#Combined functions for Finances



def APR(interest, fees, loan, days):
#CITATION - URL: https://www.investopedia.com/terms/a/apr.asp
#CITATION - Author: Fernando, Jason
#CITATION - Date Written: 06/03/2024
#CITATION - Date Accessed: 06/25/2025
    return (((interest + fees) / loan) / days) * 100

def findApr():
    interest = int(input("Interest charges: "))
    fees = int(input("Fees: "))
    loan = int(input("Loan amount: "))
    days = int(input("Number of days in the loan term: "))
    answer = APR(interest, fees, loan, days)
    print("The result of the APR is:", answer)



def compoundamount(principal_amount, interest_rate, compounds_in_year, years):
#CITATION - URL: https://www.investopedia.com/terms/c/compoundinterest.asp
#CITATION = Author: Fernando, Jason
#CITATION - Date Written: 07/14/2025
#CITATION - Date Accessed: 06/25/2025
    return principal_amount * (1 + (interest_rate / 100) / compounds_in_year) ** compounds_in_year * years

def findCompound():
    principal_amount = int(input("Principal amount: "))
    interest_rate = int(input("Interest rate (as a percentage - excluding the 'percent sign'): "))
    compounds_in_year = int(input("Number of times the interest compounds in a year: "))
    years = int(input("Years: "))
    answer = compoundamount(principal_amount, interest_rate, compounds_in_year, years)
    print ("The result of the compound interest is:", answer)

