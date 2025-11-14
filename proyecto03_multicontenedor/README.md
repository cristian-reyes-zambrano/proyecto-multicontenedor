# Proyecto 03 - Aplicación Multicontenedor

Este proyecto incluye:
- Contenedor de base de datos PostgreSQL.
- API en Python (Flask) que guarda y lista resultados.
- Worker en Python que procesa resultados pendientes.
- Frontend en Node.js que permite enviar valores y ver los resultados.

## Cómo ejecutar

```bash
docker compose up --build
```

Luego:
- Frontend: http://localhost:3000
- API: http://localhost:8000
