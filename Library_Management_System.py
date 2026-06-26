def login():
    username = input(" Enter Username : ")
    password = input(" Enter Password : ")
    if username == "kanhaiya lal kumawat" and password == "1935":
        print(" Login Successful\n ")
        return True
    else :
        print(" Invalid Username And Password ")
        return False
        exit()

def add_book():
    book_id = input(" Enter Book ID : ")
    book_name = input(" Enter Book Name : ")
    author_name = input(" Enter Author Name : ")
    file = open("Library Management System/library.txt", "a")
    file.write(book_id + "," + book_name + "," + author_name + "\n")
    file.close()
    print(" Book Added Succesfully ")

def view_books():
    file = open("Library Management System/library.txt", "r")
    data = file.read()
    if data == "":
        print(" No Books Available ")
    else:
       print("\n===== Books List =====")
       print(data)
       file.close()

def search_book():
    search_id = input(" Enter Search ID : ")
    file = open("Library Management System/library.txt", "r")
    found = False
    for line in file:
        data = line.strip().split(",")
        if data[0] == search_id :
            print("\n=== Book Found === ")
            print(" Book ID : ",data[0])
            print(" Book Name : ",data[1])
            print(" Author Name : ",data[2])
            found = True
            break
    if found == False:
        print(" Book Not Found ")
    file.close()

def delete_book():
    delete_id = input(" Enter Book ID to Delete : ")
    file = open("Library Management System/library.txt", "r")
    lines = file.readlines()
    file.close()
    file = open("Library Management System/library.txt", "w")
    found = False
    for line in lines:
        data = line.strip().split(",")
        if data[0] != delete_id:
            file.write(line)
        else:
            found = True
    file.close()
    if found == True:
        print(" Book Deleted Successfully ")
    else:
        print(" Book Not Found ")

def update_book():
    update_id = input(" Enter Book ID to Update : ")
    file = open("Library Management System/library.txt", "r")
    lines = file.readlines()
    file.close()
    found = False
    for line in lines:
        data = line.strip().split(",")
        if data[0] == update_id:
            new_book_name = input(" Enter New Book Name : ")
            new_author_name = input(" Enter New Author Name : ")
            file.write(update_id + "," + new_book_name + "," + new_author_name + "\n")
            found = True
        else :
            file.write(line)
    file.close()
    if found == True:
        print(" Book Updated Successfully ")
    else :
        print(" Book Not Found ")

def borrow_book():
    borrow_id = input(" Enter Book ID : ")
    file = open("Library Management System\library.txt", "r")
    found = False
    for line in file:
        data = line.strip().split(",")
        if data[0] == borrow_id:
            print(" Book Issued Successfully ")
            print(" Book Name : ",data[1])
            print(" Author Name : ",data[2])
            found = True
            break
        if found == False :
            print(" Book Not Found ")
    file.close()

def return_book():
    return_id = input(" Enter Book ID : ")
    file = open("Library management System\library.txt", "r")
    found = False
    for line in file :
        data = line.strip().split(",")
        if data[0] == return_id :
            print(" Book Returned Successfully ")
            print(" Book Name : ",data)
            print(" Author Name : ",data[2])
            found = True
            break
        if found == False:
            print(" Book Not Found ")
    file.close()

def total_books():
    file = open("Library Management System\library.txt", "r")
    count = 0
    for line in file:
        if line.strip() != "":
            count += 1
    file.close()
    print(" Total Books ",count)

def clear_library():
    confirm = input(" Are You Sure ? (yes/no) ")
    if confirm == "yes":
        file = open("Library Management System\library.txt", "w")
        file.close()
        print(" Library Cleared Successfully ")
    else:
        print(" Operation Cancelled ")

        
login()    
while True:
    print("\n====== Library Management System ======")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Update Book")
    print("6. Borrow Book")
    print("7. Return Book")
    print("8. Total Books")
    print("9. Clear Library")
    print("10. Exit")

    choice = input(" Enter Choice : ")
    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        delete_book()
    elif choice == "5":
        update_book()
    elif choice == "6":
        borrow_book()
    elif choice == "7":
        return_book()
    elif choice == "8":
        total_books()
    elif choice == "9":
        clear_library()
    elif choice == "10":
        print(" Exit ")
        break
    else :
        print(" Invalid Choice ")