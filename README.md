# VITALSYNC

> **Estado:** Proyecto académico completado y disponible en Render
>
> **Versión:** `v1.2.0`
>
> **Tecnologías:** React · TypeScript · FastAPI · PostgreSQL · Docker · LiveKit

### Plataforma web de gestión de citas y videoconsultas

**Réplica académica de una plataforma existente, con mejoras funcionales desarrolladas para un proyecto universitario.**

**React · TypeScript · FastAPI · PostgreSQL · Docker · LiveKit**

[**Abrir la demo en Render**](https://vitalsync-demo.onrender.com/) · [**Ver las rutas públicas**](#demo-en-render) · [**Ejecutar el proyecto**](#ejecución-local) · [**Consultar las pruebas**](#pruebas-y-validación) · [**Versión 1.2.0**](https://github.com/MiguelArbelaez0/VITALSYNC-FULLSTACK/releases/tag/v1.2.0)

![Interfaz de videoconsulta de VITALSYNC en un entorno de prueba](docs/screenshots/livekit-room-desktop.png)

> **Contexto académico:** VITALSYNC se desarrolló en el marco de una actividad de **Ingeniería de Sistemas de la Fundación Universitaria CEIPA (2026)**. La universidad propuso analizar una plataforma llamada VitalSync, que ya existía, **reproducir sus procesos principales en una implementación independiente y aportar mejoras** para sustentarlas al cierre del semestre. Este repositorio es la **solución realizada para la actividad**, no el producto oficial ni una iniciativa vinculada a la empresa original.

## El reto y nuestra solución

La actividad consistió en llevar el **análisis y diseño de sistemas** a una aplicación ejecutable que demostrara cómo interactúan pacientes, profesionales de salud y personal administrativo.

Construimos una aplicación integral con una **interfaz compartida de autenticación**, tres portales conectados a una misma base de datos, reglas de reserva y pagos simulados. Como mejoras, añadimos aprobación de cuentas médicas, videoconsultas mediante WebRTC y una sala privada para probar la comunicación **sin crear citas ni realizar pagos**.

Este proyecto demuestra especialmente el trabajo con **reglas de negocio, autorización por usuario y recurso, transacciones, interfaces conectadas a una API, pruebas automatizadas y despliegues reproducibles**.

## Caso de estudio y recorrido de la demo

**Reto.** En un proyecto de Ingeniería de Sistemas en CEIPA, el equipo reprodujo procesos de citas y videoconsultas para pacientes, médicos y personal administrativo.

[Ver la demo breve (1 min 12 s, MP4)](https://raw.githubusercontent.com/MiguelArbelaez0/VITALSYNC-FULLSTACK/develop/docs/demo/vitalsync-demo.mp4) · [Abrir la demo interactiva](https://vitalsync-demo.onrender.com/)

El video recorre el flujo con capturas de la aplicación y datos ficticios. También puedes seguir la guía escrita de esta sección.

**Mi contribución.** En las videoconsultas programadas, la sala solo se habilitaba cinco minutos antes. Ajusté la regla de ingreso para que el paciente titular y el médico asignado puedan entrar antes de la hora. La API conserva la verificación de acceso a la cita y el bloqueo de consultas cerradas o vencidas. En React ajusté la interfaz para mostrar una sola vez el motivo devuelto por la API. [PR #3](https://github.com/MiguelArbelaez0/VITALSYNC-FULLSTACK/pull/3).

**Verificación.** El PR registra cinco pruebas de LiveKit y la compilación de React. El cambio incluye una prueba de regresión que permite el ingreso anticipado de ambos participantes autorizados y rechaza el ingreso tras el vencimiento. La entrega v1.2.0 verificó el acceso del paciente con Google y el flujo de videoconsulta hasta la finalización en la demo de Render. [Cambios y pruebas del PR #3](https://github.com/MiguelArbelaez0/VITALSYNC-FULLSTACK/pull/3/files) · [Entrega v1.2.0](https://github.com/MiguelArbelaez0/VITALSYNC-FULLSTACK/pull/6).

**Arranque de la API.** En el [PR #7](https://github.com/MiguelArbelaez0/VITALSYNC-FULLSTACK/pull/7) unifiqué las migraciones y el inicio del servidor en un solo proceso. La mediana hasta la primera respuesta correcta de `/api/health` pasó de **5,39 s a 2,98 s**. Comparé cinco arranques por versión en Docker local, con 0,5 CPU, 512 MiB y la misma base de datos ya migrada. La medición excluye la reactivación de Render y la carga del navegador. [Método de medición](docs/RENDER-DEMO.md) · [Pruebas automatizadas](https://github.com/MiguelArbelaez0/VITALSYNC-FULLSTACK/actions/runs/48676656685).

### Cómo probar la demo

1. Abre la [portada](https://vitalsync-demo.onrender.com/) y crea una cuenta de paciente con datos ficticios y una contraseña exclusiva para la prueba.
2. En **Buscar médicos**, filtra por especialidad y elige **Ver perfil y disponibilidad** para consultar los horarios. No hace falta reservar una cita.
3. La videollamada instantánea requiere una cuenta de demostración autorizada. Puedes ver el recorrido en el video y consultar la [captura de la consulta finalizada](docs/screenshots/livekit-finished-desktop.png).

[Ver más capturas](#recorrido-visual) · [Consultar OpenAPI](https://vitalsync-demo.onrender.com/docs)

## Demo en Render

React y FastAPI comparten un dominio HTTPS. El despliegue usa PostgreSQL independiente y LiveKit Cloud. Usa únicamente datos ficticios en esta demo. Si el servicio gratuito lleva un tiempo inactivo, la primera carga puede tardar.

| Ruta pública | Uso |
| --- | --- |
| [/login](https://vitalsync-demo.onrender.com/login) | Acceso con correo y contraseña. Google está disponible para pacientes |
| [/auth](https://vitalsync-demo.onrender.com/auth) | Registro de pacientes e inicio de sesión |
| [/portal](https://vitalsync-demo.onrender.com/portal) | Portal y citas del paciente |
| [/doctor](https://vitalsync-demo.onrender.com/doctor) | Agenda y videoconsultas del médico |
| [/admin](https://vitalsync-demo.onrender.com/admin) | Portal de administración |
| [/docs](https://vitalsync-demo.onrender.com/docs) | Documentación interactiva de FastAPI |
| [/openapi.json](https://vitalsync-demo.onrender.com/openapi.json) | Contrato OpenAPI del servicio desplegado |
| [/api/health](https://vitalsync-demo.onrender.com/api/health) | Salud de la API y conectividad con PostgreSQL |

Los portales redirigen al inicio de sesión si hace falta autenticación. Los permisos también se verifican en FastAPI.

### Registro con Google

1. En [Iniciar sesión](https://vitalsync-demo.onrender.com/login), selecciona **Continuar con Google** y elige tu cuenta.
2. Para una cuenta nueva, completa el formulario de paciente con datos ficticios de la demo compatibles con la validación de cédula colombiana y teléfono. Lee y acepta el aviso de privacidad para crear el perfil.
3. Si ya tienes un perfil de paciente, entra con contraseña y vincula Google desde **Mi perfil → Acceso con Google** para conservar tus citas y tu historial.

El cliente Google admite audiencia externa y utiliza Google Identity Services para identidad básica. El flujo verifica el token de Google y admite perfiles de paciente distintos. Las cuentas médicas y administrativas utilizan su acceso asignado. Consulta los requisitos de Google para [audiencia y modo de prueba](https://support.google.com/cloud/answer/15549945) y la [guía de despliegue](docs/RENDER-DEMO.md).

### Cita instantánea de principio a fin

Con el paciente ficticio autorizado, abre **Mis citas → Prueba una videollamada ahora**, selecciona al médico de demostración y pulsa **Confirmar y entrar**. En otra sesión, abre la misma cita en **Mi agenda** desde el portal médico. Entra a la sala desde ambos perfiles y finaliza desde el médico. La consulta sale de **Próximas** y queda en **Historial · Finalizadas** del paciente y **Realizadas e incidencias** del médico. La consulta académica no realiza cobros.

| Método y ruta de API | Función |
| --- | --- |
| `POST /api/auth/google/challenge` y `POST /api/auth/google/exchange` | Iniciar y verificar el acceso con Google |
| `POST /api/auth/google/register` | Completar un registro nuevo de paciente |
| `GET /api/demo/livekit/doctors` y `POST /api/demo/livekit-sessions` | Listar médicos de demostración y crear una cita instantánea autorizada |
| `GET /api/appointments?view=completed` | Historial de finalizadas del paciente |
| `GET /api/doctor/appointments?view=history` | Historial de la agenda médica |
| `POST /api/doctor/appointments/{appointment_id}/livekit-finalize` | Finalizar la consulta desde el médico |

La validación en Render cubrió acceso real con Google para una cuenta vinculada, creación de la cita, agenda médica, audio y video sintéticos, finalización y persistencia en ambos historiales. Las pruebas automatizadas de registro nuevo usan identidades firmadas por un proveedor de pruebas.

## Funcionalidades

| Módulo | Qué permite hacer |
| --- | --- |
| **Pacientes** | Registrarse, iniciar sesión con correo o Google, consultar médicos, elegir planes, reservar citas presenciales o virtuales y revisar su historial |
| **Médicos** | Solicitar registro profesional, recibir una cuenta institucional tras aprobación, gestionar la agenda y consultar únicamente las historias clínicas ficticias autorizadas |
| **Administración** | Aprobar médicos, gestionar usuarios, horarios, planes, citas, pagos y devoluciones simuladas, y consultar registros de auditoría |
| **Videoconsultas** | Conectar paciente y médico mediante LiveKit, con cámara y micrófono opcionales, selección de dispositivos, pantalla compartida, reconexión y finalización controlada |
| **Simulación** | Probar una sala individual o compartida por invitación, sin cita, plan ni copago |

**Acceso según el rol:** una sola pantalla de inicio de sesión dirige al paciente a `/portal`, al médico a `/doctor` y al administrador a `/admin`. Google está disponible **solo para pacientes**. Las solicitudes de registro médico requieren aprobación antes de conceder acceso profesional.

## Recorrido visual

Las imágenes corresponden a **capturas reales de la aplicación durante las pruebas**, con información de demostración.

| Portal del paciente | Portal del médico | Portal administrativo |
| :---: | :---: | :---: |
| [![Panel del paciente](docs/screenshots/dashboard-desktop.png)](docs/screenshots/dashboard-desktop.png) | [![Panel médico](docs/screenshots/doctor-dashboard-desktop.png)](docs/screenshots/doctor-dashboard-desktop.png) | [![Panel administrativo](docs/screenshots/admin-dashboard-desktop.png)](docs/screenshots/admin-dashboard-desktop.png) |
| Planes, citas e historial | Agenda y atención virtual | Gestión y supervisión |

**Más capturas:** [inicio de sesión](docs/screenshots/auth-unified-desktop.png) · [registro médico](docs/screenshots/medical-registration-desktop.png) · [videoconsulta finalizada](docs/screenshots/livekit-finished-desktop.png) · [sala de simulación](docs/screenshots/simulation-desktop.png) · [pantalla compartida](docs/screenshots/simulation-shared-screen.png).

## Decisiones técnicas destacadas

- **Autorización real en el servidor:** las acciones se verifican por rol y relación con el recurso; un administrador no puede consultar historias clínicas y un médico no puede acceder a pacientes ajenos.
- **Reservas resistentes a conflictos:** validación de disponibilidad, bloqueos transaccionales, restricciones PostgreSQL contra solapamientos e idempotencia para evitar operaciones duplicadas.
- **Identidad unificada:** contraseñas protegidas mediante Argon2id, sesiones con cookies `HttpOnly` e inicio de sesión con Google limitado a pacientes. El correo `@doctor.vitalsync.demo` identifica cuentas ficticias; **no otorga privilegios por sí solo**.
- **Videollamadas integradas:** FastAPI autoriza la sala y LiveKit transporta audio y video. Salir de una llamada **no** finaliza la cita; la finalización médica actualiza el estado persistente y los historiales.
- **Pruebas reproducibles:** bases PostgreSQL aisladas para pruebas, migraciones Alembic, comprobaciones automatizadas y ejecución de integración continua en GitHub.

## Tecnologías y arquitectura

| Parte | Tecnologías |
| --- | --- |
| Interfaz | React 19, TypeScript, Vite, React Router, Tailwind CSS, TanStack Query |
| Servidor y reglas | Python 3.13, FastAPI, Pydantic, SQLAlchemy |
| Persistencia | PostgreSQL 17, Alembic |
| Autenticación | Sesiones protegidas, Argon2id, Google Identity Services |
| Videocomunicación | LiveKit, WebRTC |
| Infraestructura y pruebas | Docker Compose, pytest, Vitest, Playwright, GitHub Actions |

```mermaid
flowchart TB
    U["Paciente · Médico · Administrador"] --> W["Interfaz React"]
    W --> A["API FastAPI: permisos y reglas de negocio"]
    A --> P[("PostgreSQL: datos e historial")]
    A --> L["LiveKit: autorización de salas"]
    W <-->|"Audio y video mediante WebRTC"| L
```

La base de datos mantiene el historial administrativo y los estados de las citas. **No almacena grabaciones de audio o video ni transcripciones.** La configuración local de LiveKit no constituye, por sí sola, un despliegue para comunicaciones entre redes distintas.

## Pruebas y validación

<details>
<summary><strong>Resultados documentados de la versión 1.1.0</strong></summary>

| Comprobación | Resultado documentado |
| --- | --- |
| Pruebas del servidor con PostgreSQL aislado | **200 aprobadas** |
| Pruebas de la interfaz | **67 aprobadas** |
| Registro y acceso con Google | Dos cuentas nuevas independientes con proveedor de pruebas y acceso real en Render con cuenta vinculada |
| Compilación React y TypeScript | **Correcta** |
| Pruebas de extremo a extremo | Registro, aprobación médica, reservas, videoconsultas, reconexión, finalización y simulación |
| Simulación audiovisual | Dos sesiones con medios sintéticos; prueba de pantalla compartida |
| Persistencia | Base PostgreSQL y migraciones conservadas |

**Alcance de las pruebas:** no equivalen a una comprobación de calidad audible real, a una prueba de videollamada entre redes distintas ni a una autenticación de Google con consentimiento real. Estas verificaciones deben realizarse por separado antes de cualquier despliegue externo.

</details>

Consultar las [evidencias de validación](docs/VALIDACION.md) y las [ejecuciones de GitHub Actions](https://github.com/MiguelArbelaez0/VITALSYNC-FULLSTACK/actions).

## Ejecución local

**Requisitos:** Git, Docker Desktop con contenedores Linux y Docker Compose. El entorno documentado utiliza Windows y PowerShell.

### 1. Descargar y preparar

```powershell
git clone https://github.com/MiguelArbelaez0/VITALSYNC-FULLSTACK.git
cd VITALSYNC-FULLSTACK
Copy-Item .env.example .env
```

El despliegue utiliza el volumen protegido `vitalsync_vitalsync_data`. **Únicamente para una instalación nueva, sin datos anteriores**, crea ese volumen vacío antes de iniciar los servicios:

```powershell
docker volume create vitalsync_vitalsync_data
```

Si ya utilizabas VITALSYNC, **no reemplaces el volumen existente**: conserva sus datos y sigue la [guía de respaldo y recuperación](docs/DOCKER_UNIFICADO.md).

### 2. Preparar las credenciales locales y arrancar

```powershell
.\infrastructure\Configure-LiveKit.ps1
.\infrastructure\Configure-DoctorCredentials.ps1
docker compose -p vitalsync --profile video up -d --build --wait
docker compose -p vitalsync --profile video ps
```

La configuración local se guarda en `.env`, excluido del repositorio. **No publiques contraseñas, claves de LiveKit ni archivos de cuentas médicas.**

| Dirección | Uso |
| --- | --- |
| http://localhost:5188/login | Inicio de sesión compartido |
| http://localhost:5188/auth | Registro |
| http://localhost:5188/portal | Pacientes |
| http://localhost:5188/doctor | Médicos |
| http://localhost:5188/admin | Administración |
| http://localhost:8088/docs | Documentación interactiva de la API |

Para probar como paciente, crea **una cuenta ficticia** en el formulario. La activación de cuentas médicas requiere aprobación administrativa y entrega privada de credenciales; las contraseñas no se incluyen en este repositorio. Si deseas utilizar Google, consulta la [configuración del identificador de cliente](docs/google-auth-v1.1.md).

**Importante:** LiveKit está configurado para pruebas locales. El acceso desde otras redes requiere HTTPS, WSS y configuración ICE/TURN. El arranque de Docker no configura automáticamente esa infraestructura.

### 3. Ejecutar las pruebas

```powershell
.\infrastructure\Test-Backend.ps1
npm --prefix frontend ci
npm --prefix frontend test
npm --prefix frontend run build
.\infrastructure\test-livekit.ps1
```

Las pruebas de integración utilizan bases separadas de la base principal. No ejecutes `docker compose down -v` sobre una instalación con datos que deban conservarse.

## Material para la sustentación

- [Análisis técnico, arquitectura y reglas de negocio](docs/ARQUITECTURA.md)
- [Guía de demostración del paciente](docs/GUIA_DEMOSTRACION_PACIENTE.md)
- [Registro de pacientes y aprobación de médicos](docs/auth-registration-v1.1.md)
- [Portal médico](docs/doctor-portal.md) y [portal administrativo](docs/admin-portal.md)
- [Videollamadas y salas de simulación](docs/video-consultations-v1.1.md)
- [Instalación, respaldo y conservación de datos](docs/DOCKER_UNIFICADO.md)
- [Informe de validación](docs/VALIDACION.md)

## Evolución del proyecto

| Entrega | Avances |
| --- | --- |
| [v1.0.0](https://github.com/MiguelArbelaez0/VITALSYNC-FULLSTACK/releases/tag/v1.0.0) | Portales de paciente, médico y administrador; citas, pagos simulados e historial |
| [v1.1.0](https://github.com/MiguelArbelaez0/VITALSYNC-FULLSTACK/releases/tag/v1.1.0) | Registro e inicio de sesión unificados, acceso de pacientes con Google, LiveKit y salas de simulación sin cita |
| [v1.2.0](https://github.com/MiguelArbelaez0/VITALSYNC-FULLSTACK/releases/tag/v1.2.0) | Demo HTTPS en Render con PostgreSQL aislado y LiveKit Cloud, acceso Google y cita instantánea verificada en los dos portales |

## Alcance académico y uso responsable

**VITALSYNC es una réplica académica independiente, no el sistema original de la empresa tomada como referencia.** El nombre del caso de estudio se conserva para identificar la actividad; no implica afiliación, patrocinio ni autorización de la empresa.

Este prototipo se desarrolló para **aprender, implementar mejoras y sustentar resultados universitarios**, no para prestar atención sanitaria real. Los pacientes y las historias clínicas utilizados en demostraciones son ficticios; los pagos y devoluciones no transfieren dinero. Aunque la videollamada transmite medios en tiempo real, la aplicación no los graba. Las pruebas realizadas no equivalen a certificación clínica, legal ni de seguridad para producción.

**Resultado académico:** una implementación verificable que conecta análisis de requisitos, diseño de procesos, desarrollo integral, control de acceso, persistencia, pruebas automatizadas y presentación funcional al cierre del semestre.
