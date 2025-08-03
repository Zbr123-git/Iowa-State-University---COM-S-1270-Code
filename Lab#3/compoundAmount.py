#Zach Brower    06/29/2025
#Lab 3
#Formula to find compound interest

def compoundamount(principal_amount, interest_rate, compounds_in_year, years):
#CITATION - URL: https://www.investopedia.com/terms/c/compoundinterest.asp
#CITATION = Author: Fernando, Jason
#CITATION - Date Written: 07/14/2025
#CITATION - Date Accessed: 06/25/2025
    return principal_amount * (1 + (interest_rate / 100) / compounds_in_year) ** compounds_in_year * years

def main():
    principal_amount = int(input("Principal amount: "))
    interest_rate = int(input("Interest rate (as a percentage - excluding the 'percent sign'): "))
    compounds_in_year = int(input("Number of times the interest compounds in a year: "))
    years = int(input("Years: "))
    answer = compoundamount(principal_amount, interest_rate, compounds_in_year, years)
    print ("The result of the compound interest is:", answer)

if __name__ == "__main__":
    main()