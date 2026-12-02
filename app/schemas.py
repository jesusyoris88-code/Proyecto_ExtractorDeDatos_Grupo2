from pydantic import BaseModel, Field


class SolicitudExtraccion(BaseModel):
    texto: str = Field(
        ...,
        min_length=10,
        max_length=5000,
        description="Texto desordenado de una factura, recibo o correo de compra",
    )


class ItemFactura(BaseModel):
    descripcion: str
    cantidad: float | None = None
    precio_unitario: float | None = None
    subtotal: float | None = None


class Factura(BaseModel):
    comercio: str | None = None
    numero_documento: str | None = None
    fecha: str | None = Field(default=None, description="Formato AAAA-MM-DD")
    moneda: str | None = Field(default=None, description="Codigo ISO, ej: USD")
    items: list[ItemFactura] = Field(default_factory=list)
    subtotal: float | None = None
    impuestos: float | None = None
    total: float | None = None
    metodo_pago: str | None = None


class RespuestaExtraccion(BaseModel):
    exito: bool
    datos: Factura
    advertencias: list[str] = Field(default_factory=list)
    confianza: str = Field(description="alta, media o baja segun las revisiones")