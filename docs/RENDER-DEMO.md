# VITALSYNC en Render · Guía para la demostración

La demostración pública usa una base nueva con datos ficticios. El Docker Compose local sigue disponible como respaldo si falla Internet o la videollamada externa. No se importa el respaldo de la base principal a un servicio público.

## Preparar los servicios

1. Crear un **Render Postgres** exclusivo para la demostración. Guardar sus credenciales en el gestor de secretos de Render. Usar su URL interna en el servicio web y la misma región para ambos.
2. Crear un **Web Service** Docker desde la rama que incluya `Dockerfile.render`. Dejar el directorio raíz del repositorio, indicar `./Dockerfile.render` como ruta del Dockerfile y usar `/api/health` como ruta de salud. La imagen sirve React y FastAPI en el mismo dominio HTTPS. Render proporciona `PORT`.
3. Preparar un servidor de medios externo. Render expone un solo puerto HTTP público por servicio. Para WebRTC, usar LiveKit Cloud o un servidor LiveKit propio con TLS, ICE y TURN. El contenedor local de LiveKit no se traslada a Render con el mismo mapa de puertos.
4. Configurar los webhooks de LiveKit en `https://TU-SERVICIO.onrender.com/api/livekit/webhook` con la misma clave de firma que usa FastAPI. Sin esos eventos la cita puede quedarse esperando y el médico no podrá finalizarla correctamente.

Referencias oficiales: [servicios web de Render](https://render.com/docs/web-services), [puertos de LiveKit](https://docs.livekit.io/transport/self-hosting/ports-firewall/), [webhooks de LiveKit](https://docs.livekit.io/intro/basics/rooms-participants-tracks/webhooks-events/).

| Variable | Configuración para la demostración |
| --- | --- |
| `DATABASE_URL` | URL interna de PostgreSQL. La aplicación acepta `postgresql://` y selecciona psycopg. |
| `ALLOWED_ORIGINS` | URL exacta HTTPS del servicio de Render, sin barra final. |
| `COOKIE_SECURE` | `true`. |
| `DEMO_MODE` | `true` para catálogo y simulación de demostración. |
| `VITALSYNC_STARTUP_SEED` | `true` solamente para inicializar la base ficticia; luego `false`. El arranque aplica migraciones Alembic. |
| `DOCTOR_CREDENTIAL_KEY` | Clave Fernet privada, estable entre despliegues y distinta de la local. |
| `LIVEKIT_ENABLED` | `true` cuando se haya configurado el proveedor. |
| `LIVEKIT_MANAGED_ROOMS` | `true` para precrear salas autorizadas y fijar su capacidad desde FastAPI. |
| `LIVEKIT_API_URL` | URL HTTPS del proveedor LiveKit. |
| `LIVEKIT_PUBLIC_URL` | URL WSS del proveedor, accesible para ambos navegadores. |
| `LIVEKIT_API_KEY` y `LIVEKIT_API_SECRET` | Credenciales privadas del proveedor, únicamente en el servidor. |
| `GOOGLE_CLIENT_ID` y `VITE_GOOGLE_CLIENT_ID` | Opcionales para la presentación. Deben coincidir; registrar el origen HTTPS en Google Cloud y reconstruir React tras cambiar el valor Vite. |

El seed crea el paciente ficticio que puede iniciar una cita instantánea y un administrador local de demostración. Prepara sus accesos en una sesión privada de operador con `python -m app.access_recovery --email CORREO --output /ruta/privada/archivo.credentials.json`. Usa el token de recuperación en el dominio HTTPS de la demostración. Para los médicos sin vincular, usa `python -m app.provision_doctors --output /ruta/privada/doctores.credentials.json`. Para una cuenta médica ya vinculada, usa la recuperación administrativa y la entrega privada documentada. Render gratuito no incluye shell; en ese caso, ejecuta el aprovisionamiento desde un entorno local autorizado que alcance la base de demostración. No publiques credenciales, URLs privadas de base de datos ni archivos de recuperación.

## Arranque y primera visita

La imagen de Render compila los módulos de Python durante la construcción. Al arrancar, `python -m app.start_render` ejecuta las migraciones y arranca Uvicorn en el mismo proceso. Solo importa y ejecuta la carga de datos ficticios si se habilita expresamente. Si una migración o la carga solicitada falla, el servidor no abre el puerto. La comprobación de salud sigue consultando PostgreSQL.

Al preparar una demo, la aplicación consulta una vez la agenda de cada médico para los próximos 21 días. Así evita 630 consultas individuales y conserva las franjas existentes. En el navegador solo se almacenan los archivos JS y CSS de Vite con identificador de contenido. El HTML y las respuestas de la API mantienen `Cache-Control: no-store`.

### Cómo se midió

Se comparó la imagen de `21f1b83` con la optimizada en Docker, con 0,5 CPU, 512 MiB y la misma base local de PostgreSQL 17 ya migrada. Se alternaron cinco arranques por versión, con la carga de datos desactivada. La mediana desde el inicio del sondeo hasta el primer `GET /api/health` correcto pasó de **5,39 s a 2,98 s**. Cada vez se verificaron también `/login`, `/api/config` y una ruta inexistente de la API.

La medición local excluye el tiempo que Render tarda en reactivar una instancia suspendida. Para distinguir ambas esperas, compara el tiempo total de la primera petición con la línea `VITALSYNC startup` de los registros. Esta indica cuánto tardan las migraciones, la carga opcional y la importación de la aplicación. Durante la reactivación se puede [ver el recorrido de 72 segundos](https://miguel-arbelaez-portfolio.onrender.com/media/vitalsync-demo.mp4).

## Ensayo antes de presentar

1. Abre la URL HTTPS en dos equipos o perfiles de navegador y comprueba que `/api/health` devuelve `ok`.
2. Accede como paciente ficticio y como médico de demostración. En el portal paciente, abre **Mis citas → Prueba una videollamada ahora**, selecciona el médico con sesión abierta y confirma. Comprueba que ambos entran, se ven y se escuchan. Finaliza desde el portal médico y revisa el historial en ambos portales y el estado en Administración.
3. En **Probar videollamada**, crea una sala privada y usa la invitación desde la segunda cuenta autorizada. Comprueba entrada sin cámara ni micrófono, activación posterior, pantalla compartida, salida, reingreso y cierre. Esta modalidad no genera citas ni pagos.
4. Reserva una cita virtual normal, entra antes de la hora con los usuarios autorizados y repite la finalización. Comprueba que los usuarios ajenos, los tokens previos y las nuevas solicitudes de acceso a una sala cerrada sean rechazados. Si usas un LiveKit autohospedado, desactiva la creación automática de salas con `room.auto_create: false`. Si usas LiveKit Cloud, valida el rechazo de tokens en ese proveedor antes de presentar.
5. Si mostrarás Google, verifica consentimiento, ingreso y cierre de sesión con una cuenta real de paciente en el dominio público. El proveedor simulado de los E2E solo verifica el flujo local.

Render gratuito puede suspender un servicio inactivo y la base gratuita tiene vencimiento. Abre la aplicación antes de la presentación y conserva Docker listo como respaldo. [Límites oficiales del plan gratuito](https://render.com/docs/free).

Para el ensayo local, inicia Docker Desktop y ejecuta `docker compose --profile video up -d --build --wait`. Abre `http://localhost:5188/login` en dos perfiles distintos para conservar ambas sesiones. Si cada computador abre su propio `localhost`, cada uno usa su propio servidor y no compartirá la misma cita.
