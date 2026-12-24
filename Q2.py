#2. Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.
#Input: 10 20
#Output: 20 is greater


def great(v1,v2):
     #result = 0
     if(v1>v2):
        return v1
     else:
        return v2
     #return result

def main():
    vlaues1 = int(input("Enter Your 1st no."))
    vlaues2 = int(input("Enter Your 1st no."))

    sum = great(vlaues1,vlaues2)

    print(sum,"is greater")

if __name__ == "__main__":
    main()