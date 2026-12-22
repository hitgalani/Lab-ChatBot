print("SELF-DRIVING CAR - REWARD AND PENALTY SYSTEM")

reward = 0

signal = input("Enter trsffic signal (red/green): ").lower()
speed = int(input("Enter car speed:"))
pedestrian = input("Is People Crossing the Road?(yes/No): ").lower()

#Rule 1: Traffic signal
if signal =="red":
    stopped = input("Did the car stop?(yes/No): ").lower()

    if stopped == "yes":
        reward +=10
        print("Reward: +10 for stopping at red signal")

    else:
        reward -= 10
        print("Penalty: -10 for crossing red signal")

if speed <= 50:
    reward += 10
    print("Reward: +10 for following speed limit")

else:
    reward -= 10
    print("Penalty: -10 for overspeeding")

if pedestrian == "yes":
    gave_way = input("Did the car stop people Crossing the Road?(yes/No): ").lower()

    if gave_way == "yes":
        reward += 20
        print("Reward: +20 for People Crossing the Road safety")
    else:
        reward -=20
        print("Penalty: _20 for not giving way")

print("\nToral Reward:",reward)

if reward > 0:
    print("Good driving behaviour!")
elif reward < 0:
    print("Poor driving behaviour!")
else:
    print("No net reward or penalty")
    