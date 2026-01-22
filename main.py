from fastapi import FastAPI, HTTPException
from pydantic import BaseModel  
from Services import cash_flow_record
from Services import cash_flow_from_csv
from fastapi import UploadFile, File
from Services import cash_flow_from_excel


class CashFlowInput(BaseModel):
    income: float
    expenses: float

cashflow_history = []

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "ok"}

class ResponseModel(BaseModel):
    income: float
    expenses: float
    net_cashflow: float
    status: str

@app.post("/cashflow", response_model = ResponseModel)
def calculate_cashflow(input_data: CashFlowInput):
    income = input_data.income
    expenses = input_data.expenses

    try:
        record = cash_flow_record(income,expenses)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
    return record

@app.post("/cashflow/csv", response_model=ResponseModel)
def calculate_cashflow_from_csv(file: UploadFile = File(...)):
    file_path = f"/tmp/{file.filename}"
    with open(file_path, "wb") as buffer:
        buffer.write(file.file.read())
    record = cash_flow_from_csv(file_path)

    return record


@app.post("/cashflow/excel", response_model=ResponseModel)
def calculate_cashflow_from_excel(file: UploadFile = File(...)):
    file_path = f"/tmp/{file.filename}"
    with open(file_path, "wb") as buffer:
        buffer.write(file.file.read())
    
    record = cash_flow_from_excel(file_path)

    return record



