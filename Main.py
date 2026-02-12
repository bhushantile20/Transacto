from ccount import Account


def run():
    data = {}
    while True:
        print("\n1 Create")
        print("2 Deposit")
        print("3 Withdraw")
        print("4 Show")
        print("5 Exit")

        ch = input("Choice: ")

        if ch == "1":
            try:
                no = int(input("Enter acc no: "))
                name = input("Enter name: ")
                bal = float(input("Enter balance: "))
            except:
                print("Wrong input")
                continue

            if no in data:
                print("Already exists")
                continue

            data[no] = Account(no, name, bal)
            print("Account created")

        elif ch == "2":
            try:
                no = int(input("Enter acc no: "))
                amt = float(input("Enter amt: "))
            except:
                print("Wrong input")
                continue

            if no in data:
                data[no].deposit(amt)
            else:
                print("Not found")

        elif ch == "3":
            try:
                no = int(input("Enter acc no: "))
                amt = float(input("Enter amt: "))
            except:
                print("Wrong input")
                continue

            if no in data:
                data[no].withdraw(amt)
            else:
                print("Not found")

        elif ch == "4":
            try:
                no = int(input("Enter acc no: "))
            except:
                print("Wrong input")
                continue

            if no in data:
                data[no].show()
            else:
                print("Not found")

        elif ch == "5":
            break

        else:
            print("Wrong choice")


run()
