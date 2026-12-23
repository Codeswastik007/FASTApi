from pydantic import BaseModel

class address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str

class patient(BaseModel):
    name:str
    email:str
    address:address    #####
    age:int

address_info = {'street':'123 Main St', 'city':'New York', 'state':'NY', 'zip_code':'10001'}

address1=address(**address_info)

patient_info = {'name':'nitish','email':'nitish@gmail.com', 'address': address1, 'age': 80}

patient1= patient(**patient_info)

temp=patient1.model_dump()    ###model_dump_json(),,exclude,include,exclude-set--->mean value which is not set is excluded
print(type(temp))