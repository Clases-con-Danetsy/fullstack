from fastapi import FastAPI
import subprocess

app = FastAPI()

def ejecutar_script():
    # Ejecutar tu lógica que antes estaba en main.py
    # Si es solo una función, mejor importarla
    resultado = "Hola pinchi mundo desde FastAPI!"
    return resultado

@app.get("/run")
def run_script():
    return {"output": ejecutar_script()}
