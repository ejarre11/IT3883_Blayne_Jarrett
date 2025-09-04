def data_program():
    data = ""
    
    while True:
        print("\n[MENU]")
        print("1) Append Data")
        print("2) Clear Data")
        print("3) Display Data")
        print("4) Exit Program")
        choice = input("Enter a number: ")
    
        if choice == '1':
            ndata = input("Enter data to append: ")
            data += ndata
            print("Data has been entered.")
        elif choice == '2':
            data = ""
            print("Data has been cleared.")
        elif choice == '3':
            if data:
                print("The current data is:", data)
            else:
                print("No data available.")
        elif choice == '4':
            print("Exiting the program")
            break
        else:
            print("Invalid option.")

data_program()