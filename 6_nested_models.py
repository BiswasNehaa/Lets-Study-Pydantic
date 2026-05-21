from pydantic import BaseModel #must import BaseModel

class Address (BaseModel):
    city: str
    state: str
    pin : str


# The class Must Import BaseModel to be a pydantic model 
class Patient (BaseModel):   
    #define schema
    name: str
    gender: str
    age : int
    address : Address #nested model
    
addres_dict = {'city':'bengaluru', 'state':'karnataka','pin':'21456'}
address1 = Address(**addres_dict)
    
patient_dict = {'name':'ABC','gender':'m', 'age':30,'address':address1 }
Patient1 = Patient(**patient_dict)


print(Patient1)
print(Patient1.name)
print(Patient1.address.city)