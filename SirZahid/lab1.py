list=[1,2]
flag=-1
while(True):
    print("1. Display all elements ")
    print("2. Add new value  ")
    print("3. Insert a value  ")
    print("4. Remove a value ")
    print("5. Update value  ")
    print("6. Search a value ")
    print("7. Display total number of  elements ")
    print("8. Display mminimum Value  ")
    print("9. Display maximum ")
    print("10. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        if list==[]:
            print("No elements ")
            continue
        else:
            print(list)
    elif choice == "2":
        value=int(input("Enter new value: "))
        list.append(value)
    elif choice == "3":
        value=int(input("Enter value: "))
        i=int(input("Enter the index: "))
        list.insert(i,value)

    elif choice == "4":
        value=int(input("Enter value: "))
        for i in range(len(list)):
            if value==list[i]:
                list.remove(value)
                flag=1
        if(flag==-1):
            print("value not found ")

    elif choice == "5":
        value1=int(input("Enter value: "))
        a=list.index(value1)
        list.remove(value1)
        value2 = int(input("Enter updated value: "))
        list.insert(a,value2)

    elif choice == "6":
        value=int(input("Enter value: "))
        if value in list:
         b = list.index(value)
         print(b)
        else:
            print("value not found ")

    elif choice == "7":
         print(len(list))
    elif choice == "8":
        print("minimum = ",min(list))
    elif choice == "9":
        print("maximum = ",max(list))
    elif choice == "10":
        print("Exiting")
        break









