from pydantic import BaseModel , EmailStr , computed_field
#Field used for custom data validation

from typing import List, Dict 
#using Feild and annodation we attach metadata 

class Patient (BaseModel):
    
    #define schema
    name: str
    age: int 
    weight : float 
    height: float
    email: EmailStr
    married : bool = False  # default value 
    allergies:List[str]
    contact_details : Dict[str,str]
    
    @computed_field
    @property
    def calc_BMI(self) -> float:
        bmi= self.weight / (self.height**2)
        return bmi  
    
 
def insert_patient_data(patient :Patient):
    print(patient.name)
    print(patient.age)
    print('bmi',patient.calc_BMI)
    print('inserted into DB')
    
def update_patient_data(patient :Patient):
    print(patient.name)
    print(patient.age)
    print('updated')
    
patient_info = {'name':'ABC', 'age':30, 'weight':75.2 ,'height':172,'email':'abc@gmail.com', 'married':True , 'allergies':{'pollen','dust'}, 'contact_details':{'ph':'165656'}}

#craate a class obj
Patient1 = Patient(**patient_info)


#func call
insert_patient_data(Patient1)
update_patient_data(Patient1)
