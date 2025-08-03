#Zach Brower    06/25/2025
#Lab 2
#Forumla to calculate Resistance

def resistance(voltage, current):
#CITATION - URL: https://www.ncbi.nlm.nih.gov/books/NBK441875/
#CITATION - Author: Tenny, Kevin
#CITATION - Date Written: 05/22/2023
#CITATION - Date Accessed: 06/25/2025
    return (voltage / current)

def main():
    voltage = int(input("Voltage: "))
    current = int(input("Current: "))
    answer = resistance(voltage, current)
    print("The voltage is the result of:", answer)

if __name__ == "__main__":
    main()