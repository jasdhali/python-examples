# Dictionary 
a={"name":"harry",
    "from":"india",
    "marks":[92,98,96]
    }

print( type(a.items()) )
print( type(a) )
try:
    print( a.get("name") )
except TypeError:
    print("Some exception")
finally:
    print("Completed........")    

# Exercises

s = {18,"18"}
print(len(s))