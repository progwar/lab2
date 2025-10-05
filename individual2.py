a = int(input("Enter the rotation angle(0 < a < 360): "))
if a <= 0 or a >= 360:
    print("Error: the angle must be in the range 0 < y < 360")
else:
    hours = a // 30
    ostdeegres = a % 30
    minutes = int(ostdeegres * 2)
    print(f"The rotation angle is {a} degrees")
    print(f"It's been a full {hours} hours")
    print(f"It's been a full {minutes} minutes")