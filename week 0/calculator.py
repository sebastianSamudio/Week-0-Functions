x = int(input("What's x?"))
y = int(input("What's y?"))

print(x + y)

#Float
x2 = float(input("What's x2?"))
y2 = float(input("What's y2?"))

z = round(x2 + y2)
print(f"{z:,}")

#divited
a = float(input("What's a?"))
b = float(input("What's b?"))

'z = round(a/b, 2)'

print(f"{z: .2f}")


# Funtion
def main():
    x = int(input("What's x? "))
    print("x square is", square(x))

main()
def square(n):
    return n * n 
    