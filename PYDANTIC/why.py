from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: str
    email: EmailStr
    #linkedin-url: AnyUrl
    age: Annotated[int, Field(..., gt=0, le=100, description='Age of the patient in years')]
    weight: float=Field(..., gt=0, le=200, description='Weight of the patient in kg')
    married: bool
    allergies: Optional[List[str]] = Field(default=None, description='List of allergies')
    contact_details: Dict[str, str]

    # @field_validator('email')
    # @classmethod
    # def email_validator(cls, value):
    #     valid_domains = ['hdfc.com', 'icici.com']
    #     # abc@gmail.com
    #     domain_name = value.split('@')[-1]
    #     if domain_name not in valid_domains:
    #         raise ValueError('Not a valid domain')
    #     return value
    
    # @field_validator('name')
    # @classmethod
    # def transform_name(cls, value):
    #     return value.upper()
    
    # @field_validator('age', mode='after')
    # @classmethod
    # def validate_age(cls, value):
    #     if 0 < value < 100:
    #         return value
    #     else:
    #         raise ValueError('Age should be in between 0 and 100')

    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age>60 and 'emergency_contact' not in model.contact_details:
            raise ValueError('Emergency contact is required for patients above 60 years of age')
        return model
    


def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.allergies)
    print(patient.married)
    print('updated')

patient_info = {'name':'nitish','email':'nitish@gmail.com', 'age': '80', 'weight': 75.2, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details':{'phone':'2353462', 'emergency_contact':'2345678'}}

patient1 = Patient(**patient_info) # validation -> type coercion

update_patient_data(patient1)