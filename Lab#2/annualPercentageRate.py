#Zach Brower    06/25/2025
#Lab 2
#Forumla for annual percentage Rate (APR)

#CITATION - URL: https://www.investopedia.com/terms/a/apr.asp
#CITATION - Author: Fernando, Jason
#CITATION - Date Written: 06/03/2024
#CITATION - Date Accessed: 06/25/2025

a = int(input("Interest charges 'a' "))
b = int(input("Fees 'b' "))
c = int(input("Loan amount 'c' "))
d = int(input("Number of days in the loan term 'd' "))
e = (((a + b) / c) / d) * 100
print(f"The result of the APR is ((({a} + {b}) / {c}) / {d}) * 100 = {e}")