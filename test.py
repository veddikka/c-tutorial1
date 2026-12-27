weight = float(input("enter your weight in kg: "))
height = float(input("enter your height in m: "))
bmi = weight / (height ** 2)

# 🚨 Do not modify the values above
# Write your code below 👇
if bmi<18.8:
    print("underweight")
elif bmi>18.5 and bmi<25:
    print("normal weight")
elif bmi>25 :
    print("overweight")
    