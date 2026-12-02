from fastapi import FastAPI
from fastapi import HTTPException

from app.ai_service import ErrorServicioIA, extraer_factura
from app.schemas import RespuestaExtraccion, SolicitudExtraccion

from app.validaciones import nivel_confianza, revisar_factura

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
    advertencias = revisar_factura(factura)
    confianza = nivel_confianza(len(advertencias))
    return RespuestaExtraccion(
        exito=True,
        datos=factura,
        advertencias=advertencias,
        confianza=confianza
    )