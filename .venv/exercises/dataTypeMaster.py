name = "Guest--No name yet provide"

def showDetails():
    global name
    name = "Emmyson"
    age = 23
    print("His name is:", name, "and the age is:", age)

# showDetails()
# More about bitwise operator 


def FindBitWise(numbers):
    a,b,*rest =numbers
    result =a|b
    return result

print(FindBitWise([1,2,3,4]))
    
