#getting weight and height
height = float(input('enter your height: '))
print(height)
print(type(height))
weight = float(input('enter your weight: '))
print(weight)
print(type(weight))
#calculate BMI, BMI = w /H2 = 703
bmi = weight/(height** 2) *703
#display bmi
print(bmi)