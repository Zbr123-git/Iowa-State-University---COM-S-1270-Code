#Zach Brower    7/2/2025
#Lab 4
#Combined functions for Ohms Law

def voltage(current, resistance):
#CITATION - URL: https://www.thoughtco.com/kirchhoffs-laws-for-current-and-voltage-2698910
#CITATION - Author: Jones, Andrew Zimmerman
#CITATION - Date Written: 04/23/2025
#CITATION - Date Accessed: 06/25/2025
    return current * resistance

def findVoltage():
    current = int(input("Current: "))
    resistance = int(input("Resistance: "))
    answer = voltage(current, resistance)
    print("The result of the voltage is:", answer)




def resistance(voltage, current):
#CITATION - URL: https://www.ncbi.nlm.nih.gov/books/NBK441875/
#CITATION - Author: Tenny, Kevin
#CITATION - Date Written: 05/22/2023
#CITATION - Date Accessed: 06/25/2025
    return (voltage / current)

def findResistance():
    voltage = int(input("Voltage: "))
    current = int(input("Current: "))
    answer = resistance(voltage, current)
    print("The resistance is the result of:", answer)




def current(voltage, resistance):
#CITATION - URL: https://www.thoughtco.com/electrical-current-2698954#:~:text=I%3DV%2FR,conductor%20in%20units%20of%20ohms.
#CITATION - Author: Jones, Andrew Zimmerman
#CITATION - Date Written: 04/29/2025
#CITATION - Date Accessed: 06/25/2025
    return (voltage / resistance)

def findCurrent():
    voltage = int(input("Voltage "))
    resistance = int(input("Resistance "))
    answer = current(voltage, resistance)
    print("The current is the result of:", answer)

