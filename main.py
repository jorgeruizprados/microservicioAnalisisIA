from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from textblob import TextBlob

app = FastAPI(title="Microservicio de Análisis de Sentimiento con IA")

# 1. Configurar los permisos CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite que cualquier origen (como tu index.html) consulte la API
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos los métodos (GET, POST, etc.)
    allow_headers=["*"],  # Permite todas las cabeceras
)

class AnalisisRequest(BaseModel):
    texto: str

@app.post("/analizar")
async def analizar_sentimiento(request: AnalisisRequest):
    analisis = TextBlob(request.texto)
    polaridad = analisis.sentiment.polarity
    
    if polaridad > 0.1:
        sentimiento = "positivo"
    elif polaridad < -0.1:
        sentimiento = "negativo"
    else:
        sentimiento = "neutral"
        
    return {"sentimiento": sentimiento, "score": round(polaridad, 2)}