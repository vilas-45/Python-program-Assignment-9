#5. Write a program which accepts one number and checks whether it is divisible by 3 and 5
#Input: 15
#Output: Divisible by 3 and 5

#-------Scripting Program--------

# A = int(input("Enter Your choice :"))
# 
# if (A % 3 == 0 & A % 5 == 0) :
#     print("divisibal by 3 and 5")
# else:
#     print("Not didvisibal 3 and 5")


def divisible(V1):

    if (V1 % 3 == 0 & V1 % 5 == 0) :
        return "divisibal by 3 and 5"
    else:
        return "Not didvisibal 3 and 5"

def main():
    A = int(input("Enter Your choice :"))

    X = divisible(A)

    print(X)

if __name__ == "__main__":
    main()