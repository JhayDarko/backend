# Plan de despliegue: FactNode como demo didáctica en Azure

**Proyecto:** FactNode  
**Estado:** propuesta para revisión; no se han creado recursos ni cambiado código  
**Fecha:** 2026-10-24

## Objetivo y alcance

Publicar FactNode en una dirección web para una demostración didáctica de 1–2 usuarios
simultáneos. El despliegue incluye Laravel, Angular, PostgreSQL, colas y los servicios
Python de OCR y BERT. No busca disponibilidad de producción ni operación garantizada.

El usuario confirma que dispone de US$200 en crédito Azure y algunos servicios gratuitos
por 12 meses. El crédito es temporal y no convierte el conjunto de servicios en gratuito.
No se debe cambiar la suscripción a Pay-As-You-Go ni aceptar cargos fuera del crédito sin
una autorización expresa. Antes de aprovisionar se comprobarán precios, cuotas y SKUs en la
región elegida; los presupuestos/alertas notifican, pero no son un tope duro de gasto.

## Stack actual relevante

- **API y jobs:** PHP 8.4, Laravel 13.
- **Web:** Angular 21.
- **Microservicios:** Python 3.11, FastAPI, BERT y PaddleOCR.
- **Datos:** PostgreSQL 16; Redis se usa para colas, y la caché de aplicación usa base de
  datos.
- **Integraciones:** Gemini/OpenAI, Google Fact Check Tools, Tavily y proveedores opcionales.
- **Contenedores:** ya existen Dockerfiles para OCR y BERT; no hay imagen de producción
  Laravel ni infraestructura de despliegue en el repositorio.

## Arquitectura propuesta

1. **Azure Static Web Apps** para servir el frontend Angular y proporcionar una URL web.
2. **Azure Container Apps** para la API Laravel, un worker de colas, OCR y BERT. Se
   dimensionarán CPU/memoria y réplicas tras medir las imágenes, el inicio de los modelos
   y el flujo real. BERT/PaddleOCR pueden tener tiempos de arranque y consumo elevados.
3. **Azure Database for PostgreSQL Flexible Server** para datos, cola/caché si la
   adaptación de Laravel lo permite y metadatos de batch.
4. **Azure Blob Storage** para archivos subidos, evitando depender del disco efímero del
   contenedor.
5. **Azure Container Registry**, **Key Vault** y **Log Analytics** para imágenes, secretos
   y diagnóstico. El acceso entre servicios usará identidad administrada cuando sea viable.

### Decisión propuesta para colas

Los jobs llaman explícitamente a `onConnection('redis')` en varios puntos. Se recomienda
hacer configurable esa conexión y usar la cola `database` para esta demo, evitando añadir
un servicio Redis cuyo costo y operación aumentarían el alcance. La prueba de integración
debe verificar batches, reintentos y jobs fallidos. Si esa ruta no cumple concurrencia o
latencia, se comparará el costo real de Redis antes de elegir una alternativa; no se
desplegará Redis de desarrollo públicamente.

### Frontend y autenticación

Static Web Apps y Container Apps tendrán orígenes distintos. Antes de publicar se debe
validar CORS, cookies/tokens de Sanctum, dominios stateful y el flujo Google OAuth con las
URLs definitivas. Si la autenticación no funciona de forma segura entre orígenes, se
revisará un frontend servido bajo el mismo dominio antes de continuar.

## Fases y criterios para avanzar

### 0. Congelar el punto de partida

- Revisar la rama, confirmar cambios locales y etiquetar/identificar el commit a desplegar.
- Ejecutar la CI completa y conservar los resultados; no desplegar desde un árbol sucio.
- Verificar pruebas Python, que no quedaron cubiertas por una validación local anterior.
- Confirmar que las credenciales históricas documentadas en `SECURITY-EXCEPTIONS.md` fueron
  revocadas/rotadas. No reutilizar valores históricos.

**Gate:** rama y commit acordados, CI verde, excepciones de seguridad revisadas.

### 1. Validar región, cuotas y presupuesto

- Consultar regiones disponibles para Container Apps, PostgreSQL, Storage, Key Vault,
  Registry y Static Web Apps.
- Comparar alternativas elegibles y calcular un costo mensual orientativo para cada
  servicio, incluidas horas con réplicas activas, almacenamiento, transferencia y logs.
- Mantener el total esperado dentro del crédito disponible; definir un límite operativo
  inferior a US$200, alertas de presupuesto y un procedimiento de apagado.
- Confirmar si los planes/recursos elegidos siguen habilitados con Azure for Students.

**Gate:** desglose de costos revisado por el usuario; no se acepta Pay-As-You-Go ni gasto
por encima del crédito sin autorización.

### 2. Preparar la aplicación para Azure

- Añadir una imagen productiva de Laravel y adaptar el build/deploy de Angular.
- Externalizar configuración y secretos; exigir `APP_DEBUG=false`, `APP_KEY` seguro,
  HTTPS, CORS/orígenes permitidos, límites de carga y `TRUSTED_PROXIES` concretos.
- Hacer configurable la conexión de cola en los puntos que hoy fijan Redis; evaluar
  PostgreSQL para jobs, cache, batches y failed jobs en la demo.
