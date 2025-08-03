#Zach Brower    06/29/2025
#Lab 3
#Formula to calculate Voltage

def voltage(current, resistance):
#CITATION - URL: https://www.thoughtco.com/kirchhoffs-laws-for-current-and-voltage-2698910
#CITATION - Author: Jones, Andrew Zimmerman
#CITATION - Date Written: 04/23/2025
#CITATION - Date Accessed: 06/25/2025
    return current * resistance

def main():
    current = int(input("Current: "))
    resistance = int(input("Resistance: "))
    answer = voltage(current, resistance)
    print("The result of the voltage is:", answer)

if __name__ == "__main__":
    main()