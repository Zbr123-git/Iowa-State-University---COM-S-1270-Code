#Zach Brower    06/25/2025
#Lab 2
#Forumla for annual percentage Rate (APR)

def APR(interest, fees, loan, days):
#CITATION - URL: https://www.investopedia.com/terms/a/apr.asp
#CITATION - Author: Fernando, Jason
#CITATION - Date Written: 06/03/2024
#CITATION - Date Accessed: 06/25/2025
    return (((interest + fees) / loan) / days) * 100

def main():
    interest = int(input("Interest charges: "))
    fees = int(input("Fees: "))
    loan = int(input("Loan amount: "))
    days = int(input("Number of days in the loan term: "))
    answer = APR(interest, fees, loan, days)
    print("The result of the APR is:", answer)

if __name__ == "__main__":
    main()