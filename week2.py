def capitalized_name(name):
    space = name.find(" ")
    print(space)
    first_name = name[:space].capitalize()
    last_name = name[space + 1:].capitalize()
    print(f"Hi {first_name} {last_name}")
    return first_name, last_name
  

capitalized_name(input("Enter first & last name separated by single space: "))
