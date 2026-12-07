import math

#ARM-01连杆长度，单位：米

L1 = 0.30
L2 = 0.20
BASE_HEIGHT = 0.05

def forward_kinematics(theta1,theta2):
	theta1 = math.radians(theta1)
	theta2 = math.radians(theta2)
#计算末端坐标
	x = L2*math.sin(theta2)*math.cos(theta1)
	y = L2*math.sin(theta2)*math.sin(theta1)
	z = BASE_HEIGHT +L1 +L2 * math.cos(theta2)
	return x,y,z

if __name__ == "__main__":
	theta1 = float(input("请输入底座角度（度）："))
	theta2 = float(input("请输入肘关节角度（度）："))
	x,y,z = forward_kinematics(theta1,theta2)

	print("\nARM-01 末端位置：")
	print(f"x = {x:.4f}m")
	print(f"y = {y:.4f}m")
	print(f"z = {z:.4f}m")
