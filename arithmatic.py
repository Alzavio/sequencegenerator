

def generateArithmatic(a, d, n):
    return [a + i * d for i in range(n)]

def generateGeometric(a, r, n):
    return [a * r ** i for i in range(n)]


val = input("Pick one to generate:\n\n(A) for arithmatic\n\n(B) for geometric\n\n> ")
try:
    if val.upper() == "A":
        print(generateArithmatic(
            int(input("Enter first term: ")),
            int(input("Enter common ratio: ")),
            int(input("Enter number of terms: "))
        ))
    elif val.upper() == "B":
        print(generateGeometric(
            int(input("Enter first term: ")),
            int(input("Enter common ratio: ")),
            int(input("Enter number of terms: "))
        ))
    else:
        print("Invalid generation choice")
except ValueError:
    print("Invalid input")