def add(contacts):
    name=input("Enter the name  :")
    number=input("Enter the Phone Number :")
    contact={"name":name,"number":number}
    contacts.append(contact)
    print("contact added")

def search(contacts):
    sc=input("Enter the search name :")
    for contact in contacts:
        if sc in contact['name'].lower():
            print(contact['name'] + ":" + contact['number'])
            found = True
    if not found:
            print("no match contact found ")

def delete(contacts):
    name=input("Enter the name to delete :")
    for contact in contacts:
        if contact['name'] == name:
            contacts.remove(contact)
            print("deleted")
        else:
            print("no contact found")

def view(contacts):  
    if not contacts:
        print("No contact available")
    else:
        for contact in contacts:
            print(contact['name'] + ":" +contact['number'])

    
     

def main(): 
    contactss=[]      
    while True:
        print("1.Add\n2.Search\n3.Delete\n4.View\n5.Exit ")

        choice=input("Choice a option  :")

        if choice =="1":
            add(contactss)
        elif choice =="2":
            search(contactss) 
        elif choice =="3":
            delete(contactss)          
        elif choice =="4":
            view(contactss)      
        elif choice =="5":
            print("tataaaaa")
            break
        else:
            print("invalid choice")

if __name__ == "__main__":
    main()
             


