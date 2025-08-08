from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "MindbitsAI backend is working!"}

@app.post("/upload-pdf/")
async def upload_pdf(file: UploadFile = File(...)):
    # For now, just return the filename
    return {"filename": file.filename}
