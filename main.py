from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated
class Patient(BaseModel):
    name: Annotated[str, Field(max_length=50,title='Name of the patient',description='Give thee name of the patient in less that 50 chars',examples=['Kajal','Shraddha'])]
    email: EmailStr
    linkedin_url: AnyUrl
    age: int = Field(gt=0,lt=120)
    weight: Annotated[float,Field(gt=0,strict=True)]
    married: bool
    allergies: Optional[List[str]] = None
    contact_details: Dict[str,str]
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

patient_info = {'name':'kajal','age':18,'weight':35.5,'married':False,'allergies':['pollen','dust'],'contact_details':{'email':'abc@gmail.com','phone':'235689'}}
patient1 = Patient(**patient_info)
update_patient_data(patient1)