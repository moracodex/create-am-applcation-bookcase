import os
import time
contact_mangament = {}
def start_contact():
  while True:
    print("Contact Managment\n")
    print("1- Add a contact ")
    print("2- View contact ")
    print("3- Edit a contact")
    print("4- Exit\n")

    choese_user = input("Please choese a number from 1_4):  ")
    # add contact
    if choese_user ==  '1':
        
        id_contact = input("Enter the contact ID: ")
        name_contact = input("Please type a name: ")
        while True:
            phone_contact = input("Please type a phone ")
            if phone_contact.isdigit():
                 break
            else:
                print("\nthis not a number \n")
        
        contact_mangament[id_contact] = {'name': name_contact,
                                        'phone': phone_contact,
                                        }
        print(f"\n\n{name_contact} was add successfally...\n\n")
     # view contact   
    elif choese_user == '2':
        os.system('clear')
        print(contact_mangament , "\n")
    # edit contact
    elif choese_user == '3':
          new_id =  input("Please enter an ID edit: ")
          if 'ID' in contact_mangament and  new_id == contact_mangament['ID'] :
               name = input("Please enter a new name: ")
               os.system('clear')
               number = input("Enter  a new number phone: ")
               os.system('clear')
               contact_mangament['name'] = name
               contact_mangament['phone'] = number
               os.system('clear')
               print("successefally!..")

          else:
             print("\nError: This ID does not exist!\n")
    # exiting
    elif choese_user == '4':
       print("\n\nExiting the program...")
       time.sleep(1)
       break
    # Invaled
    else:
      print("Please Enter number from 1:4 ")

      
start_contact()
