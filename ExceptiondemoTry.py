def main():
    ans = 0
    try:
        print("enter the first number: ")
        no1= int (input())

        print("enter the second numebr: ")
        no2 = int(input())

        ans =  no1 / no2
    
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")

    except ValueError:
        print("error: division by non-integer is not allowed")

    print("division is : ", ans)

if __name__ == "__main__":
    main()