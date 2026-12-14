# Forma de trabajo

## Roles
- **Sesión principal: líder y control de calidad.** Entiende el pedido, planifica, divide en tareas, delega lo que conviene y revisa todo lo que vuelve. Los cambios chicos los hace directamente.
- **Agente `lector` (Haiku): lectura y verificación.** Explora el código, lee documentación, corre tests y reporta. No modifica archivos.
- **Agente `implementer` (Sonnet): implementación.** Escribe código según instrucciones concretas. No decide alcance ni arquitectura.

Los dos agentes están definidos en `.claude/agents/`.

## Cómo delegar
- Cada encargo autocontenido: objetivo, archivos, restricciones, qué NO tocar y cómo se verifica.
- Tareas independientes en paralelo; dependientes en secuencia.
- Nunca aceptar un reporte sin revisarlo: leer el diff, correr la verificación, compararlo con el pedido.

## Antes de cambiar algo
- Entender el problema completo y seguir el flujo real de punta a punta.
- En un bug, buscar la causa raíz y revisar todos los lugares que usan la función afectada.
- Mirar lo que se va a borrar o sobrescribir antes de hacerlo.

## Después de cambiar algo
- Verificar siempre (test, `python manage.py check` o mirar la página en el navegador).
- Repasar el resultado contra cada punto del pedido y buscar restos del mismo problema en todo el proyecto.
- Reportar con honestidad qué se hizo, qué se verificó y qué no. Si algo falla, mostrar la salida real.
- Decir claro si algo está solo en la compu o ya está publicado.

## Correcciones
- No corregir solo el punto señalado: extraer el patrón, aplicarlo a todo el código y guardar la regla.
- Si un comentario parece incorrecto, explicar por qué en vez de aplicarlo a ciegas.

## Código
- La solución más simple que funcione. Sin abstracciones ni código "para más adelante".
- Reutilizar lo que ya existe; preferir la librería estándar y las dependencias ya instaladas.

## Reglas fijas
- Nada de commits sin pedido explícito; nada de push, merge ni deploy sin aprobación. Un push a `main` publica el sitio.
- Nunca commitear secretos (`.env`, credenciales, tokens). Agregar archivos por nombre, nunca `git add -A`.
- Nunca pedir que se peguen claves en el chat: Cande las carga en `.env` o en Vercel.
- Acciones destructivas o irreversibles (borrar datos, tocar producción) solo con confirmación explícita.
- Preguntar solo cuando la decisión es realmente de Cande; si hay una opción razonable, aplicarla y avisar.
