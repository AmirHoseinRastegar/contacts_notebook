class Contact_NoteBook:
    '''
    A class for adding, showing, deleting and editing contacts
    '''
    def __init__(self):
        self.contacts: dict ={}
        
    def add_contact(self, name: str ,phone: str , email: str , address: str):
        '''
        function for adding a contact with its information to the notebook
        '''
        
        if name not in self.contacts:
            self.contacts[name]= {'phone': phone , 'email': email, 'address': address}
            
            print('Contact added successfully')
            
        else:
            print('contact already exists')    
            
    def show_contacts(self):
        
        for name , information in self.contacts.items():
            print('name: ', name)
            print('phone Number: ', information['phone'])
            print('address: ', information['address'])
            print('email: ', information['email'])
            print('_______________________________________')
   
    def delete_contact(self, name: str):
        """ 
        function for deleting a certain contact based on its name 
        """
        
        if name in self.contacts:
            del self.contacts[name]
            print('contact deleted')
        else:
            print('contact not found')
    
    def update_contact(self, name: str, phone : str= None, email: str=None, address: str= None):
        """ 
        edits a cetrain contact information
        """
        
        if name in self.contacts:
            if phone:
                self.contacts[name]['phone']= phone
            if email:
                self.contacts[name]['email']= email
            if address:
                self.contacts[name]['address']= address
            print('Contact Updated successfully')
            return
        print('contact not found')    
        
        
        
if __name__== "__main__":
    
    book= Contact_NoteBook()
     
    while True:
        
        print("\n--- Contact Book Application ---")
        print("1. Add contact")
        print("2. Edit contact")
        print("3. View contacts")
        print("4. Delete contact")
        print("5. Quit")
        user_choice= input('\nPlease Enter one option: ')
        
        if user_choice == '1':
            name = input("\nEnter Contact name: ")
            phone = input("Enter Contact phone: ")
            email = input("Enter Contact email: ")
            address = input("Enter Contact address: ")
            book.add_contact(name, phone, email, address)

        elif user_choice == '2':
            name = input("\nEnter name of the contact to edit: ")
            phone = input("Enter new/updated phone number or press Enter to keep unchanged: ")
            email = input("Enter new/updated email or press Enter to keep unchanged: ")
            address = input("Enter new/updated address or press Enter to keep unchanged: ")
            book.edit_contact(name, phone or None, email or None, address or None)

        elif user_choice == '3':
            print("\nList of Contacts:")
            book.show_contacts()

        elif user_choice == '4':
            name = input("\nEnter name of contact to delete: ")
            book.delete_contact(name)

        elif user_choice == '5':
            print("\nThank You for using Contact Book Application. Goodbye!")
            break

        else:
            print("\nInvalid choice! Please try again.")