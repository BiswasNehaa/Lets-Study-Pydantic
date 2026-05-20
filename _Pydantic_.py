from pydantic import BaseModel
from typing import List, Dict

class Patient (BaseModel):
    
    #define schema
    name: str
    age: int
    weight : float
    married : bool
    allergies: List[str]
    contact_details : Dict[str,str]
    
 
def insert_patient_data(patient :Patient):
    print(patient.name)
    print(patient.age)
    print('inserted into DB')
    
def update_patient_data(patient :Patient):
    print(patient.name)
    print(patient.age)
    print('updated')
    
patient_info = {'name':'ABC', 'age':30, 'weight':75.2 , 'married':True , 'allergies':{'pollen','dust'}, 'contact_details':{'ph':'165656'}}

#craate a class obj
Patient1 = Patient(**patient_info)


#func call
insert_patient_data(Patient1)
update_patient_data(Patient1)
