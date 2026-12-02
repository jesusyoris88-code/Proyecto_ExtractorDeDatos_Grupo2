# Extractor de Datos de Facturas / Recibos

API construida con **FastAPI** que recibe el texto desordenado de un correo de compra o comprobante de pago y devuelve los datos limpios y estructurados (comercio, fecha, ítems, montos, método de pago). La extracción la hace un modelo de IA (**Gemini**, mediante su API compatible con el formato de OpenAI) y el resultado se valida con **Pydantic**.

## Características

- `POST /extraer`: convierte texto libre en un JSON estructurado.
- Validación de entrada y salida con Pydantic.
- Revisión de coherencia: avisa si los ítems no suman el subtotal, si subtotal + impuestos no coincide con el total, si falta un dato clave o si la fecha es inválida, y calcula un nivel de `confianza`.
- Manejo de errores: timeouts, fallos de la IA y respuestas inválidas devuelven un código HTTP claro.
- Claves protegidas en `.env`, que Git ignora.
- Empaquetado con Docker.

## Cómo funciona

1. `main.py` recibe el texto y lo valida con `schemas.py`.
2. `ai_service.py` se lo envía a la IA con un prompt que exige respuesta en JSON, y valida lo que devuelve.
3. `validaciones.py` revisa que los montos sean coherentes y calcula la `confianza`.
4. La API devuelve los datos junto con las advertencias.

## Requisitos

- Python 3.10 o superior (desarrollado con 3.12), o Docker.
- Una clave de API de Gemini (gratis en [Google AI Studio](https://aistudio.google.com/apikey)).

## Configuración

Copia la plantilla de variables de entorno:

En windows
```bash
copy .env.example .env
```
En linux
```bash
cp .env.example .env
```

Edita `.env` y completa los valores, **sin comillas**:

| Variable | Descripción |
|---|---|
| `AI_API_KEY` | Tu clave de API |
| `AI_BASE_URL` | URL base de la API compatible con OpenAI. Ej.: `https://generativelanguage.googleapis.com/v1beta/openai` |
| `AI_MODEL` | Nombre del modelo. Ej.: `gemini-3.1-flash-lite` |

El archivo `.env` está en el `.gitignore`, así que la clave nunca se sube al repositorio.

## Ejecutar en local

En windows
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
En linux

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Abre http://127.0.0.1:8000/docs para probar la API desde Swagger UI.

## Ejecutar con Docker

```bash
docker build -t api-ia-proyecto .
docker run -d --name mi-servidor-ia -p 8000:8000 --env-file .env api-ia-proyecto
```

La API queda disponible en http://127.0.0.1:8000/docs. Para detenerla:

```bash
docker stop mi-servidor-ia
docker rm mi-servidor-ia
```

## Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/health` | Comprueba que el servicio está activo |
| POST | `/extraer` | Extrae los datos estructurados de un recibo |

### Ejemplo

Ejemplo de una factura:
```bash
Gracias por tu compra en TechStore Online el 12 de noviembre de 2026. 2 x Audifonos Bluetooth $25.00 c/u. Total: $50.00 USD
```

```bash
curl -X POST http://127.0.0.1:8000/extraer \
  -H "Content-Type: application/json" \
  -d '{"texto": "Gracias por tu compra en TechStore Online el 12 de noviembre de 2026. 2 x Audifonos Bluetooth $25.00 c/u. Total: $50.00 USD"}'
```

Respuesta (ejemplo):

```json
{
  "exito": true,
  "datos": {
    "comercio": "TechStore Online",
    "numero_documento": null,
    "fecha": "2026-11-12",
    "moneda": "USD",
    "items": [
      {"descripcion": "Audifonos Bluetooth", "cantidad": 2.0, "precio_unitario": 25.0, "subtotal": 50.0}
    ],
    "subtotal": null,
    "impuestos": null,
    "total": 50.0,
    "metodo_pago": null
  },
  "advertencias": [],
  "confianza": "alta"
}
```

### Códigos de error

| Código | Causa |
|---|---|
| 422 | El texto enviado es inválido (menos de 10 o más de 5000 caracteres) |
| 500 | Faltan variables de entorno en el `.env` |
| 502 | La IA respondió con un error o con un formato inesperado |
| 504 | La IA tardó más de 30 segundos en responder |

## Estructura del proyecto

```
.
├── app/
│   ├── __init__.py
│   ├── main.py            # Rutas HTTP
│   ├── schemas.py         # Modelos de datos (Pydantic)
│   ├── ai_service.py      # Conexión con la IA
│   └── validaciones.py    # Revisiones de coherencia
├── probar_ia.py           # Prueba manual de la conexión con la IA
├── .env.example           # Plantilla de variables de entorno
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md
```

## Integrantes (grupo) proyecto de extractor de datos de facturas/recibos en texto

- jesus yoris
- xavier gonzales
- giorlena requena
- arianny pirela
- darwin mendoza
