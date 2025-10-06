'''Features (Menu):
Add new customer (Name, Email, Phone, Notes)

View all customers

Search customer by name/phone

Update customer details

Delete customer

Export/Save customers (to file)

Exit

Extras:

Use decorator to log actions (e.g., @log_action).

Store customer records in JSON file for persistence.
'''
import json
class Customer:

    Customer_details = {
    1 : {'name' :'anand','email': 'anandappu200377@gmail.com', 'phone' : '7760192746','notes' : 'CRM softare'},
    2 :  {'name' :'shekar','email': 'shekarpabbathi@gmail.com', 'phone' : '7760158746','notes' : 'CRM softare'},
    3 :  {'name' :'piyush','email': 'piyush@gmail.com', 'phone' : '789592746','notes' : 'CRM softare'}
    }
    
    def add(self,customer):
        self.Customer_details.update(customer)

    def print_details(self):
        for customer_id,customer_values in self.Customer_details.items():
            print(f'customer_id : {customer_id}')
            for key,value in customer_values.items():
                print(f'{key} : {value}')
    
    def search_customer(self,search_value):
        for customer_id,customer_values in self.Customer_details.items():
            if customer_values['name'] == search_value or customer_values['phone'] == search_value:
                print(f'yes customer is found in {customer_id} ')
                print(self.Customer_details[customer_id])
                break
        else:
            print('not found')

    def update_details(self,customer_id,k,v):
        if customer_id in self.Customer_details:
            self.Customer_details[customer_id][k] = v
        else:
            print('id not found')
        self.print_details()

    def delete_customer(self,customer_id):
        if customer_id in self.Customer_details:
            self.Customer_details.pop(customer_id)
        else:
             print('id not found')
        self.print_details()
    
    def create_file(self):
        with open('Customerdetails.json' , 'w') as f:
            json.dump(self.Customer_details,f)

    def exit(self):
        exit()

    def menu(self):
        while True:
            print('1. Add new customer (Name, Email, Phone, Notes)')
            print('2. View all customers')
            print('3. Search customer by name/phone')
            print('4. Update customer details')
            print('5. Delete customer')
            print('6. Export/Save customers (to file)')
            print('7. Exit')

            choice = int(input('enter your choice : '))

            if choice == 1:
                self.add({4 : {'name' :'rahul','email': 'rahul@gmail.com', 'phone' : '123652746','notes' : 'CRM softare'}})
                self.add({5 : {'name' :'jayanth','email': 'jaynth@gmail.com','phone' : '9632519884','notes':'crm'}})
            elif choice == 2:
                self.print_details()
            elif choice == 3:
                search = input('enter the search value : ')
                self.search_customer(search)
            elif choice == 4:
                id = int(input('enter the id to update : '))
                key = input('enter the key to update : ')
                value = input('enter the value to update : ')
                self.update_details(id,key,value)
            elif choice == 5:
                delete_id = int(input('enter the id to delete : '))
                self.delete_customer(delete_id)
            elif choice == 6:
                self.create_file()
            elif choice == 7:
                self.exit()
            else:
                print('enter the right choice')
        

c = Customer()
c.menu()
