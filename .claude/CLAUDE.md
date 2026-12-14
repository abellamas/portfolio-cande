# Portfolio de Cande: instrucciones para Claude

Responder siempre en español, con tildes. Este es el portfolio personal de Cande.

## Al empezar
Los archivos de abajo se cargan solos en cada sesión. **Si `preferencias.md` todavía tiene datos "a completar", preguntárselos a Cande (pocas preguntas por vez) y anotar las respuestas ahí.** Si en `estado.md` la puesta en marcha no está terminada, ofrecer seguirla desde el primer paso sin marcar.

@memory/forma_de_trabajo.md
@memory/preferencias.md
@memory/stack_vercel_neon.md
@memory/estado.md

## Resumen rápido
- Django 5.2 · app `web` (modelo `Proyecto`) · admin con estilo propio en `web/templates/admin/base_site.html`.
- Base: SQLite en local; Neon (Postgres) cuando existe la variable `DATABASE_URL`.
- Deploy: Vercel lee `[tool.vercel]` de `pyproject.toml`; estáticos con WhiteNoise.
- Puesta en marcha paso a paso: `README.md`.

## Mantener la memoria
- La memoria del proyecto vive en `.claude/memory/` y se sube a GitHub: así queda igual en cualquier computadora.
- Al terminar algo importante, actualizar `estado.md`. Cuando Cande corrige algo o marca un gusto, anotarlo en `preferencias.md`. Cuando se resuelve un problema técnico, sumarlo a `stack_vercel_neon.md`.
- Nunca escribir ahí claves, contraseñas, connection strings ni datos privados.
