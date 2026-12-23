from fastapi import FastAPI, HTTPException, Path, Query
import json
app=FastAPI()

def load_data():
    with open('patients.json','r') as f:
        data = json.load(f)

    return data

@app.get("/")
def hello():
    return {"message":             
            "Patient management system api"} 

@app.get('/about')
def about():
    return {"message": "A Api to manage patient information."}

@app.get('/view')
def view():
    data = load_data()
    return data

@app.get('/patient/{patient_id}')
def view_patient(patient_id: str=Path(..., description="The ID of the patient to retrieve",example="P001")):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    return {"message": "Patient not found."}


@app.get('/sort')
def sort_Patients(sort_by: str=Query(..., description="The field to sort patients by"),order: str=Query("asc", description="The order of sorting, either 'asc' or 'desc'")):
    valid_sort_fields = ['height', 'weight']
    if sort_by not in valid_sort_fields:
          raise HTTPException(status_code=400, detail=f"Invalid sort field. Valid options are: {', '.join(valid_sort_fields)}")

    if order not in ['asc', 'desc']:
          raise HTTPException(status_code=400, detail="Invalid order. Valid options are: 'asc' or 'desc'")

    data = load_data()

    sort_order=True if order == 'desc' else False

    sorted_data = sorted(data.items(), key=lambda x: x[1][sort_by], reverse=(order == 'desc'))

    return sorted_data
