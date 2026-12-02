"""Revisiones de coherencia sobre lo que devolvió la IA.

La IA puede equivocarse, así que no confiamos ciegamente: comparamos sus
números entre sí. Son ADVERTENCIAS, no errores, porque una factura real puede
tener envío, descuentos o propinas que expliquen una diferencia.
"""

from datetime import datetime

from app.schemas import Factura, ItemFactura

TOLERANCIA = 0.02  # diferencia máxima aceptada por redondeos
CAMPOS_CLAVE: list[str] = ["comercio", "fecha", "total"]

def fecha_valida(texto: str) -> bool:
    """True si el texto es una fecha real con formato AAAA-MM-DD."""
    try:
        datetime.strptime(texto, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def monto_item(item: ItemFactura) -> float | None:
    """Devuelve el importe de un ítem, o None si no se puede calcular."""
    if item.subtotal is not None:
        return item.subtotal
    if item.cantidad is not None and item.precio_unitario is not None:
        return round(item.cantidad * item.precio_unitario, 2)
    return None

def revisar_factura(factura: Factura) -> list[str]:
    """Devuelve una lista de advertencias (vacía si todo cuadra)."""
    advertencias: list[str] = []

    
    faltantes = [c for c in CAMPOS_CLAVE if getattr(factura, c) is None]
    if faltantes:
        advertencias.append(f"No se encontraron: {', '.join(faltantes)}.")

    if factura.fecha is not None and not fecha_valida(factura.fecha):
        advertencias.append(f"La fecha '{factura.fecha}' no tiene formato AAAA-MM-DD válido.")

    montos = [m for m in (monto_item(i) for i in factura.items) if m is not None]
    if montos and factura.subtotal is not None:
        suma_items = round(sum(montos), 2)
        if abs(suma_items - factura.subtotal) > TOLERANCIA:
            advertencias.append(
                f"La suma de los ítems ({suma_items}) no coincide con el subtotal "
                f"({factura.subtotal}). Puede deberse a descuentos u otros cargos."
            )

    if None not in (factura.subtotal, factura.impuestos, factura.total):
        esperado = round(factura.subtotal + factura.impuestos, 2)
        if abs(esperado - factura.total) > TOLERANCIA:
            advertencias.append(
                f"Subtotal + impuestos ({esperado}) no coincide con el total "
                f"({factura.total}). Puede haber envío, propina o descuentos."
            )

    return advertencias

def nivel_confianza(cantidad_advertencias: int) -> str:
    """Condicional if / elif / else: más advertencias, menos confianza."""
    if cantidad_advertencias == 0:
        return "alta"
    elif cantidad_advertencias == 1:
        return "media"
    else:
        return "baja"