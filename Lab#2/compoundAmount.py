#Zach Brower    06/25/2025
#Lab 2
#Formula to find compound interest

#CITATION - URL: https://www.investopedia.com/terms/c/compoundinterest.asp
#CITATION = Author: Fernando, Jason
#CITATION - Date Written: 07/14/2025
#CITATION - Date Accessed: 06/25/2025

a = int(input("Principal amount 'a' "))
b = int(input("Interest rate (as a percentage - excluding the 'percent sign') 'b' "))
c = int(input("Number of times the interest compounds in a year 'c' "))
d = int(input("Years 'd' "))
e = a * (1 + (b/100) / c) ** (c * d)
print (f"The result of the compound interest is {a} * (1 + ({b} / 100) / {c}) ** {c} * {d} = {e}")