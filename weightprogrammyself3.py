unit = input("Please choose your weight type it could be (Kg , Lb) : ")
weight = float(input("enter your weight : "))

if unit == "Kg":
    weight = weight*2.205
    unit ="Lbs"
    print(f"Your pound is: {round(weight , 0)} {unit}")

elif unit == "Lb":
    weight = weight/2.205
    unit ="Kg"
    print(f"Your kilogram is {round(weight , 0)}{unit}")

else:
    print(f"{weight} Please choose real weight type")

