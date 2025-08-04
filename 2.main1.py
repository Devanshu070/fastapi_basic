from fastapi import FastAPI, Path, HTTPException, Query
import json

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
