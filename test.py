#weight=float(input("please input num1"))
#height=float(input("please input num2"))
#calculate the BMI
#bmi=float(weight/height **2)
#print(f"the BMI eqauls {bmi:.2f}")
# print(round(12.8) )

# print(abs(-5.5) )


# def my_function(maram):
#     myfunction2 = (9/5)*maram+32 ;
   
#     return myfunction2 ;

# print(my_function(10))

# def function1(x):
#     return max(x)



# def function2(x):
#     print(max(x)) 

# x=[20,25,14]

# result1=function1(x)
# print(result1)
# result2=function2(x)


# class Colour:
#     """An empty class -- all it has is a name"""
#     pass


# # ============================================================

# def display(colour):
#     """Function to print a given colour"""
#     print("Colour: ", colour.red, colour.green, colour.blue)


# colour = Colour()      # Call the constructor to make a Colour
#                        # Give it some attributes
# colour.red = 255
# colour.green = 123
# colour.blue = 53

# display(colour)


# str="hello {name}, your balance is {blc}."
# srt1=str.format(name="Alice", blc=100.50)
# print(srt1)
# print(str.capitalize())


# full_name=input("please input your  name:")

# class Person:
#     def __init__(self, name):
#         self.name = name
#     def greet(self):
#         space=self.name.find(" ")
#         self.name.capitalize()
# Person(full_name).greet()


# import math 
# print(math.sqrt(16))
# def main():
#     print("This is the main function.")


# if __name__ == "__main__":
#     main()

# class MyFirstClass:
#     def method(self):
#         print("This is a method of MyFirstClass.")

# object = MyFirstClass()
# object.method()   

# input1=True
# input2=False
# if input1 and not input2:
#         print("Condition is True")


# param1=int(input("please input your numbder:"))

# if param1>10:
#     print("the number is greater than 10")
# elif param1==10:   
#     print("the number is equal to 10")
# else:
#     print("the number is less than 10")

# fruits=["apple","banana","orange"]

# for fruit in fruits:
#     print(fruit)

# counter=0
# while counter<5:
#     print("Counter:", counter)
#     counter += 1

# for number in range(1, 6):
    
#     if number == 3:
#         break

#     print("Number:", number)

# fruits=["apple","banana","orange"]
# fruits[1] = "blueberry"
# fruits.append("kiwi")
# vegetables = ["carrot", "potato"]
# print(vegetables+fruits)
# dimensions = (200, 50)
# print(dimensions)
# more_dimensions = (100, 75)
# print(more_dimensions+dimensions)


# person = {"name": "Alice", "age": 25, "city": "New York"}
# print(person["name"])
# print(person.get("age"))
# print(person.keys())
# print(person.values())
# primary_colors = {"red", "blue", "yellow"}
# secondary_colors = {"green", "orange", "purple"}
# # all_colors = primary_colors | secondary_colors # Union of set
# # print(all_colors)
# # common_colors = primary_colors & secondary_colors # Intersection of sets
# # print(common_colors)
# unique_colors = primary_colors - secondary_colors # Difference of sets
# print(unique_colors)




# file = open('week2.py', 'r')
# # content = file.read()
# # print(content)
# lines = file.readlines()
# print(lines)
    



# name = str(input("Enter first & last name separated by single space: "))

# def capitalized_name(name):
#     space = name.find(" ")
#     print(space)
# first_name = name[:space].capitalize()

# last_name = name[space + 1:].capitalize()

# print(f"Hi {first_name} {last_name}")
    

