#Zach Brower    6/29/2025
#Lab 3
#Formula to get distance

def distance (speed, time):
#CITATION - URL: https://www.thoughtco.com/solving-distance-speed-rate-time-problems-2311988
#CITATION - Author: Russell, Deb
#CITATION - Date Written: 04/05/2023
#CITATION - Date Accessed: 06/25/2025
    return speed * time

def main():
    speed = int(input("Speed: "))
    time = int(input("Time: "))
    answer = distance(speed, time)
    print("The result of the distance is:", answer)

if __name__ == "__main__":
    main()