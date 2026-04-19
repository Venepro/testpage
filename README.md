# ProgresoVenezuela.com

Versión reorganizada para despliegue web.

## Cómo ejecutar localmente

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Estructura

- `app.py`: página principal
- `pages/`: secciones del portal
- `config.py`: branding, afiliados, tasas y variables principales
- `components.py`: layout compartido, sidebar, footer y utilidades
- `data/`: archivos JSON locales

## Variables opcionales de entorno

Puedes personalizar correo, teléfono, WhatsApp, afiliados y tasas con variables `PV_*`.

## Dominio propio

Puedes apuntar `progresovenezuela.com` a tu servidor o plataforma de despliegue y usar proxy inverso/SSL.

## Nota sobre listados de inmuebles

Actualmente los listados se guardan en `data/listings.json`. En un servidor propio funciona bien.
Para producción con mucho tráfico, conviene migrarlo a una base de datos.
