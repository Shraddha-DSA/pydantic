from pydantic import BaseModel,EmailStr,model_validator
from typing import List,Dict,Optional,Annotated
class Patient(BaseModel):
    name: str
    age: int
    weight: float
    married: bool
    allergies: List[str]
    email: EmailStr
    contact_details: Dict[str,str]

    @model_validator(mode='after')
    def validate_emergency_contact(cls,model):
        if model.age >60 and 'emergency' not in model.contact_details:
            raise ValueError('Patients older than 60 must have an emergency contact')
        return model
    
def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print('inserted')
def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print('updated')

patient_info = {'name':'kajal','age':90,'weight':35.5,'married':False,'allergies':['pollen','dust'],'email':'kajal@hdfc.com','contact_details':{'phone':'234567','emergency':'456790'}}
patient1 = Patient(**patient_info)
update_patient_data(patient1)