- Configurar almacenamiento persistente de capturas en Blob y comprobar lectura/escritura.
- Añadir health/readiness checks y procesos separados para API y worker; documentar
  migraciones, arranque y apagado.
- Revisar compatibilidad de OCR/BERT con los límites de CPU/RAM de la región y medir
  descargas/cache de modelos y tiempos de arranque.

**Gate:** imágenes reproducibles, pruebas locales de contenedor y flujos de autenticación,
cola, OCR y BERT sin proveedores reales inesperados.

### 3. Preparar infraestructura reproducible

- Crear infraestructura como código Bicep parametrizada, sin secretos ni IDs de cuenta
  comprometidos.
- Incluir solo recursos acordados en la revisión de costos: grupo de recursos, Container
  Apps, PostgreSQL, Blob, Container Registry, Key Vault, Log Analytics y Static Web Apps.
- Configurar red, TLS, identidades/permisos mínimos, retención y escalado adecuado para una
  demo pequeña.
- Revisar el plan/diff de infraestructura antes de aprovisionar.

**Gate:** el usuario aprueba explícitamente el costo estimado, región y recursos antes de
crear cualquier recurso.

### 4. CI/CD y publicación controlada

- Construir y probar Laravel, Angular y ambas imágenes Python en GitHub Actions.
- Publicar imágenes en Azure Container Registry. Preferir federación OIDC entre GitHub y
  Azure; no poner publish profiles, tokens ni secretos en el YAML o en Git.
- Guardar secretos de runtime en Key Vault y entregarlos mediante identidad administrada
  cuando sea compatible.
- Desplegar primero un entorno de prueba, ejecutar migraciones de forma controlada y luego
  publicar la URL de demostración.

**Gate:** despliegue repetible desde un commit identificado, sin credenciales en logs y con
rollback documentado.

### 5. Validación final de demo

- Pruebas mixtas: Azure para la infraestructura desplegada y proveedores externos falsos
  para las pruebas que no deben generar llamadas facturables.
- Smoke tests para carga inicial, registro/login, análisis, cola, OCR, BERT, resultados,
  descargas y manejo de errores.
- Probar Google OAuth con el origen final y revisar CORS, límites, logs y alertas.
- Hacer una prueba de 1–2 usuarios, medir latencias/consumo, revisar cobros en Cost
  Management y confirmar persistencia de datos y archivos.

**Gate:** URLs y funcionalidades acordadas verificadas, costo dentro del presupuesto y
procedimiento para detener y eliminar recursos conocido.

### 6. Operación de la demo y limpieza

- Revisar costos, cuotas, errores, CPU/memoria y jobs fallidos con frecuencia durante la
  demostración.
- Explicar que reinicios, escalado a cero o límites de cuota pueden causar demoras; no hay
  garantía de disponibilidad.
- Exportar lo necesario y eliminar el grupo de recursos al terminar. Verificar por separado
  recursos/servicios que no se eliminen automáticamente.

## Seguridad y riesgos conocidos

- `SECURITY-EXCEPTIONS.md` registra excepciones temporales para Transformers y credenciales
  expuestas en historia Git. Confirmar rotación/revocación y resolver o aceptar
  explícitamente los riesgos de dependencias antes de habilitar BERT públicamente.
- Nunca publicar `.env`, claves de Google/Gemini/Tavily/OpenAI, credenciales de DB,
  publish profile ni connection strings.
- Usar `APP_DEBUG=false`, HTTPS, permisos mínimos, configuración real de proxies y límites
  de solicitudes/carga.
- Azure Budgets y alertas no detienen por sí solos el consumo; reducir réplicas o eliminar
  recursos será una acción operativa manual.
- Los modelos OCR/BERT pueden hacer que el costo, tiempo de arranque o memoria excedan lo
  esperado; si falla el gate, reducir réplicas o posponer temporalmente el servicio afectado
  tras consultarlo con el usuario.
- Mantener APIs externas desactivadas hasta que el usuario decida qué claves usar y revise
  sus cuotas/precios.

## Cuestionario y decisiones confirmadas

- [x] Q: ¿Qué objetivo tendrá el primer despliegue? → A: Demo didáctica, 1–2 usuarios,
  accesible desde una dirección web; no producción.
- [x] Q: ¿Qué destino de cómputo se prefiere? → A: Azure Container Apps.
- [x] Q: ¿Incluir OCR y BERT? → A: Sí, ambos en el alcance inicial, sujetos a validación
  de costo y recursos.
- [x] Q: ¿Qué región? → A: La más cercana que tenga cuotas y servicios disponibles.
- [x] Q: ¿Incluir infraestructura nueva? → A: Sí, el plan debe contemplar su creación; el
  plan no autoriza aprovisionarla ahora.
- [x] Q: ¿Qué pruebas de integración? → A: Mixtas; Azure para infraestructura y mocks para
  proveedores externos.

## Aprobaciones requeridas antes de ejecutar

1. Revisar la arquitectura propuesta y el uso de PostgreSQL para la cola en lugar de Redis.
2. Aprobar la estimación de costo, región y SKUs antes del aprovisionamiento.
3. Autorizar explícitamente cada etapa con impacto real: creación de infraestructura,
   configuración de secretos y despliegue público.
