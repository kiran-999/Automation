import sys

def main():
    if (len(sys.argv) == 1):
        print("unable to process the command line arguments")
        print("used --h for help")
        print("used --u for usage")
        return

    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or "--H"):
            print("please provide two numbers as command line arguments")
            print(f"example: python{sys.argv[0]} 10 2")
            return

        elif(sys.argv[1]=="--u" or "--U"):
            print(f"example: python{sys.argv[0]} 10 2")
            print("first number: any integer")
            print("second number: any integer")
            return

        else:
             print("invalid command line arguments")
             return 
         

    if (len(sys.argv) != 3):
            print("invalid number of arguments")
            return

    print("*"*10,"welcome to division program","*"*10)
    print("*" *40)


    no1 = int(sys.argv[1])
    no2 = int(sys.argv[2])

    ans = no1 / no2

    print("division is :", ans)

    print("*" *40)
    print("*"*15,"thanks you","*"*15)

if __name__ == "__main__":
    main()


#cmd line: python FunctionalCLA_Filter.py 10 2      