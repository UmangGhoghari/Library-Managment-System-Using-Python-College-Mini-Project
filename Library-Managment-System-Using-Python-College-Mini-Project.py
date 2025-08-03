# Library Managment System -Python - Umang Ghoghari
#Instagram : @Umang.66
# instagrm2 : @thalatenightcoder

book_list  = ["Rich Dad Poor Dad", "14 Laws Of Power","Sychology Of Money","Money Laws"]
print(f"Here Is a Book List {book_list}:")

username = input("Enter Username > ")
password = int(input("Enter PIN Pass > "))

while(1):
    
    print("Operations \n 1> LOGIN\n 2> EXIT")
    operations = int(input("Select Operation > "))
    
    if(operations == 1):
        user_validate = input("Enter User Name For Login > ")
        password_validate = int(input("Enter pin For LOGIN"))
        
        if(user_validate == username and password_validate == password):
            print("You Are Successfully LOGIN")
            
            while(1):
                print("Operations \n 1> Add Book \n 2> Issue Book\n 3> Remove Book\n 4> LOGOUT" )
                operations_2 = int(input("Select Operations"))
                
                if(operations_2 == 1):
                    print("Now You Can Add a BOOK: ")
                    book_add = input("Add Book [NAME] ")
                    book_list.append(book_add)

                    print("Book Added Successfully")
                    print(book_list)
                elif(operations_2 == 2):
                    print("Now You Can Issue a BOOK :")
                    print(f"Book List is {book_list}")
                    book_issue = input("Enter a Book Name YOu Want to Issue")
                    
                    if book_issue in book_list:
                        book_list.remove(book_issue)
                        print("Book Issued Successfully")
                        print(book_list)
                        print(f"Your issued Book Is {book_issue}")
                    else:
                        print("Book Not Available")
                elif(operations_2 == 4):
                    break
                    
            
        else:
            print("Pin OR USer Name Is Wrong Try again ")
    else:
        print("You Are Successfully Leave a Library :)")
        break
    

