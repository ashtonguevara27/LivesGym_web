# Lives Gym

Sitio web construido con Flask, Flask-Login y SQLAlchemy.

## Preparar el entorno

En Windows, crea un entorno virtual, instala requirements.txt, inicializa la base con flask --app app init-db y arranca con flask --app app run.

La base local livesgym.db se crea en el directorio del proyecto; DATABASE_URL permite cambiarla.

Configura SECRET_KEY para conservar sesiones entre reinicios. En producción define APP_ENV=production, SECRET_KEY y DATABASE_URL. FLASK_DEBUG está apagado por defecto.

Crea una cuenta administradora con flask --app app create-admin tras inicializar la base. Checkout y contacto siguen siendo demostraciones: no procesan pagos ni guardan o envían mensajes.

## Estructura

- app.py crea la aplicación y ofrece comandos de inicialización.
- config.py y extensions.py separan configuración e instancias.
- models.py y data.py separan modelos y datos del sitio.
- routes/ divide páginas públicas, autenticación y blog.
- services.py y security.py contienen utilidades y controles de acceso.
- templates/ y static/ contienen la interfaz.
