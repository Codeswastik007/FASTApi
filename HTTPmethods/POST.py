# A REQUEST BODY IS PORTION OF AN HTTP RRQUEST THAT CONTAINS DATA SENT TO THE SERVER. IT IS USUALLY USED WITH POST, PUT, PATCH, AND DELETE REQUESTS .
# THE REQUEST BODY CAN CONTAIN VARIOUS TYPES OF DATA, SUCH AS JSON, XML, FORM DATA, OR BINARY DATA.

from fastapi import FastAPI,Path, Query, HTTPException
from fastapi.responses import JSONResponse
from typing import Annotated, Literal
from pydantic import BaseModel, Field, computed_field
import json

app=FastAPI()

class Patient(BaseModel):
    id: Annotated[str, Field(..., description="The ID of the patient", examples=["P001"])]
    name: Annotated[str, Field(..., description="The name of the patient", examples=["John Doe"])]
    city: Annotated[str, Field(..., description="The city of the patient", examples=["New York"])]
    age: Annotated[int, Field(..., description="The age of the patient", examples=[30])]
    gender: Annotated[Literal['male', 'female', 'other'], Field(..., description="The gender of the patient", examples=["male"])]
    height: Annotated[float, Field(..., description="The height of the patient", examples=[175.5])]
    weight: Annotated[float, Field(..., description="The weight of the patient", examples=[70.0])]

    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2))

    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi<18.5:
             return 'Underweight'
        elif self.bmi <25:
             return 'Normal'
        elif self.bmi <30:
            return 'Normal'
        else:
            return 'Obese'
         


def load_data():
    with open('patients.json','r') as f:
        data = json.load(f)
        return data

    
# @app.get("/")
# def hello():
#     return {"message":             
#             "Patient management system api"} 

# @app.get('/about')
# def about():
#     return {"message": "A Api to manage patient information."}

# @app.get('/view')
# def view():
#     data = load_data()
#     return data

# @app.get('/patient/{patient_id}')
# def view_patient(patient_id: str=Path(..., description="The ID of the patient to retrieve",example="P001")):
#     data = load_data()
#     if patient_id in data:
#         return data[patient_id]
#     return {"message": "Patient not found."}


# @app.get('/sort')
# def sort_Patients(sort_by: str=Query(..., description="The field to sort patients by"),order: str=Query("asc", description="The order of sorting, either 'asc' or 'desc'")):
#     valid_sort_fields = ['height', 'weight']
#     if sort_by not in valid_sort_fields:
#           raise HTTPException(status_code=400, detail=f"Invalid sort field. Valid options are: {', '.join(valid_sort_fields)}")

#     if order not in ['asc', 'desc']:
#           raise HTTPException(status_code=400, detail="Invalid order. Valid options are: 'asc' or 'desc'")

#     data = load_data()

#     sort_order=True if order == 'desc' else False

#     sorted_data = sorted(data.items(), key=lambda x: x[1][sort_by], reverse=(order == 'desc'))

#     return sorted_data






def save_data(data):
    with open('patients.json','w') as f:
        json.dump(data,f)

@app.post('/create')
def create_patient(patient:Patient):

    data=load_data()

    if patient.id in data:
        raise HTTPException(status_code=400, detail='Patient already exists')

    # Convert to dictionary
    data[patient.id] = patient.model_dump(exclude=['id'])

    # Save in JSON file
    save_data(data)

    return JSONResponse(status_code=201, content={'message': 'Patient created successfully'})
    
