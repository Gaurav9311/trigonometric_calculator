# Trigonometric calculations
import math as m

print("Trigonometric calculations")
print("sin | cos | tan | cot | sec | cosec")
print("Type 'exit' to quit\n")
while True:
    user = input("Enter the Trigonometric functon:- ")

    if user.lower() == "exit":
        print("Goodbye")
        break

    """These are standard angle values: 0, 30, 45, 60, 90, 120, 180, 360"""
    try:
        y,x = user.split()
        value = int(x)
        rad = m.pi / 180 * value
        if value in [0,30, 45, 60, 90, 120, 180, 360]:
            # sin
            if y == "sin":
                result = m.sin(rad)
                print(f"{y} {value}:- {round(result,4)}")
            # cos
            elif y == "cos":
                result = m.cos(rad)
                print(f"{y} {value}:- {round(result,4)}")
            # tan
            elif y == "tan":
                if value in [90,270]:
                    print(f"{y} {value}:- undefined")
                else:
                    result = m.tan(rad)
                    print(f"{y} {value}:- {round(result,4)}")
            # cot
            elif y == "cot":
                if value in [0,180,360]:
                    print(f"{y} {value}:- undefined")
                else:
                    result = 1/m.tan(rad)
                    print(f"{y} {value}:- {round(result, 4)}")
            # sec
            elif y == "sec":
                if value in [90,270]:
                    print(f"{y} {value}:- undefined")
                else:
                    result = 1/m.cos(rad)
                    print(f"{y} {value}:- {round(result, 4)}")
            # cosec
            elif y == "cosec":
                if value in [0,180,360]:
                    print(f"{y} {value}:- undefined")
                else:
                    result = 1/m.sin(rad)
                    print(f"{y} {value}:- {round(result, 4)}")
            else:print("⚠️ Invalid function!")
        else:print("⚠️ Please enter a valid angle (0, 30, 45, 60, 90, 120, 180, 270, 360)")
    except:print(f"❌ Wrong input! Try again\n")













