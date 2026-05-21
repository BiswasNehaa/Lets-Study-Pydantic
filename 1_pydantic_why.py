

def insert_patient_data(name:str,age:int):
    print(name)
    print(age)
    print('inserted into DB')

insert_patient_data('ABC','30')
insert_patient_data('ABC',30)


#---------- Modified with type validation ----------

def insert_patient_data(name:str, age : int):
    if type(name)== str and type(age)==int:
        print(name)
        print(age)
        print("inserted into DB")
    
    else:
        raise TypeError("INCORRECT datatype")
    
    
#------- Above function is correct but not scalable -----------



#----------- Same func with data validation --------------


def insert_patient_data(name:str, age : int):
    if type(name)== str and type(age)==int:
        if age < 0 :
            raise ValueError("age cant be negative")
        else:
            print(name)
            print(age)
            print("inserted into DB")
    
    else:
        raise TypeError("INCORRECT datatype")
    
#------ Again this is not scalable for many data--------------



"""
Note:
So Pydantic solve these exact problems..

How:
Check Pydantic.png

"""



#------- Now Lets do it using Pydantic---------


from pydantic import BaseModel #must import BaseModel


# The class Must Import BaseModel to be a pydantic model 
class Patient (BaseModel):  
    
    #define schema
    name: str
    age : int

def insert_patient_data(patient :Patient):
    print(patient.name)
    print(patient.age)
    print('inserted into DB')
    
def update_patient_data(patient :Patient):
    print(patient.name)
    print(patient.age)
    print('updated')
    
patient_info = {'name':'ABC', 'age':30}

#craate a class obj
Patient1 = Patient(**patient_info)


#func call
insert_patient_data(Patient1)
update_patient_data(Patient1)
