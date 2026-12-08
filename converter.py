weight = float(input("Enter your weight: "))
height = float(input("Enter your height: "))
weight_unit = input("Enter a unit (kg or lbs): ")
height_unit = input("Enter a unit (m or cm ): ")


if weight_unit == "kg"  and height_unit == "m" :
    bmi = weight / (height ** 2)

elif weight_unit == "lbs"  and height_unit == "m" :
    bmi = (weight) / (height ** 2) / 2.205
     
elif weight_unit == "lbs"  and height_unit == "cm" :
    bmi = (weight/2.205) / ((height/100) ** 2)

elif weight_unit == "kg" and height_unit == "cm" :
    bmi = (weight) / ((height/100) ** 2 )

else:
        print("Invalid unit. Please enter 'kg' or 'lbs'.")

print(f"Your BMI is: {round(bmi, 2)}")

if bmi < 18.5:
    print("You are underweight.")
elif 18.5 <= bmi < 24.9:
    print("You have a normal weight.")
elif 25 <= bmi < 29.9:
    print("You are overweight.")
else:
    print("You are obese")

