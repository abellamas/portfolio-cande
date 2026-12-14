# Stack: Django + Vercel + Neon

Cómo se conecta todo: el código está en **GitHub**; **Vercel** lo publica en cada push a `main`; los datos están en **Neon** (Postgres), y Django los encuentra por la variable `DATABASE_URL`.

## Local
- Entorno: `.venv` en la carpeta del proyecto (en Windows, `.venv/Scripts/python.exe`).
- Sin `DATABASE_URL` usa SQLite (`db.sqlite3`): ahí se desarrolla y se prueba. Los datos locales y los de Neon son distintos.
- **Django no lee `.env` solo.** Para correr algo contra Neon hay que cargar la variable en la terminal:
  - Bash: `export DATABASE_URL="$(grep '^DATABASE_URL=' .env | cut -d= -f2- | tr -d '"')"`; para volver a SQLite, `unset DATABASE_URL`.
  - PowerShell: `$env:DATABASE_URL = ((Select-String '^DATABASE_URL=' .env).Line -replace '^DATABASE_URL=','').Trim('"')`; para volver, `Remove-Item Env:DATABASE_URL`.
- Para probar algo riesgoso con datos reales, usar una **rama de Neon**, nunca la base de producción.

## Deploy
- Vercel detecta Django por `[tool.vercel] entrypoint` en `pyproject.toml`.
- Variables en Vercel: `SECRET_KEY`, `DEBUG=False`, `DATABASE_URL` (en el proyecto → "Environment Variables"). Vercel toma una variable nueva recién en el siguiente deploy.
- **Migraciones: aplicarlas en Neon ANTES de subir el código que las necesita** (si no, el sitio cae). Vercel no las corre solo. Revisarlas antes; nunca editar una ya aplicada.
- Antes de publicar: `python manage.py check` sin errores, `python manage.py makemigrations --check` sin cambios pendientes y la página vista en local.
- Para ver si el deploy terminó: `gh api repos/<dueño>/<repo>/commits/<sha>/status --jq .state` → `success`.
- Con un dominio propio, agregarlo a la variable `ALLOWED_HOSTS` y a `CSRF_TRUSTED_ORIGINS` en `config/settings.py`.

## Trampas ya resueltas
- **Vercel no guarda archivos subidos** (disco efímero): imágenes en `web/static/`, por URL o en un servicio externo (Vercel Blob, etc.).
- **`pip install .` no funciona** con este `pyproject.toml`: instalar las dependencias como dice el `README.md`.
- **Tareas largas o programadas:** las funciones de Vercel tienen un tiempo máximo; para eso sirve GitHub Actions.
- **Correo con Gmail:** "contraseña de aplicación" (requiere verificación en dos pasos) en una variable de entorno; `smtp.gmail.com:587` con TLS.
- **Scripts del admin en `{% block extrahead %}`** corren antes de que exista el HTML: envolverlos en `DOMContentLoaded`.
- **Formularios públicos:** campo trampa oculto y límite de envíos para frenar el spam.
