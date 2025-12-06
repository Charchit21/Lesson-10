class Employee():

    def __init__(self):
        print("Employee Added")

    def __del__(self):
        print("Deconstructor called, Employee Deleted")

obj = Employee()
del obj