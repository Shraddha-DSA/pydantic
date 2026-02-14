from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pin: str

class Patient(BaseModel):
    name: str
    gender: str
    age: int
    address: Address
address_dict = {'city':'Noida','state':'Uttar Pradesh','pin':'122001'}
address1 = Address(**address_dict)
patient_dict = {'name':'kajal','gender':'Female','age':18,'address':address1}
patient1 = Patient(**patient_dict)

temp = patient1.model_dump() #in dictionary
print(temp)
print(type(temp))

temp2 = patient1.model_dump_json() #in json
print(temp2)
print(type(temp2))
