from fastapi import FastAPI
from fastapi import HTTPException

from app.ai_service import ErrorServicioIA, extraer_factura
from app.schemas import RespuestaExtraccion, SolicitudExtraccion

app = FastAPI(
    title="Extractor de datos de facturas/recibos",
    description="Convierte texto desordenados en datos estructurados usando AI",
    version="1.0.0",
)


@app.get("/health")
def estado_servidor():
    return {"status": "funcionando", "framework": "FastAPI"}


@app.post("/extraer", response_model=RespuestaExtraccion)
async def extraer(solicitud: SolicitudExtraccion):
    try:
        factura = await extraer_factura(solicitud.texto)
    except ErrorServicioIA as e:
        raise HTTPException(status_code=e.status_code, detail=str(e))
    return RespuestaExtraccion(exito=True, datos=factura)