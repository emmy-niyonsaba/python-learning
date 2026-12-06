

studentData = {
    "name":"Emmanuel",
    "age":12,
    "class":"IT A",
    "cureentCourse":"Python and Fundamental of AI"
}

# For in method by defout work with the key 
for key in studentData:
    print(key)

#to have the values you have to add .values for the dictional

for value in studentData.values():
    print(value)


for k,v in studentData.items():
    print(k,": ",v)