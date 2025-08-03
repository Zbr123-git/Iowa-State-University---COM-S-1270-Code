#Zach Brower    7/2/2025
#Lab 4
#Combined functions for Physics

def distance (speed, time):
#CITATION - URL: https://www.thoughtco.com/solving-distance-speed-rate-time-problems-2311988
#CITATION - Author: Russell, Deb
#CITATION - Date Written: 04/05/2023
#CITATION - Date Accessed: 06/25/2025
    return speed * time

def findDistance():
    speed = int(input("Speed: "))
    time = int(input("Time: "))
    answer = distance(speed, time)
    print("The result of the distance is:", answer)


def velocity(initial_velocity, acceleration, time):
#CITATION - URL: https://study.com/academy/lesson/common-final-velocity-in-inelastic-collisions.html
#CITATION - Author: Enrera, Rochelle
#CITATION - Date Written: 11/21/2023
#CITATION - Date Accessed: 06/25/2025
    return initial_velocity + (acceleration * time)

def findVelocity():
    initial_velocity = int(input("Initial velocity in meters per second: "))
    acceleration = int(input("Acceleration in meters per second squared: "))
    time = int(input("Time in seconds: "))
    answer = velocity(initial_velocity, acceleration, time)
    print("The result of the velocity is:", answer, "m/s")

