from fastapi import FastAPI, Path, HTTPException, Query
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
import json
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/")
def hello():
    return {"message": "Patient Management System API"}

@app.get("/about")
def about():
    return {"message": "A fully functional Patient Management System API built with FastAPI."}

def load_data_helper():
    try:
        with open("patients.json", "r") as file:
            data = json.load(file)
            return data
    except FileNotFoundError:
        return {"error": "Data file not found."}
    except json.JSONDecodeError:
        return {"error": "Error decoding JSON data."}

@app.get("/view")
def view_patients():
    data = load_data_helper()
    return data

@app.get("/patient/{patient_id}")
def view_patient(patient_id: str = Path(..., description="The ID of the patient to view", example="P001")):
    data = load_data_helper()

    if patient_id in data:
        return {patient_id: data[patient_id]}
    raise HTTPException(status_code = 404, detail = "Patient not found.")


@app.get("/sort")
def sort_patients(sort_by: str = Query(..., description="Sort patients by height, weight or bmi"), order_by: str= Query("asc", description="Order by ascending or descending")):
    data = load_data_helper()

    if sort_by not in ["height", "weight", "bmi"]:
        raise HTTPException(status_code=400, detail="Invalid sort_by parameter. Use 'height', 'weight', or 'bmi'.")
    
    if order_by not in ["asc", "desc"]:
        raise HTTPException(status_code=400, detail="Invalid order_by parameter. Use 'asc' or 'desc'.")
    
    sort_order = True if order_by == "desc" else False

    sorted_data = sorted(data.values(), key= lambda x: x[sort_by], reverse=sort_order)
    return sorted_data


class Patient(BaseModel):

    id: Annotated[str, Field(..., description='ID of the patient', examples=['P001'])]
    name: Annotated[str, Field(..., description='Name of the patient')]
    city: Annotated[str, Field(..., description='City where the patient is living')]
    age: Annotated[int, Field(..., gt=0, lt=120, description='Age of the patient')]
    gender: Annotated[Literal['male', 'female', 'others'], Field(..., description='Gender of the patient')]
    height: Annotated[float, Field(..., gt=0, description='Height of the patient in mtrs')]
    weight: Annotated[float, Field(..., gt=0, description='Weight of the patient in kgs')]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi
    
    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return 'Underweight'
        elif self.bmi < 25:
            return 'Normal'
        elif self.bmi < 30:
            return 'Overweight'
        else:
            return 'Obese'
        

def save_data(data):
    with open('patients.json', 'w') as f:
        json.dump(data, f)

@app.post('/create')
def create_patient(patient: Patient):

    # load existing data
    data = load_data_helper()

    # check if the patient already exists
    if patient.id in data:
        raise HTTPException(status_code=400, detail='Patient already exists')

    # new patient add to the database
    data[patient.id] = patient.model_dump(exclude=['id'])

    # save into the json file
    save_data(data)

    return JSONResponse(status_code=201, content={'message':'patient created successfully'})

class Patient_update(BaseModel):

    id: Annotated[str, Field(..., description='ID of the patient', examples=['P001'])]
    name: Annotated[Optional[str], Field(None, description='Name of the patient')]
    city: Annotated[Optional[str], Field(None, description='City where the patient is living')]
    age: Annotated[Optional[int], Field(None, gt=0, lt=120, description='Age of the patient')]
    gender: Annotated[Optional[Literal['male', 'female', 'others']], Field(None, description='Gender of the patient')]
    height: Annotated[Optional[float], Field(None, gt=0, description='Height of the patient in mtrs')]
    weight: Annotated[Optional[float], Field(None, gt=0, description='Weight of the patient in kgs')]


# Method1: Update patient by manually updating the bmi and verdict
@app.put('/update')
def update_patient(patient: Patient_update):

    # load existing data
    data = load_data_helper()

    # check if the patient already exists
    if patient.id not in data:
        raise HTTPException(status_code=404, detail='Patient does not exist')

    # exclude the id and select the rest of the fields to be updated
    data_to_update = patient.model_dump(exclude_unset=True, exclude=['id'])

    for i in data_to_update:
        # update the data
        data[patient.id][i] = data_to_update[i]


    # if there is an update in height or weight, update the bmi and verdict
    if 'height' in data_to_update or 'weight' in data_to_update:
        
        bmi = round(data[patient.id]['weight'] / (data[patient.id]['height'] ** 2), 2)
        data[patient.id]['bmi'] = bmi
        if data[patient.id]['bmi'] < 18.5:
            data[patient.id]['verdict'] = 'Underweight'
        elif data[patient.id]['bmi'] < 25:
            data[patient.id]['verdict'] = 'Normal'
        elif data[patient.id]['bmi'] < 30:
            data[patient.id]['verdict'] = 'Overweight'
        else:
            data[patient.id]['verdict'] = 'Obese'

    # save into the json file
    save_data(data)


    return JSONResponse(status_code=200, content={'message':'patient updated successfully'})




class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None, gt=0)]
    gender: Annotated[Optional[Literal['male', 'female']], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None, gt=0)]
    weight: Annotated[Optional[float], Field(default=None, gt=0)]

# Method2: Update patient using patient ID in the path as well as using pydantic model to update bmi and verdict
@app.put('/edit/{patient_id}')
def update_patient(patient_id: str, patient_update: PatientUpdate):

    data = load_data_helper()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient not found')
    
    existing_patient_info = data[patient_id]

    updated_patient_info = patient_update.model_dump(exclude_unset=True)

    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value

    #existing_patient_info -> pydantic object -> updated bmi + verdict
    existing_patient_info['id'] = patient_id
    patient_pydandic_obj = Patient(**existing_patient_info)
    #-> pydantic object -> dict
    existing_patient_info = patient_pydandic_obj.model_dump(exclude='id')

    # add this dict to data
    data[patient_id] = existing_patient_info

    # save data
    save_data(data)

    return JSONResponse(status_code=200, content={'message':'patient updated'})

@app.delete("/delete/{patient_id}")
def delete_patient(patient_id: str):
    data = load_data_helper()

    if patient_id in data:
        del data[patient_id]
        save_data(data)
        return JSONResponse(status_code=200, content={'message': 'Patient deleted successfully'})
    
    raise HTTPException(status_code=404, detail='Patient not found')