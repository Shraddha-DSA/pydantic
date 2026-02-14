from pydantic import BaseModel,EmailStr,computed_field
from typing import List,Dict
class Patient(BaseModel):
    name: str
    age: int
    weight: float
    height: float
    married: bool
    allergies: List[str]
    email: EmailStr
    contact_details: Dict[str,str]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi
    
    
def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print('inserted')
def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.bmi)
    print('updated')

patient_info = {'name':'kajal','age':90,'weight':35.5,'height':1.72,'married':False,'allergies':['pollen','dust'],'email':'kajal@hdfc.com','contact_details':{'phone':'234567'}}
patient1 = Patient(**patient_info)
update_patient_data(patient1)