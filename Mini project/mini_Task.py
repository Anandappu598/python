'''Mini HRM (Human Resource Manager)
Features (Menu):

Add Employee (ID, Name, Dept, Salary)

View Employees (all / by department)

Update Employee Salary

Remove Employee

Calculate Payroll (total salary cost)

Save/Load data (CSV/JSON file)

Exit

Extras:

Use *args for flexible employee search filters.

Use set for storing unique departments.'''

import json
class Employee:

    emp_details = {
        1 : {'name' : 'anand','dept' : 'frontend_dev','salary' : 45000},
        2 : {'name' : 'shekar','dept': 'backend_dev','salary' : 45000},
        3 : {'name' : 'rahul', 'dept': 'flutter', 'salary' : 45000},
        4 : {'name' : 'piyush','dept' : 'frontend','salary' : 45000}
    }

    def add_emp(self,emo_details):
        self.emp_details.update(emo_details)
        print('added sucessfully')

    def view_emp(self,dept_name):
        if dept_name == '0':
            for emp_id,emp_info in self.emp_details.items():
                print(f'emp id : {emp_id}')
                print(f'{emp_info.items()}')
                # for emp_key,emp_value in emp_info.items():
                #     print(f'{emp_key} : {emp_value}')


        else:
            for emp_id,emp_info in self.emp_details.items():
                if emp_info['dept'] == dept_name:
                    print(f'{emp_id} : ',self.emp_details[emp_id])
    
    def update_salary(self,emp_id,emp_key,salary_amt):
        if emp_id in self.emp_details:
            self.emp_details[emp_id][emp_key] = salary_amt
            print(f'salary updated {emp_id} : ',self.emp_details[emp_id])

        else:
            print('emp salary key not found ')

    def remove_emp(self,emp_id):
        if emp_id in self.emp_details:
            print(f'sucessfully deleted {emp_id} : ',self.emp_details[emp_id])
            self.emp_details.pop(emp_id)
            
        else:
            print('empid not found')

    def calculate_payroll(self):
        totalpay = 0
        for emp_info in self.emp_details.values():
            totalpay += emp_info['salary']
        print('total payroll : ',totalpay)

    def save_the_file(self):
        with open('empdetails.json','w') as f:
            json.dump(self.emp_details,f)

    def exit(self):
        exit()

    def menu(self):
            while True:
                print('\n1. Add Employee (ID, Name, Dept, Salary)')
                print('2. View Employees (all / by department)')
                print('3. Update Employee Salary')
                print('4. Remove Employee')
                print('5. Calculate Payroll (total salary cost)')
                print('6. Save/Load data (CSV/JSON file)')
                print('7. Exit')

                choice = int(input('enter your choice : '))

                if choice == 1:
                    self.add_emp({5 : {'name' : 'jayanth','dept' : 'backend','salary' : 45000}})
                elif choice == 2:
                    dept_name = input('enter 0 to view all emp or enter emp dept name to view the department wise : ')
                    self.view_emp(dept_name)
                elif choice == 3:
                    empid = int(input('enter the emp id to update : '))
                    empkey = input('enter the key to update : ')
                    salary_amt = int(input('enter the salary amt to update : '))
                    self.update_salary(empid,empkey,salary_amt)
                elif choice == 4:
                    empid_to_remove = int(input('enter the emp id to remove the emp : '))
                    self.remove_emp(empid_to_remove)
                elif choice == 5:
                    self.calculate_payroll()
                elif choice == 6:
                    self.save_the_file()
                elif choice == 7:
                    self.exit()
                else:
                    print('enter the valid choice ')


e = Employee()
e.menu()


