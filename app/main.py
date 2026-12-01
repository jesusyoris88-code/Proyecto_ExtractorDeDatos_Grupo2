from fastapi import FastAPI

app = FastAPI(
    title="Extractor de datos de facturas/recibos",
    description="Convierte texto desordenados en datos estructurados usando AI",
    version="1.0.0",
)


@app.get("/health")
def estado_servidor():
    return {"status": "funcionando", "framework": "FastAPI"}
