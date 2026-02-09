from fastapi import FastAPI,UploadFile,File
import shutil

from app.extractor.field_extractor import extract_fields
from app.validator.validator import check_missing
from app.routing.routing_engine import route

app=FastAPI()

@app.post("/process_claim/")
async def process_claim(file:UploadFile=File(...)):

    path=f"data/{file.filename}"
    with open(path,"wb") as buffer:
        shutil.copyfileobj(file.file,buffer)

    fields=extract_fields(path)
    missing=check_missing(fields)
    r,reason=route(fields,missing)

    return {
        "extractedFields":fields,
        "missingFields":missing,
        "recommendedRoute":r,
        "reasoning":reason
    }
