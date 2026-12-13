#ask user for their name
name = input("what is your name? ")
#say hello to user and using print functions and its different parameters
print("hello,",name , end="----", sep="777")

#use of escape sequence chracter
print('\n'"riut is \"good\"")

#remove white space from str and captalize user's name
name=name.strip().title()

#use of format string (f)
print(f"hello, {name}")

#split's user name in first and last name
first , last = name.split()
print(first)
print(last)
       