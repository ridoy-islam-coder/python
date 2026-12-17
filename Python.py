print('hello')
# my name is hrdoy 
"""
age=35  #integer

print(age)

year= 75.8
print(year)  

"""
#List data types
mylist=["hrdoy", "sabbir", "shuvo"]
print(mylist)
mylist=[1,2,8, "sabbir", "shuvo"]
print(mylist[4])
#  List and tuple same but tuple is immutable and list is mutable
#tuple data types
cities=("dhaka", "chittagong", "khulna")
print(cities[1])
cities=("dhaka", "chittagong", "khulna", "rajshahi")
print(cities)

# range data types
myrange=range(1, 10, 2)
print(*myrange)

#buolean data types
x=True
y=False
print(x)

#none data types
z=None
print(z)

#dictionary data types
mydict={
    "name":"hrdoy", 
    "age":35, 
    "city":"dhaka",
    "is_student":True
    }
print(mydict)
print(mydict["name"])

# set data type indexing is not possible in set data type
unique_numbers={1, 2, 3, 4, 5}
print(unique_numbers)
#frozen set data type indexing is not possible in frozen set data type
frozen_numbers=frozenset([1, 2, 3, 4, 5])
print(frozen_numbers)

#data type checking
chake=type(mydict)
print(chake)

"""
name=input("Enter your name: ")
print("Hello, " + name + "!")
"""

num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
sum=num1+num2
print("The sum is: ", sum)

celsius=float(input("Enter temperature in Celsius: "))
fahrenheit=(celsius * 9/5) + 32
print(f"{celsius}°C is equal to {fahrenheit}°F")
