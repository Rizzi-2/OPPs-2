class Employee:

    def __init__(self):
        print('Employee created')

    def __def__(self):
        print('Destructor called')

def Create_obj():
    print("Making Object...")
    obj = Employee()
    print("function end...")
    return obj

print("Calling Create obj() function.....")
shamsu = Create_obj()
print("Program End....")
del shamsu
print(shamsu)