# Ask user their name
name = input("What is your name? ").strip().title()

#split the user name into first name and last name
first, last = name.split(" ")


# Say hello to user
print("Hello, ", name, sep="???") 
#print(*objects, sep=' ', end='\n', )

print(name+ ", are you \"okay\"?")
print(f"I am glad to see you again, {first}")






