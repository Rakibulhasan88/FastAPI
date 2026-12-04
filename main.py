from fastapi import FastAPI

app = FastAPI()

@app.get("/course")
def hasan():
    return {"FastAPI":"Learning Started From 4th December 2026."}    

@app.get("/")
def aiquest():
    return {"Django":"API"}

@app.get("/django/api")
def django():
    return {"Type":"Basic to Advance Django API Development."}