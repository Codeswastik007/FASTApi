from pydantic import BaseModel, EmailStr, AnyUrl, Field, computed_field, field_validator, model_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: str
    email: EmailStr
    #linkedin-url: AnyUrl
    age: Annotated[int, Field(..., gt=0, le=100, description='Age of the patient in years')]

    weight: float=Field(..., gt=0, le=200, description='Weight of the patient in kg')
    height: float

    married: bool
    allergies: Optional[List[str]] = Field(default=None, description='List of allergies')
    contact_details: Dict[str, str]


    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight / (self.height ** 2)


def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.allergies)
    print(patient.married)
    print('BMI:', patient.bmi)
    print('updated')

patient_info = {'name':'nitish','email':'nitish@gmail.com', 'age': '80', 'weight': 75.2, 'height': 1.75, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details':{'phone':'2353462', 'emergency_contact':'2345678'}}

patient1 = Patient(**patient_info) # validation -> type coercion

update_patient_data(patient1)