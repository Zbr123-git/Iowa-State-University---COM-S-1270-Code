#Zach Brower    6/29/2025
#Lab 3
#Formula to find final veloctiy

def velocity(initial_velocity, acceleration, time):
#CITATION - URL: https://study.com/academy/lesson/common-final-velocity-in-inelastic-collisions.html
#CITATION - Author: Enrera, Rochelle
#CITATION - Date Written: 11/21/2023
#CITATION - Date Accessed: 06/25/2025
    return initial_velocity + (acceleration * time)

def main():
    initial_velocity = int(input("Initial velocity in meters per second: "))
    acceleration = int(input("Acceleration in meters per second squared: "))
    time = int(input("Time in seconds: "))
    answer = velocity(initial_velocity, acceleration, time)
    print("The result of the velocity is:", answer, "m/s")

if __name__ == "__main__":
    main()
