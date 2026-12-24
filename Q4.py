# 4. Write a program which accepts one number and prints cube of that number.

#-------Scripting Program--------

# a = int(input("Enter your choice numner : "))
# a = a*a*a
# #print("This number Squar : ",a)


def squar(l):
    a = l*l*l
    return a

def main():
    A = int(input("Enter your choice numner : "))

    B = squar (A)

    print("This number Squar",B)

if __name__ == "__main__":
    main()


#--------- Functional---------

# squar= lambda l: l*l*l
# 
# def main():
#     A = int(input("Enter your choice numner : "))
# 
#     B = squar (A)
# 
#     print("This number Squar",B)
# 
# if __name__ == "__main__":
#     main()
