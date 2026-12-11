# The program prompts the user and waits
#name = input("Enter your name: ")
#print("You have entered "+name)
numSet = set()
while True:
    num = input("Enter number: ")
    numSet.add(num)
    user_input = input("Want to enter more numbers(Y,N)")
    is_yes = user_input == "Y" 
    print( is_yes )
    if is_yes:
        print("if")
        numSet.add(num)
        continue
    else :
        print("else")
        break

print("You have entered these numbers")
largest = 0
print("1->{}",type(largest))

for val in numSet:
    print("2->{}",type(val))
    if int(val)>largest:
        largest = int(val)

print(largest)