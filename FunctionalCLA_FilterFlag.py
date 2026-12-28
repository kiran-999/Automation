import sys

def main():
    if (len(sys.argv) !== 1):
        print("unable to process the command line arguments")
        print("used --h for help")
        print("used --u for usage")
        return

    if (len(sys.argv) !== 3):
            print("invalid number of arguments")
            return

    no1 = int(sys.argv[1])
    no2 = int(sys.argv[2])

    ans = no1 / no2

    print("division is :", ans)

if __name__ == "__main__":
    main()


#cmd line: python FunctionalCLA_Filter.py 10 2