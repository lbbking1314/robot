import time
import random

robot_name='robot_1'
battery_level=100.0
pos=0.0
running=True
obstacle_pos=random.randint(0,1)
print(robot_name)

def move(current_pos,speed):
    noise=random.uniform(-0.1,0.1)
    dist=speed+noise
    actual_pos=current_pos+dist
    return actual_pos

print(f"{robot_name} system booting")
while running:
    if battery_level<20:   #judagement battery
        print("low battery! system shutdown")
        running=False
        break
    if obstacle_pos==1:  #judagement obstacle
        print(" obstacle ahead, robot stop!")
        break
    pos=move(pos,1.5)
    battery_level-=5.0
    obstacle_pos = random.randint(0, 1)

    print(f"status:moving | pos:{pos:.2f}m |battery_level:{battery_level}%")
    time.sleep(0.5)

