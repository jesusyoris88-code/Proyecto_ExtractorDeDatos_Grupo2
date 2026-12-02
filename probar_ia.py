import asyncio

from app.ai_service import extraer_factura

TEXTO = """Hola Juan! Gracias por tu compra en TechStore Online el 12 de noviembre de 2026.
Pedido #A-4521
2 x Audifonos Bluetooth ....... $25.00 c/u
1 x Cable USB-C ........ $4.50
Subtotal: $54.50
IVA 16%: $8.72
Total pagado: $63.22 USD
Pagado con Visa terminada en 4242"""

factura = asyncio.run(extraer_factura(TEXTO))
print(factura.model_dump_json(indent=2))