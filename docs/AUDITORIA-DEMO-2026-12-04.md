# Auditoría para la demostración de VITALSYNC

4 de diciembre de 2026. Base auditada: `develop` en `cfc6204`. La demostración está prevista para el miércoles 9 de diciembre.

| Recorrido | Evidencia local |
| --- | --- |
| Login, registro, planes, copago, reserva, cancelación, agenda, historial, privacidad y administración | 28 pruebas Playwright aprobadas en escritorio y móvil. Las ocho exclusiones de esta ejecución corresponden a LiveKit y Google, que usan otros entornos. |
| Consulta académica instantánea | Playwright eligió un médico de demostración desde **Mis citas**, creó la cita sin cobro, conectó a paciente y médico, finalizó y comprobó el historial. |
| Consulta virtual agendada | Playwright registró al paciente, registró y aprobó al médico, entregó credenciales privadas, reservó y conectó a ambos, y verificó la finalización. |
| Simulación sin cita | Playwright probó la sala individual y compartida, invitación, reingreso, pantalla compartida y cierre sin generar una cita. |
| Google | Dos pruebas aprobaron la carga del botón oficial. El flujo de identidad de los E2E usa un proveedor controlado. |
| Frontend | 67 pruebas Vitest y compilación React aprobadas. |
| Backend | 200 pruebas aprobadas contra PostgreSQL aislado. |
| Render | Se construyó la imagen y se comprobó localmente que arranca desde una base vacía aislada, aplica Alembic, sirve los portales, responde en `/api/health` y devuelve 404 para recursos ausentes. |

Las pruebas audiovisuales transmitieron medios sintéticos mediante LiveKit en el mismo computador. El despliegue público, los dispositivos físicos, el audio audible, el consentimiento Google con una cuenta real y la prueba entre redes quedan por ensayar en el entorno de presentación.

LiveKit aprobó tres pruebas de escritorio y una de simulación en móvil. El catálogo local tenía 30 turnos publicados para el miércoles 9 de diciembre.

Se corrigió una colisión en nombres de bases temporales al iniciar pruebas en paralelo y se redujeron los puertos UDP reservados por LiveKit de pruebas para evitar el puerto ocupado en Windows. La base de trabajo conservó sus cuentas y registros. Se agregó una cuenta ficticia separada para que el recorrido de cita instantánea esté disponible en este computador. Las credenciales se guardaron fuera del repositorio.

Para preparar la URL pública y ensayarla, seguir la [guía de Render](RENDER-DEMO.md). Mantener Docker local como respaldo.
