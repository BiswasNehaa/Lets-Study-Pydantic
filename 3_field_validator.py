# Feild Validator is a class method 
"""
Faild validator operates into mode: before and after
"""


from pydantic import BaseModel , EmailStr , AnyUrl , Field , field_validator
#Field used for custom data validation

from typing import List, Dict , Optional, Annotated
#using Feild and annodation we attach metadata 

class Patient (BaseModel):
    
    #define schema
    #name: str =Field(max_length=50)
    name: Annotated[str ,Field(max_length=50, title='name of the patients', 
                               description="enter name in less than 50 letters",
                               examples=['abc','dds'])]
    age: int =Field(gt=0 , lt=120)
    weight : float =Field(gt=0, strict=True)  # weighr should be greater than 0
    #strict will only take float no type conversion will take place
    email: EmailStr
    married : bool = False  # default value 
    allergies: Optional[List[str]] =None
    contact_details : Dict[str,str]
    
    @field_validator('email', mode='after') #after mode is default
    @classmethod
    def email_validator (cls, value):
        valid_domains=['hdfc.com','icici.com']
        
        #abc@gmail.com
        domain_name=value.split('@')
        
        if domain_name not in valid_domains:
            raise ValueError("not a valid domain")
        else:
            return value
        

    @field_validator
    @classmethod
    def transform_name(cls,value):
        return value.upper()
        
        
 
def insert_patient_data(patient :Patient):
    print(patient.name)
    print(patient.age)
    print('inserted into DB')
    
def update_patient_data(patient :Patient):
    print(patient.name)
    print(patient.age)
    print('updated')
    
patient_info = {'name':'ABC', 'age':30, 'weight':75.2 ,'email':'abc@gmail.com' ,'married':True , 'allergies':{'pollen','dust'}, 'contact_details':{'ph':'165656'}}

#craate a class obj
Patient1 = Patient(**patient_info)


#func call
insert_patient_data(Patient1)
update_patient_data(Patient1)
