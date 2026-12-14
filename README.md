# Portfolio · Cande

Django + Postgres (Neon), publicado en Vercel. Los proyectos se cargan desde el panel `/admin`.

La carpeta `.claude/` tiene las instrucciones, la memoria y los agentes para trabajar con Claude Code. Se sube a GitHub junto con el resto.

**Lo más fácil:** abrir una terminal en esta carpeta, escribir `claude` y pedirle "ayudame con la puesta en marcha". Los pasos son estos:

## 1. Que funcione en tu compu

Hace falta tener instalados [Python 3.12 o superior](https://www.python.org/downloads/), [Git](https://git-scm.com/downloads) y Claude Code.

En PowerShell, dentro de la carpeta del proyecto:

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install "django>=5.2,<6" "dj-database-url>=2.3" "psycopg[binary]>=3.2" "whitenoise>=6.9"
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py createsuperuser
.venv\Scripts\python manage.py runserver
```

(En Mac o Linux: `python3` para crear el entorno y `.venv/bin/python` en lugar de `.venv\Scripts\python`.)

El sitio queda en http://127.0.0.1:8000 y el panel en http://127.0.0.1:8000/admin. En la compu usa una base propia (`db.sqlite3`), separada de la del sitio publicado.

## 2. GitHub

Tener el proyecto en un repositorio de tu cuenta de GitHub (puede ser privado).

## 3. Neon (la base de datos)

1. Crear una cuenta en https://neon.com y un proyecto nuevo.
2. En el proyecto, tocar **Connect** y copiar la *connection string* (empieza con `postgresql://`).
3. Copiar `.env.example` con el nombre `.env` y pegar ahí esa dirección en `DATABASE_URL`. El archivo `.env` **nunca** se sube a GitHub ni se pega en un chat.
4. Crear las tablas y tu usuario en Neon:

```powershell
$env:DATABASE_URL = ((Select-String '^DATABASE_URL=' .env).Line -replace '^DATABASE_URL=','').Trim('"')
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py createsuperuser
Remove-Item Env:DATABASE_URL
```

La última línea hace que la terminal vuelva a usar la base local.

## 4. Vercel (la publicación)

1. Crear una cuenta en https://vercel.com entrando con GitHub.
2. **Add New → Project** e importar el repositorio.
3. Antes de publicar, cargar estas variables en **Environment Variables**:

| Variable | Valor |
|---|---|
| `SECRET_KEY` | una clave nueva, generada con el comando de abajo |
| `DEBUG` | `False` |
| `DATABASE_URL` | la misma dirección de Neon |

```powershell
.venv\Scripts\python -c "import secrets; print(secrets.token_urlsafe(50))"
```

4. Tocar **Deploy**. Desde ahí, cada push a `main` publica solo.

## Cuando cambia la base de datos

Si un cambio agrega una migración, hay que aplicarla en Neon (paso 3.4, sin `createsuperuser`) **antes** de subir el código.

## Estructura

- `config/`: configuración de Django.
- `web/`: la app (modelo `Proyecto`, página de inicio, plantillas, estilos y el diseño del admin).
- `.claude/`: instrucciones, memoria y agentes de Claude Code.
