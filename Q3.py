#3. Write a program which accepts one number and prints square of that number.
#Input: 5
#Output: 25

#-------Scripting Program--------

# a = int(input("Enter your choice numner : "))
# a = a*a
# #print("This number Squar : ",a)
# 

# def squar(l):
#     a = l*l
#     return a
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



#--------- Functional---------

squar= lambda l: l*l

def main():
    A = int(input("Enter your choice numner : "))

    B = squar (A)

    print("This number Squar",B)

if __name__ == "__main__":
    main()

