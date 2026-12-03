# Trello — FactNode / FakeNews Detector

> Catálogo de las épicas e historias de usuario implementadas en la versión final del proyecto.
> Esta guía contiene únicamente funcionalidades presentes en esta versión.

**Corte documental:** 24 de octubre de 2026.  
**Tablero:** crea las listas **Épicas** (catálogo) y **Done** (historias implementadas).
Cada historia se puede registrar como tarjeta relacionada con la tarjeta de su épica. Los
criterios marcados se basan en el documento fuente, que identificaba EP1–EP13 como completadas,
y se conservan como referencia para reflejar la funcionalidad entregada.

## Convención de tarjetas

**Título:** `[EPx-HUy] Título de historia`  
**Descripción:** Como `[persona/sistema]`, quiero `[capacidad]`, para `[beneficio]`.  
**Criterios de aceptación:** resultado funcional verificable.  
**Etiquetas:** `backend`, `frontend`, `ml-ocr`, `seguridad` o `calidad`, según corresponda.

## Épicas presentes en la versión

| ID | Épica | Área |
|---|---|---|
| EP1 | Ingesta y extracción de noticias | backend |
| EP2 | Gestión de análisis | backend |
| EP3 | Extracción inteligente de claims | backend / IA |
| EP4 | Clasificación mediante BERT | ml-ocr |
| EP5 | Fact-checking externo | backend / proveedores |
| EP6 | Búsqueda de evidencia web | backend / proveedores |
| EP7 | Análisis de fuentes | backend |
| EP8 | Análisis semántico con Gemini | backend / IA |
| EP9 | Motor determinista de credibilidad | backend |
| EP10 | Orquestación del pipeline | backend |
| EP11 | API REST | backend |
| EP12 | Persistencia y base de datos | backend |
| EP13 | Pruebas automatizadas del núcleo | calidad |
| EP15 | Estado, reintentos e historial paginado | backend / frontend |
| EP16 | Entorno local y CI | calidad / infra local |
| EP17 | Aplicación web Angular | frontend |
| EP18 | Autenticación, cuentas y preferencias | seguridad / frontend |
| EP19 | Ingesta de capturas mediante OCR | ml-ocr / frontend |
| EP20 | Perfil de credibilidad de fuentes | backend / frontend |
| EP23 | Informes PDF y JSON | backend / frontend |
| EP24 | API pública y documentación | backend |

## Catálogo detallado de épicas e historias

### EP1 — Ingesta y extracción de noticias

- **Como:** usuario de la plataforma
- **Quiero:** proporcionar una noticia mediante una URL, texto o una captura de imagen
- **Para:** que el sistema pueda obtener y preparar su contenido para el proceso de verificación.

#### EP1-HU1 — Crear endpoint para recepción de URL.
- **Como:** usuario
- **Quiero:** enviar la URL de una noticia al sistema
- **Para:** que se inicie el proceso de ingesta del artículo.

**Criterios de aceptación**
- [x] Existe un endpoint POST que recibe una URL.
- [x] El endpoint valida que el campo url esté presente.
- [x] Se devuelve un identificador del artículo creado.
- [x] Se registra la fecha de la solicitud.

#### EP1-HU2 — Validar URLs públicas y seguras.
- **Como:** sistema
- **Quiero:** validar que la URL proporcionada sea pública y segura
- **Para:** evitar procesar direcciones internas, maliciosas o inválidas.

**Criterios de aceptación**
- [x] Se rechazan URLs con esquemas distintos a http/https.
- [x] Se rechazan direcciones IP privadas o locales (protección SSRF).
- [x] Se valida el formato general de la URL.
- [x] Se retorna un error claro cuando la URL no es válida.

#### EP1-HU3 — Extraer título de la noticia.
- **Como:** sistema de ingesta
- **Quiero:** extraer el título del artículo
- **Para:** identificar la noticia de forma legible.

**Criterios de aceptación**
- [x] Se obtiene el título desde `<title>`, `og:title` o el primer `h1`.
- [x] Se maneja el caso en que no exista título.
- [x] El título se almacena asociado al artículo.

#### EP1-HU4 — Extraer contenido principal.
- **Como:** sistema de ingesta
- **Quiero:** extraer el contenido principal del artículo
- **Para:** disponer solo del texto relevante de la noticia.

**Criterios de aceptación**
- [x] Se descarta contenido de navegación, anuncios y pie de página.
- [x] Se conserva el texto en párrafos legibles.
- [x] Se maneja el caso de contenido incompleto o vacío.

#### EP1-HU5 — Extraer autor y fecha de publicación.
- **Como:** sistema de ingesta
- **Quiero:** extraer el autor y la fecha de publicación de la noticia
- **Para:** disponer de metadatos de trazabilidad.

**Criterios de aceptación**
- [x] Se obtiene el autor desde metadatos o markup cuando esté disponible.
- [x] Se obtiene la fecha de publicación en formato estándar.
- [x] Se maneja el caso en que autor o fecha no estén disponibles.

#### EP1-HU6 — Extraer dominio y URL canónica.
- **Como:** sistema de ingesta
- **Quiero:** extraer el dominio y la URL canónica de la noticia
- **Para:** identificar la fuente real y evitar duplicados por parámetros de URL.

**Criterios de aceptación**
- [x] Se extrae el dominio a partir de la URL.
- [x] Se obtiene la URL canónica desde metadatos si existe.
- [x] Se usa la URL original como respaldo si no hay canónica.

#### EP1-HU7 — Procesar metadatos JSON-LD y Open Graph.
- **Como:** sistema de ingesta
- **Quiero:** procesar los metadatos estructurados JSON-LD y Open Graph
- **Para:** enriquecer el artículo con información adicional confiable.

**Criterios de aceptación**
- [x] Se parsean bloques JSON-LD de tipo NewsArticle.
- [x] Se extraen etiquetas Open Graph (og:title, og:image, og:description).
- [x] Se ignoran metadatos malformados sin romper el proceso.

#### EP1-HU8 — Implementar deduplicación mediante SHA-256.
- **Como:** sistema
- **Quiero:** calcular un hash SHA-256 del contenido del artículo
- **Para:** evitar procesar la misma noticia más de una vez.

**Criterios de aceptación**
- [x] Se genera un hash único a partir de la URL canónica y/o el contenido.
- [x] Se detecta si ya existe un artículo con el mismo hash.
- [x] Se reutiliza el artículo existente en caso de duplicado.

#### EP1-HU9 — Persistir artículo y fuente en PostgreSQL.
- **Como:** sistema
- **Quiero:** guardar el artículo y su fuente en la base de datos
- **Para:** disponer de un registro persistente.

**Criterios de aceptación**
- [x] Se crea el registro en la tabla articles.
- [x] Se crea o reutiliza el registro en sources.
- [x] Ambas entidades quedan correctamente asociadas.

#### EP1-HU10 — Manejar errores de extracción.
- **Como:** sistema
- **Quiero:** manejar los errores que ocurran durante la extracción
- **Para:** evitar fallos no controlados del pipeline.

**Criterios de aceptación**
- [x] Se capturan errores de red, timeout y contenido inaccesible.
- [x] Se registra el tipo de error ocurrido.
- [x] El usuario recibe un mensaje de error comprensible.

#### EP1-HU11 — Normalizar idioma de artículos.
- **Como:** sistema
- **Quiero:** detectar y normalizar el idioma del artículo
- **Para:** procesar correctamente el contenido en etapas posteriores.

**Criterios de aceptación**
- [x] Se detecta el idioma del contenido extraído.
- [x] Se almacena el idioma detectado junto al artículo.
- [x] Se maneja el caso de idioma no soportado.

### EP2 — Gestión de análisis

- **Como:** usuario
- **Quiero:** iniciar un análisis sobre una noticia
- **Para:** obtener una evaluación completa de su credibilidad.

#### EP2-HU1 — Crear entidad Analysis.
- **Como:** sistema
- **Quiero:** disponer de una entidad Analysis
- **Para:** representar el proceso de verificación de un artículo.

**Criterios de aceptación**
- [x] Existe el modelo Analysis.
- [x] Se relaciona con el modelo Article.
- [x] Incluye timestamps de creación y actualización.

#### EP2-HU2 — Asociar análisis con artículo.
- **Como:** sistema
- **Quiero:** asociar cada análisis con su artículo correspondiente
- **Para:** mantener la trazabilidad del proceso.

**Criterios de aceptación**
- [x] Cada Analysis referencia un article_id.
- [x] Se puede consultar el artículo desde el análisis y viceversa.

#### EP2-HU3 — Implementar estados pending, processing, completed y failed.
- **Como:** sistema
- **Quiero:** gestionar el ciclo de vida del análisis mediante estados
- **Para:** reflejar su progreso en todo momento.

**Criterios de aceptación**
- [x] El análisis inicia en estado pending.
- [x] Transiciona a processing al comenzar el pipeline.
- [x] Termina en completed o failed.
- [x] Las transiciones de estado quedan registradas.

#### EP2-HU4 — Evitar análisis duplicados.
- **Como:** sistema
- **Quiero:** evitar iniciar un nuevo análisis si ya existe uno en curso para el mismo artículo
- **Para:** no desperdiciar recursos de cómputo.

**Criterios de aceptación**
- [x] Se verifica si existe un análisis pending o processing para el artículo.
- [x] Se retorna el análisis existente en vez de crear uno nuevo.

#### EP2-HU5 — Crear endpoint POST /articles/{article}/analyze.
- **Como:** usuario
- **Quiero:** solicitar el análisis de un artículo ya ingresado
- **Para:** iniciar su proceso de verificación.

**Criterios de aceptación**
- [x] El endpoint recibe el id del artículo.
- [x] Se crea un registro Analysis.
- [x] Se despacha el job de orquestación del pipeline.

#### EP2-HU6 — Implementar respuesta 202 Accepted.
- **Como:** frontend
- **Quiero:** recibir una respuesta inmediata al solicitar un análisis
- **Para:** saber que la solicitud fue aceptada sin esperar el resultado completo.

**Criterios de aceptación**
- [x] El endpoint responde con código 202 Accepted.
- [x] La respuesta incluye el id del análisis creado.
- [x] La petición HTTP no queda bloqueada esperando el resultado.

#### EP2-HU7 — Implementar consulta del análisis.
- **Como:** usuario
- **Quiero:** consultar el resultado de un análisis
- **Para:** conocer su estado y resultado final.

**Criterios de aceptación**
- [x] Existe un endpoint GET /analyses/{id}.
- [x] Retorna el estado actual y el resultado cuando esté disponible.
- [x] Retorna 404 si el análisis no existe.

#### EP2-HU8 — Manejar errores sin exponer información interna.
- **Como:** sistema
- **Quiero:** manejar los errores del proceso de análisis de forma segura
- **Para:** no exponer detalles internos sensibles al usuario.

**Criterios de aceptación**
- [x] Los mensajes de error al usuario son genéricos.
- [x] Los detalles técnicos se registran en logs internos.
- [x] No se exponen trazas de excepciones en la respuesta.

### EP3 — Extracción inteligente de claims

- **Como:** sistema de verificación
- **Quiero:** identificar las afirmaciones verificables de una noticia
- **Para:** analizarlas individualmente en lugar de clasificar únicamente el texto completo.

#### EP3-HU1 — Crear modelo Claim.
- **Como:** sistema
- **Quiero:** disponer de un modelo Claim
- **Para:** representar cada afirmación verificable extraída de una noticia.

**Criterios de aceptación**
- [x] Existe el modelo Claim.
- [x] Se relaciona con Analysis/Article.
- [x] Almacena el texto original de la afirmación.

#### EP3-HU2 — Crear AiProviderInterface.
- **Como:** desarrollador
- **Quiero:** definir una interfaz común para proveedores de IA
- **Para:** poder intercambiar proveedores sin afectar el resto del sistema.

**Criterios de aceptación**
- [x] La interfaz define el contrato de entrada/salida.
- [x] Es independiente del proveedor concreto.
- [x] Permite implementar múltiples proveedores.

#### EP3-HU3 — Implementar GeminiProvider.
- **Como:** sistema
- **Quiero:** implementar un proveedor basado en Gemini
- **Para:** extraer los claims de una noticia usando IA generativa.

**Criterios de aceptación**
- [x] El proveedor implementa AiProviderInterface.
- [x] Envía el contenido del artículo a Gemini.
- [x] Retorna los claims en formato estructurado.

#### EP3-HU4 — Implementar Structured Outputs mediante JSON Schema.
- **Como:** sistema
- **Quiero:** forzar que la respuesta de Gemini siga un esquema JSON definido
- **Para:** garantizar respuestas parseables y consistentes.

**Criterios de aceptación**
- [x] Se define un JSON Schema de salida.
- [x] Gemini se configura para responder según ese esquema.
- [x] Se valida la respuesta recibida contra el esquema.

#### EP3-HU5 — Extraer claims principales.
- **Como:** sistema
- **Quiero:** identificar las afirmaciones verificables principales del artículo
- **Para:** analizarlas individualmente.

**Criterios de aceptación**
- [x] Se extraen entre 1 y N claims relevantes.
- [x] Se descartan opiniones no verificables.
- [x] Cada claim conserva su texto original.

#### EP3-HU6 — Extraer entidades.
- **Como:** sistema
- **Quiero:** identificar las entidades mencionadas en cada claim (personas, organizaciones, lugares)
- **Para:** enriquecer el contexto de verificación.

**Criterios de aceptación**
- [x] Se extraen entidades nombradas por claim.
- [x] Se clasifican por tipo de entidad.
- [x] Se almacenan asociadas al claim correspondiente.

#### EP3-HU7 — Extraer fechas, cifras y lugares.
- **Como:** sistema
- **Quiero:** extraer fechas, cifras y lugares mencionados en cada claim
- **Para:** facilitar su verificación posterior.

**Criterios de aceptación**
- [x] Se identifican fechas explícitas.
- [x] Se identifican cifras y estadísticas.
- [x] Se identifican lugares geográficos mencionados.

#### EP3-HU8 — Detectar posibles red flags.
- **Como:** sistema
- **Quiero:** detectar señales de alerta en el contenido (lenguaje sensacionalista, afirmaciones extremas)
- **Para:** incorporarlas como contexto adicional del análisis.

**Criterios de aceptación**
- [x] Se identifican patrones de lenguaje sensacionalista.
- [x] Se registran como red flags asociadas al artículo o claim.
- [x] No determinan por sí solas el veredicto final.

#### EP3-HU9 — Validar respuesta de Gemini.
- **Como:** sistema
- **Quiero:** validar la respuesta recibida de Gemini antes de usarla
- **Para:** evitar procesar datos malformados o incompletos.

**Criterios de aceptación**
- [x] Se valida la estructura contra el JSON Schema definido.
- [x] Se rechazan respuestas inválidas.
- [x] Se registra el error cuando la validación falla.

#### EP3-HU10 — Deduplicar claims mediante fingerprint.
- **Como:** sistema
- **Quiero:** generar un fingerprint de cada claim
- **Para:** evitar procesar afirmaciones duplicadas o muy similares.

**Criterios de aceptación**
- [x] Se genera un hash/fingerprint normalizado del texto del claim.
- [x] Se detectan duplicados exactos o casi exactos.
- [x] No se crean registros repetidos para el mismo claim.

#### EP3-HU11 — Persistir claims de forma idempotente.
- **Como:** sistema
- **Quiero:** persistir los claims de forma idempotente
- **Para:** que los reintentos del proceso no generen registros duplicados.

**Criterios de aceptación**
- [x] Reejecutar la extracción sobre el mismo artículo no crea claims duplicados.
- [x] Se usa el fingerprint como clave de idempotencia.

### EP4 — Clasificación mediante BERT

- **Como:** sistema de análisis
- **Quiero:** utilizar un modelo especializado en fake news en español
- **Para:** obtener una señal estadística adicional sobre el contenido.

#### EP4-HU1 — Crear ClassifierProviderInterface.
- **Como:** desarrollador
- **Quiero:** definir una interfaz para proveedores de clasificación
- **Para:** desacoplar el sistema del modelo específico utilizado.

**Criterios de aceptación**
- [x] La interfaz define el contrato de clasificación.
- [x] Permite implementar distintos clasificadores.

#### EP4-HU2 — Crear ClassificationResult.
- **Como:** sistema
- **Quiero:** representar el resultado de una clasificación de forma estructurada
- **Para:** almacenarlo y reutilizarlo en el scoring.

**Criterios de aceptación**
- [x] El resultado incluye la etiqueta (REAL/FAKE).
- [x] Incluye la probabilidad asociada.
- [x] Incluye la referencia al modelo usado.

#### EP4-HU3 — Implementar BertFakeNewsProvider.
- **Como:** sistema
- **Quiero:** implementar un proveedor que use un modelo BERT especializado en fake news en español
- **Para:** obtener una señal estadística sobre la noticia.

**Criterios de aceptación**
- [x] El proveedor implementa ClassifierProviderInterface.
- [x] Se comunica con el microservicio BERT.
- [x] Retorna un ClassificationResult válido.

#### EP4-HU4 — Crear microservicio Python.
- **Como:** equipo de desarrollo
- **Quiero:** un microservicio independiente en Python
- **Para:** ejecutar el modelo de clasificación de forma aislada.

**Criterios de aceptación**
- [x] Existe un servicio Python separado del backend Laravel.
- [x] Expone su funcionalidad mediante HTTP.
- [x] El servicio se ejecuta como contenedor independiente.

#### EP4-HU5 — Integrar FastAPI.
- **Como:** desarrollador
- **Quiero:** exponer el microservicio mediante FastAPI
- **Para:** ofrecer una API HTTP simple y documentada.

**Criterios de aceptación**
- [x] El servicio usa FastAPI.
- [x] Expone documentación automática (OpenAPI/Swagger).
- [x] Responde en formato JSON.

#### EP4-HU6 — Integrar Transformers.
- **Como:** desarrollador
- **Quiero:** utilizar la librería Transformers para cargar el modelo BERT
- **Para:** ejecutar la clasificación de texto.

**Criterios de aceptación**
- [x] El modelo se carga mediante Transformers.
- [x] Se ejecuta inferencia sobre el texto recibido.
- [x] El modelo se carga una sola vez al iniciar el servicio.

#### EP4-HU7 — Implementar endpoint /classify.
- **Como:** backend Laravel
- **Quiero:** enviar un texto al endpoint /classify
- **Para:** obtener una predicción de autenticidad.

**Criterios de aceptación**
- [x] El endpoint recibe un texto como entrada.
- [x] Retorna etiqueta y probabilidad.
- [x] Maneja textos vacíos o demasiado largos.

#### EP4-HU8 — Crear ClassifyArticleJob.
- **Como:** sistema
- **Quiero:** ejecutar la clasificación BERT como un job asíncrono
- **Para:** no bloquear el pipeline principal.

**Criterios de aceptación**
- [x] El job invoca al microservicio de clasificación.
- [x] Guarda el resultado al completarse.
- [x] Maneja fallos y reintentos.

#### EP4-HU9 — Persistir ModelPrediction.
- **Como:** sistema
- **Quiero:** almacenar el resultado de la clasificación BERT
- **Para:** poder auditar y reutilizar la predicción.

**Criterios de aceptación**
- [x] Se crea un registro ModelPrediction asociado al análisis.
- [x] Incluye etiqueta, probabilidad y modelo usado.

#### EP4-HU10 — Ejecutar BERT en paralelo con extracción de claims.
- **Como:** sistema
- **Quiero:** ejecutar la clasificación BERT en paralelo con la extracción de claims
- **Para:** reducir el tiempo total del pipeline.

**Criterios de aceptación**
- [x] Ambos procesos se disparan de forma concurrente.
- [x] El pipeline continúa cuando ambos finalizan.
- [x] Un fallo en uno no bloquea al otro.
- [x] Nota: BERT es una señal auxiliar y nunca determina por sí solo el veredicto.

### EP5 — Fact-checking externo

- **Como:** sistema de verificación
- **Quiero:** consultar fact-checks existentes
- **Para:** encontrar verificaciones realizadas previamente sobre las afirmaciones de una noticia.

#### EP5-HU1 — Crear FactCheckProviderInterface.
- **Como:** desarrollador
- **Quiero:** definir una interfaz para proveedores de fact-checking
- **Para:** poder integrar distintas fuentes de verificación.

**Criterios de aceptación**
- [x] La interfaz define el contrato de búsqueda de fact-checks.
- [x] Es independiente del proveedor concreto.

#### EP5-HU2 — Implementar GoogleFactCheckProvider.
- **Como:** sistema
- **Quiero:** consultar la API de Google Fact Check
- **Para:** encontrar verificaciones previas sobre un claim.

**Criterios de aceptación**
- [x] El proveedor implementa FactCheckProviderInterface.
- [x] Consulta la API de Google Fact Check Tools.
- [x] Retorna los resultados encontrados.

#### EP5-HU3 — Crear FactCheckRatingNormalizer.
- **Como:** sistema
- **Quiero:** normalizar los ratings textuales de distintos fact-checkers
- **Para:** poder compararlos de forma consistente.

**Criterios de aceptación**
- [x] Se mapean ratings variados a una escala común.
- [x] Se maneja el caso de ratings no reconocidos.

#### EP5-HU4 — Crear FactCheckService.
- **Como:** sistema
- **Quiero:** centralizar la lógica de fact-checking en un servicio
- **Para:** coordinar la búsqueda y normalización de resultados.

**Criterios de aceptación**
- [x] El servicio orquesta la consulta al proveedor y la normalización.
- [x] Retorna un resultado estructurado por claim.

#### EP5-HU5 — Crear VerifyClaimJob.
- **Como:** sistema
- **Quiero:** ejecutar la verificación de cada claim como un job asíncrono
- **Para:** procesar múltiples claims sin bloquear el pipeline.

**Criterios de aceptación**
- [x] El job procesa un claim individual.
- [x] Invoca al FactCheckService.
- [x] Persiste el resultado obtenido.

#### EP5-HU6 — Buscar cada claim relevante.
- **Como:** sistema
- **Quiero:** buscar fact-checks para cada claim identificado
- **Para:** maximizar la cobertura de verificación del artículo.

**Criterios de aceptación**
- [x] Se realiza una búsqueda por cada claim relevante.
- [x] Se descartan claims no verificables (opiniones).

#### EP5-HU7 — Persistir publisher y URL.
- **Como:** sistema
- **Quiero:** almacenar el publisher y la URL del fact-check encontrado
- **Para:** que el usuario pueda consultar la fuente original.

**Criterios de aceptación**
- [x] Se guarda el nombre del publisher.
- [x] Se guarda la URL de la verificación.
- [x] Ambos quedan asociados al claim correspondiente.

#### EP5-HU8 — Persistir rating textual.
- **Como:** sistema
- **Quiero:** almacenar el rating original del fact-check
- **Para:** conservar la evaluación exacta del verificador.

**Criterios de aceptación**
- [x] Se guarda el texto original del rating.
- [x] Se guarda también su versión normalizada.

#### EP5-HU9 — Asociar fact-check con evidencia.
- **Como:** sistema
- **Quiero:** vincular cada fact-check encontrado como una pieza de evidencia
- **Para:** incorporarlo al análisis global del claim.

**Criterios de aceptación**
- [x] El fact-check se registra en la estructura de evidencias.
- [x] Queda asociado a la verificación del claim correspondiente.

#### EP5-HU10 — Continuar el pipeline cuando Google no encuentre resultados.
- **Como:** sistema
- **Quiero:** continuar el proceso de análisis aunque no se encuentren fact-checks
- **Para:** no bloquear el pipeline por falta de resultados externos.

**Criterios de aceptación**
- [x] La ausencia de resultados no genera un error.
- [x] El pipeline continúa con las siguientes etapas.
- [x] Se registra que no se encontraron fact-checks.

### EP6 — Búsqueda de evidencia web

- **Como:** sistema de verificación
- **Quiero:** buscar fuentes externas independientes
- **Para:** obtener evidencia adicional que respalde o contradiga cada afirmación.

#### EP6-HU1 — Crear SearchProviderInterface.
- **Como:** desarrollador
- **Quiero:** definir una interfaz común para proveedores de búsqueda web
- **Para:** poder alternar entre proveedores.

**Criterios de aceptación**
- [x] La interfaz define el contrato de búsqueda.
- [x] Es independiente del proveedor concreto.

#### EP6-HU2 — Implementar Tavily.
- **Como:** sistema
- **Quiero:** utilizar Tavily como proveedor principal de búsqueda
- **Para:** obtener evidencia web relevante sobre cada claim.

**Criterios de aceptación**
- [x] El proveedor implementa SearchProviderInterface.
- [x] Consulta la API de Tavily.
- [x] Retorna resultados estructurados.

#### EP6-HU3 — Implementar Brave como fallback.
- **Como:** sistema
- **Quiero:** utilizar Brave Search como proveedor alternativo
- **Para:** garantizar disponibilidad si Tavily falla.

**Criterios de aceptación**
- [x] Brave se usa automáticamente si Tavily falla o no responde.
- [x] Implementa la misma interfaz de búsqueda.

#### EP6-HU4 — Crear EvidenceSearchService.
- **Como:** sistema
- **Quiero:** centralizar la lógica de búsqueda de evidencia
- **Para:** coordinar el uso de los distintos proveedores.

**Criterios de aceptación**
- [x] El servicio decide qué proveedor usar.
- [x] Aplica el fallback automáticamente.
- [x] Retorna resultados normalizados.

#### EP6-HU5 — Crear SearchClaimEvidenceJob.
- **Como:** sistema
- **Quiero:** ejecutar la búsqueda de evidencia por claim como un job asíncrono
- **Para:** procesar múltiples claims en paralelo.

**Criterios de aceptación**
- [x] El job procesa un claim individual.
- [x] Invoca al EvidenceSearchService.
- [x] Persiste los resultados obtenidos.

#### EP6-HU6 — Buscar evidencia por claim.
- **Como:** sistema
- **Quiero:** generar una búsqueda específica para cada claim
- **Para:** obtener fuentes relevantes y actuales.

**Criterios de aceptación**
- [x] La consulta de búsqueda se construye a partir del texto del claim.
- [x] Se limita la cantidad de resultados relevantes.

#### EP6-HU7 — Deduplicar resultados.
- **Como:** sistema
- **Quiero:** eliminar resultados duplicados de la búsqueda
- **Para:** evitar evidencia redundante.

**Criterios de aceptación**
- [x] Se detectan URLs duplicadas o muy similares.
- [x] Se conserva solo una instancia por fuente.

#### EP6-HU8 — Persistir evidencias.
- **Como:** sistema
- **Quiero:** almacenar las evidencias encontradas
- **Para:** poder auditar y reutilizar los resultados de búsqueda.

**Criterios de aceptación**
- [x] Se crea un registro Evidence por resultado relevante.
- [x] Se guarda título, URL, fuente y fecha.

#### EP6-HU9 — Asociar evidencias con verificaciones.
- **Como:** sistema
- **Quiero:** vincular cada evidencia con la verificación del claim correspondiente
- **Para:** mantener la trazabilidad del análisis.

**Criterios de aceptación**
- [x] Se crea la relación evidence-verification.
- [x] Una verificación puede tener múltiples evidencias asociadas.

#### EP6-HU10 — Manejar indisponibilidad de proveedores.
- **Como:** sistema
- **Quiero:** manejar los casos en que ningún proveedor de búsqueda esté disponible
- **Para:** que el pipeline continúe de forma controlada.

**Criterios de aceptación**
- [x] Se registra la indisponibilidad detectada.
- [x] El pipeline continúa sin evidencia web si es necesario.
- [x] No se interrumpe todo el análisis por este motivo.

### EP7 — Análisis de fuentes

- **Como:** sistema de evaluación
- **Quiero:** analizar la calidad de las fuentes
- **Para:** determinar qué tan confiable es la evidencia utilizada.

#### EP7-HU1 — Crear SourceAnalysisService.
- **Como:** sistema
- **Quiero:** disponer de un servicio dedicado al análisis de fuentes
- **Para:** evaluar la calidad de cada fuente utilizada como evidencia.

**Criterios de aceptación**
- [x] El servicio recibe una fuente/dominio.
- [x] Retorna una evaluación de calidad estructurada.

#### EP7-HU2 — Crear SourceAnalysisResult.
- **Como:** sistema
- **Quiero:** representar el resultado del análisis de fuente de forma estructurada
- **Para:** incorporarlo al scoring general.

**Criterios de aceptación**
- [x] El resultado incluye el tipo de fuente.
- [x] Incluye el nivel de confiabilidad.
- [x] Incluye una justificación del resultado.

#### EP7-HU3 — Detectar dominios institucionales.
- **Como:** sistema
- **Quiero:** identificar si una fuente pertenece a una institución oficial (gobierno, organismos)
- **Para:** ponderar su fiabilidad.

**Criterios de aceptación**
- [x] Se reconocen dominios gubernamentales o institucionales conocidos.
- [x] La fuente se marca como institucional cuando corresponde.

#### EP7-HU4 — Identificar fuentes académicas.
- **Como:** sistema
- **Quiero:** identificar si una fuente es de origen académico
- **Para:** valorar su rigor y fiabilidad.

**Criterios de aceptación**
- [x] Se reconocen dominios académicos (.edu, revistas científicas conocidas).
- [x] La fuente se marca como académica cuando corresponde.

#### EP7-HU5 — Reconocer fact-checkers acreditados.
- **Como:** sistema
- **Quiero:** identificar si una fuente corresponde a un verificador de hechos acreditado
- **Para:** otorgarle mayor peso en el análisis.

**Criterios de aceptación**
- [x] Se mantiene una lista de fact-checkers reconocidos.
- [x] Se marca la fuente correspondiente cuando aplica.

#### EP7-HU6 — Utilizar reputación configurada de fuentes.
- **Como:** sistema
- **Quiero:** aplicar una reputación configurable por fuente
- **Para:** ajustar la evaluación según criterios definidos por el equipo.

**Criterios de aceptación**
- [x] Existe una configuración de reputación por dominio.
- [x] Se aplica al evaluar la fuente.
- [x] Es editable sin necesidad de cambiar código.

#### EP7-HU7 — Diferenciar fuentes primarias y secundarias.
- **Como:** sistema
- **Quiero:** distinguir entre fuentes primarias y secundarias
- **Para:** valorar mejor la evidencia disponible.

**Criterios de aceptación**
- [x] Se clasifica cada fuente como primaria o secundaria según su naturaleza.
- [x] La clasificación se usa en la evaluación de calidad.

#### EP7-HU8 — Incorporar calidad de fuente al scoring.
- **Como:** sistema
- **Quiero:** utilizar el resultado del análisis de fuentes en el cálculo del score de credibilidad
- **Para:** reflejar la fiabilidad real de la evidencia usada.

**Criterios de aceptación**
- [x] El source_quality_score se calcula a partir del SourceAnalysisResult.
- [x] Se integra correctamente en CredibilityScoreService.

### EP8 — Análisis semántico con Gemini

- **Como:** sistema de verificación
- **Quiero:** analizar conjuntamente las afirmaciones y evidencias
- **Para:** determinar qué evidencia respalda o contradice cada claim.

#### EP8-HU1 — Crear AnalystProviderInterface.
- **Como:** desarrollador
- **Quiero:** definir una interfaz para proveedores de análisis semántico
- **Para:** desacoplar el sistema del modelo de IA usado.

**Criterios de aceptación**
- [x] La interfaz define el contrato de entrada (claims + evidencia) y salida (síntesis).
- [x] Permite implementar múltiples proveedores.

#### EP8-HU2 — Crear GeminiAnalystProvider.
- **Como:** sistema
- **Quiero:** implementar un proveedor de análisis basado en Gemini
- **Para:** interpretar conjuntamente claims y evidencia.

**Criterios de aceptación**
- [x] El proveedor implementa AnalystProviderInterface.
- [x] Envía claims y evidencia a Gemini.
- [x] Retorna una síntesis estructurada.

#### EP8-HU3 — Crear GeminiAnalystService.
- **Como:** sistema
- **Quiero:** centralizar la lógica de orquestación del análisis semántico
- **Para:** coordinar la construcción del prompt y el manejo de la respuesta.

**Criterios de aceptación**
- [x] El servicio arma el contexto completo (claims, evidencia, BERT, fact-checks, fuentes).
- [x] Invoca al proveedor correspondiente.
- [x] Retorna el resultado final estructurado.

#### EP8-HU4 — Crear AnalystSynthesisResult.
- **Como:** sistema
- **Quiero:** representar la síntesis global del análisis de forma estructurada
- **Para:** su uso posterior en el scoring.

**Criterios de aceptación**
- [x] El resultado incluye una evaluación general.
- [x] Incluye evaluación por claim.
- [x] Incluye una explicación en lenguaje natural.

#### EP8-HU5 — Crear AnalystClaimEvaluation.
- **Como:** sistema
- **Quiero:** representar la evaluación individual de cada claim
- **Para:** reflejar si está respaldado, contradicho o no verificado.

**Criterios de aceptación**
- [x] Incluye el estado del claim (respaldado/contradicho/no verificado/insuficiente).
- [x] Incluye referencia a la evidencia usada.

#### EP8-HU6 — Incorporar BERT como contexto.
- **Como:** sistema
- **Quiero:** incluir el resultado de la clasificación BERT como contexto adicional en el análisis de Gemini
- **Para:** enriquecer la interpretación sin que sea determinante por sí sola.

**Criterios de aceptación**
- [x] El resultado de BERT se incluye en el prompt/contexto enviado a Gemini.
- [x] Se documenta explícitamente que es una señal auxiliar.

#### EP8-HU7 — Incorporar fact-checks.
- **Como:** sistema
- **Quiero:** incluir los fact-checks encontrados como contexto del análisis
- **Para:** que Gemini los considere en su evaluación.

**Criterios de aceptación**
- [x] Los fact-checks relevantes se incluyen en el contexto enviado.
- [x] Se referencian en la síntesis resultante cuando aplica.

#### EP8-HU8 — Incorporar evidencia web.
- **Como:** sistema
- **Quiero:** incluir la evidencia web recolectada como contexto del análisis
- **Para:** fundamentar la evaluación de cada claim.

**Criterios de aceptación**
- [x] La evidencia relevante por claim se incluye en el contexto.
- [x] Se referencia en la evaluación resultante.

#### EP8-HU9 — Incorporar análisis de fuentes.
- **Como:** sistema
- **Quiero:** incluir el resultado del análisis de fuentes como contexto del análisis semántico
- **Para:** que la fiabilidad de las fuentes influya en la interpretación.

**Criterios de aceptación**
- [x] El resultado de SourceAnalysisService se incluye en el contexto enviado a Gemini.

#### EP8-HU10 — Implementar respuesta estructurada.
- **Como:** sistema
- **Quiero:** forzar que la respuesta del análisis semántico siga un esquema definido
- **Para:** garantizar que sea procesable de forma consistente.

**Criterios de aceptación**
- [x] Se define un JSON Schema de salida para la síntesis.
- [x] Se valida la respuesta contra el esquema.

#### EP8-HU11 — Implementar protección contra alucinaciones.
- **Como:** sistema
- **Quiero:** mitigar el riesgo de que el modelo genere información no respaldada por la evidencia
- **Para:** mantener la fiabilidad del análisis.

**Criterios de aceptación**
- [x] El prompt exige justificar cada evaluación con evidencia concreta.
- [x] Se descartan o marcan afirmaciones sin respaldo en el contexto proporcionado.

#### EP8-HU12 — Implementar retry y fallback de modelos.
- **Como:** sistema
- **Quiero:** reintentar la llamada al modelo ante fallos temporales y usar un modelo alternativo si es necesario
- **Para:** aumentar la resiliencia del análisis.

**Criterios de aceptación**
- [x] Se reintenta automáticamente ante errores 5xx o timeout.
- [x] Se define un modelo de respaldo.
- [x] Se registra cuándo se usó el fallback.

### EP9 — Motor determinista de credibilidad

- **Como:** plataforma
- **Quiero:** combinar las diferentes señales mediante reglas matemáticas deterministas
- **Para:** obtener una puntuación reproducible y auditable.

#### EP9-HU1 — Crear CredibilityScoreService.
- **Como:** sistema
- **Quiero:** disponer de un servicio central de cálculo de credibilidad
- **Para:** combinar todas las señales del pipeline en un score final.

**Criterios de aceptación**
- [x] El servicio recibe todas las señales del análisis.
- [x] Produce un resultado único y reproducible.

#### EP9-HU2 — Crear ScoreResult.
- **Como:** sistema
- **Quiero:** representar el resultado del cálculo de credibilidad de forma estructurada
- **Para:** persistirlo y exponerlo mediante la API.

**Criterios de aceptación**
- [x] Incluye el score final.
- [x] Incluye los subscores individuales.
- [x] Incluye el veredicto y el nivel de confianza.

#### EP9-HU3 — Implementar evidence_score.
- **Como:** sistema
- **Quiero:** calcular un subscore basado en la cantidad y calidad de evidencia encontrada
- **Para:** reflejar cuánto respaldo tiene la noticia.

**Criterios de aceptación**
- [x] El cálculo considera la cantidad de evidencia por claim.
- [x] Considera si la evidencia respalda o contradice.
- [x] Produce un valor entre 0 y 100.

#### EP9-HU4 — Implementar source_quality_score.
- **Como:** sistema
- **Quiero:** calcular un subscore basado en la calidad de las fuentes utilizadas
- **Para:** reflejar la fiabilidad de la evidencia.

**Criterios de aceptación**
- [x] El cálculo usa el resultado de SourceAnalysisService.
- [x] Pondera fuentes institucionales, académicas y fact-checkers.
- [x] Produce un valor entre 0 y 100.

#### EP9-HU5 — Implementar corroboration_score.
- **Como:** sistema
- **Quiero:** calcular un subscore de corroboración entre fuentes
- **Para:** medir cuántas fuentes independientes coinciden en la información.

**Criterios de aceptación**
- [x] Se cuentan las fuentes independientes que corroboran cada claim.
- [x] El valor aumenta con mayor corroboración.

#### EP9-HU6 — Implementar independence_score.
- **Como:** sistema
- **Quiero:** calcular un subscore de independencia de las fuentes
- **Para:** evitar sobreponderar fuentes relacionadas entre sí.

**Criterios de aceptación**
- [x] Se detecta cuando varias evidencias provienen del mismo grupo editorial o dominio.
- [x] El score se ajusta en consecuencia.

#### EP9-HU7 — Implementar consistency_score.
- **Como:** sistema
- **Quiero:** calcular un subscore de consistencia entre los claims y la evidencia
- **Para:** detectar contradicciones internas.

**Criterios de aceptación**
- [x] Se compara la evaluación de cada claim.
- [x] Se penaliza cuando hay contradicciones significativas entre claims relacionados.

#### EP9-HU8 — Implementar language_score.
- **Como:** sistema
- **Quiero:** calcular un subscore basado en características del lenguaje del artículo
- **Para:** detectar señales de manipulación retórica.

**Criterios de aceptación**
- [x] Se analizan patrones de lenguaje sensacionalista.
- [x] Se evita penalizar lenguaje emocional legítimo.
- [x] Produce un valor entre 0 y 100.

#### EP9-HU9 — Implementar transparency_score.
- **Como:** sistema
- **Quiero:** calcular un subscore de transparencia del artículo
- **Para:** valorar si cita fuentes, autor y fecha claramente.

**Criterios de aceptación**
- [x] Se evalúa la presencia de autor, fecha y fuentes citadas en el artículo.
- [x] Produce un valor entre 0 y 100.

#### EP9-HU10 — Implementar pesos configurables.
- **Como:** equipo del proyecto
- **Quiero:** definir los pesos de cada subscore de forma configurable
- **Para:** poder ajustar el modelo sin modificar código.

**Criterios de aceptación**
- [x] Los pesos se definen en configuración.
- [x] El score final se calcula como combinación ponderada de los subscores.
- [x] Los pesos suman 100%.

#### EP9-HU11 — Implementar confidence_score.
- **Como:** sistema
- **Quiero:** calcular un nivel de confianza del resultado
- **Para:** indicar cuán robusto es el veredicto según la cantidad y calidad de datos disponibles.

**Criterios de aceptación**
- [x] El confidence_score disminuye cuando hay poca evidencia o señales contradictorias.
- [x] Se expone junto al resultado final.

#### EP9-HU12 — Implementar veredicto final.
- **Como:** sistema
- **Quiero:** traducir el score numérico en un veredicto textual
- **Para:** que el usuario entienda fácilmente el resultado.

**Criterios de aceptación**
- [x] Se definen umbrales claros por rango de score.
- [x] Cada rango se asocia a un veredicto (ej. verdadera, probablemente falsa, falsa).
- [x] Los umbrales son configurables.

#### EP9-HU13 — Persistir metadata del cálculo.
- **Como:** sistema
- **Quiero:** almacenar la metadata completa del cálculo de score
- **Para:** poder auditar cómo se llegó a un resultado determinado.

**Criterios de aceptación**
- [x] Se guardan todos los subscores individuales.
- [x] Se guardan los pesos utilizados en el cálculo.
- [x] Se guarda la versión del algoritmo empleada.

### EP10 — Orquestación del pipeline

- **Como:** sistema
- **Quiero:** ejecutar las diferentes etapas de manera asíncrona
- **Para:** evitar mantener una petición HTTP abierta durante todo el análisis.

#### EP10-HU1 — Crear AnalyzeArticleJob.
- **Como:** sistema
- **Quiero:** disponer de un job orquestador principal
- **Para:** coordinar todas las etapas del análisis de un artículo.

**Criterios de aceptación**
- [x] El job dispara las etapas del pipeline en el orden correcto.
- [x] Maneja el estado del análisis durante toda la ejecución.

#### EP10-HU2 — Ejecutar extracción y BERT en paralelo.
- **Como:** sistema
- **Quiero:** ejecutar la extracción de claims y la clasificación BERT de forma simultánea
- **Para:** reducir el tiempo total del análisis.

**Criterios de aceptación**
- [x] Ambos procesos se lanzan de forma concurrente.
- [x] El pipeline continúa cuando ambos finalizan.

#### EP10-HU3 — Ejecutar verificación de claims.
- **Como:** sistema
- **Quiero:** ejecutar la verificación de cada claim tras su extracción
- **Para:** obtener los fact-checks disponibles.

**Criterios de aceptación**
- [x] Se dispara un VerifyClaimJob por cada claim extraído.
- [x] Se espera su finalización antes de continuar.

#### EP10-HU4 — Ejecutar búsqueda de evidencias.
- **Como:** sistema
- **Quiero:** ejecutar la búsqueda de evidencia web para cada claim
- **Para:** complementar los fact-checks encontrados.

**Criterios de aceptación**
- [x] Se dispara un SearchClaimEvidenceJob por claim.
- [x] Se ejecuta en paralelo cuando es posible.

#### EP10-HU5 — Ejecutar análisis de fuentes.
- **Como:** sistema
- **Quiero:** ejecutar el análisis de las fuentes de evidencia recolectadas
- **Para:** evaluar su calidad antes del análisis semántico.

**Criterios de aceptación**
- [x] Se invoca SourceAnalysisService sobre cada fuente relevante.
- [x] El resultado queda disponible para la siguiente etapa.

#### EP10-HU6 — Ejecutar Gemini Analyst.
- **Como:** sistema
- **Quiero:** ejecutar el análisis semántico una vez recolectada toda la evidencia
- **Para:** obtener la síntesis final por claim.

**Criterios de aceptación**
- [x] Se invoca GeminiAnalystService con todo el contexto disponible.
- [x] Se maneja el caso de fallo con retry/fallback.

#### EP10-HU7 — Ejecutar scoring determinista.
- **Como:** sistema
- **Quiero:** ejecutar el cálculo de credibilidad tras el análisis semántico
- **Para:** obtener el score y veredicto final.

**Criterios de aceptación**
- [x] Se invoca CredibilityScoreService con todas las señales disponibles.
- [x] Se produce un ScoreResult completo.

#### EP10-HU8 — Crear FinalizeAnalysisJob.
- **Como:** sistema
- **Quiero:** un job que finalice el análisis
- **Para:** consolidar el resultado y actualizar su estado final.

**Criterios de aceptación**
- [x] El job marca el análisis como completed o failed.
- [x] Persiste el resultado final.
- [x] Libera recursos temporales si aplica.

#### EP10-HU9 — Implementar idempotencia.
- **Como:** sistema
- **Quiero:** que los jobs del pipeline sean idempotentes
- **Para:** que los reintentos no generen resultados duplicados o inconsistentes.

**Criterios de aceptación**
- [x] Reejecutar un job sobre el mismo análisis no duplica registros.
- [x] Los resultados se sobrescriben o reutilizan de forma segura.

#### EP10-HU10 — Utilizar Redis Queue.
- **Como:** sistema
- **Quiero:** ejecutar los jobs del pipeline mediante colas Redis
- **Para:** procesar el análisis de forma asíncrona y escalable.

**Criterios de aceptación**
- [x] Los jobs se despachan a colas Redis.
- [x] Se pueden configurar workers independientes.
- [x] Se puede monitorear el estado de la cola.

### EP11 — API REST


#### EP11-HU1 — Crear API /api/v1.
- **Como:** cliente externo
- **Quiero:** acceder a una API versionada
- **Para:** integrar el sistema de forma estable.

**Criterios de aceptación**
- [x] Todas las rutas están bajo el prefijo /api/v1.
- [x] Las rutas de la API están organizadas bajo el prefijo versionado `/api/v1`.

#### EP11-HU2 — POST /articles.
- **Como:** usuario
- **Quiero:** enviar una noticia mediante este endpoint
- **Para:** iniciar su ingesta.

**Criterios de aceptación**
- [x] Recibe URL o texto de la noticia.
- [x] Retorna el artículo creado.
- [x] Valida los datos de entrada.

#### EP11-HU3 — POST /articles/{article}/analyze.
- **Como:** usuario
- **Quiero:** solicitar el análisis de un artículo mediante este endpoint
- **Para:** iniciar el proceso de verificación.

**Criterios de aceptación**
- [x] Recibe el id del artículo.
- [x] Crea el análisis correspondiente.
- [x] Responde con código 202 Accepted.

#### EP11-HU4 — GET /analyses/{analysis}.
- **Como:** usuario
- **Quiero:** consultar el resultado de un análisis mediante este endpoint
- **Para:** conocer el estado y resultado final.

**Criterios de aceptación**
- [x] Retorna el estado actual del análisis.
- [x] Retorna el resultado completo cuando esté disponible.

#### EP11-HU5 — Crear ArticleResource.
- **Como:** cliente de la API
- **Quiero:** recibir los artículos en un formato consistente
- **Para:** facilitar su consumo.

**Criterios de aceptación**
- [x] El recurso expone título, contenido, fuente y fecha.
- [x] Oculta campos internos no relevantes.

#### EP11-HU6 — Crear SourceResource.
- **Como:** cliente de la API
- **Quiero:** recibir la información de la fuente en un formato consistente
- **Para:** mostrarla en el frontend.

**Criterios de aceptación**
- [x] El recurso expone dominio, nombre y datos de reputación relevantes de la fuente.

#### EP11-HU7 — Crear AnalysisResource.
- **Como:** cliente de la API
- **Quiero:** recibir el análisis en un formato consistente
- **Para:** mostrarlo en el frontend.

**Criterios de aceptación**
- [x] El recurso expone estado, artículo asociado, score y claims relacionados.

#### EP11-HU8 — Crear ScoreResource.
- **Como:** cliente de la API
- **Quiero:** recibir el score de credibilidad en un formato consistente
- **Para:** mostrarlo de forma clara al usuario.

**Criterios de aceptación**
- [x] El recurso expone score final, subscores, veredicto y confidence_score.

#### EP11-HU9 — Crear ModelPredictionResource.
- **Como:** cliente de la API
- **Quiero:** recibir la predicción del modelo BERT en un formato consistente
- **Para:** mostrarla como señal auxiliar.

**Criterios de aceptación**
- [x] El recurso expone etiqueta, probabilidad y modelo utilizado.

#### EP11-HU10 — Implementar rate limiting.
- **Como:** plataforma
- **Quiero:** limitar la cantidad de peticiones por cliente
- **Para:** proteger el sistema de abuso o sobrecarga.

**Criterios de aceptación**
- [x] Se define un límite de peticiones por minuto/hora.
- [x] Se retorna 429 al exceder el límite.
- [x] El límite es configurable.

#### EP11-HU11 — Evitar exposición de errores internos.
- **Como:** plataforma
- **Quiero:** evitar exponer detalles técnicos internos en las respuestas de error
- **Para:** proteger la seguridad del sistema.

**Criterios de aceptación**
- [x] Los errores 5xx no exponen trazas ni mensajes internos.
- [x] Se retorna un mensaje genérico y un código de referencia.

### EP12 — Persistencia y base de datos


#### EP12-HU1 — Crear sources.
- **Como:** sistema
- **Quiero:** una tabla sources
- **Para:** almacenar la información de cada fuente/dominio de noticias.

**Criterios de aceptación**
- [x] Incluye dominio, nombre y datos de reputación.
- [x] Permite relación uno a muchos con articles.

#### EP12-HU2 — Crear articles.
- **Como:** sistema
- **Quiero:** una tabla articles
- **Para:** almacenar el contenido y metadatos de cada noticia ingresada.

**Criterios de aceptación**
- [x] Incluye título, contenido, autor, fecha, URL y hash de deduplicación.
- [x] Se relaciona con sources.

#### EP12-HU3 — Crear analyses.
- **Como:** sistema
- **Quiero:** una tabla analyses
- **Para:** almacenar el estado y resultado de cada proceso de análisis.

**Criterios de aceptación**
- [x] Incluye estado, artículo asociado y timestamps.
- [x] Se relaciona con scores.

#### EP12-HU4 — Crear claims.
- **Como:** sistema
- **Quiero:** una tabla claims
- **Para:** almacenar cada afirmación extraída de un artículo.

**Criterios de aceptación**
- [x] Incluye texto del claim, fingerprint y análisis asociado.

#### EP12-HU5 — Crear claim_verifications.
- **Como:** sistema
- **Quiero:** una tabla claim_verifications
- **Para:** almacenar el resultado de la verificación de cada claim.

**Criterios de aceptación**
- [x] Incluye estado de verificación, claim asociado y resultado de fact-check si existe.

#### EP12-HU6 — Crear evidences.
- **Como:** sistema
- **Quiero:** una tabla evidences
- **Para:** almacenar cada pieza de evidencia encontrada.

**Criterios de aceptación**
- [x] Incluye título, URL, fuente, fecha y tipo de evidencia.

#### EP12-HU7 — Crear verification_evidence.
- **Como:** sistema
- **Quiero:** una tabla pivote verification_evidence
- **Para:** asociar evidencias con verificaciones de claims.

**Criterios de aceptación**
- [x] Permite relación muchos a muchos entre evidences y claim_verifications.

#### EP12-HU8 — Crear scores.
- **Como:** sistema
- **Quiero:** una tabla scores
- **Para:** almacenar el resultado del cálculo de credibilidad de cada análisis.

**Criterios de aceptación**
- [x] Incluye score final, subscores individuales, veredicto, confidence_score y análisis asociado.

#### EP12-HU9 — Crear model_predictions.
- **Como:** sistema
- **Quiero:** una tabla model_predictions
- **Para:** almacenar las predicciones generadas por modelos como BERT.

**Criterios de aceptación**
- [x] Incluye etiqueta, probabilidad, modelo usado y análisis asociado.

#### EP12-HU10 — Agregar metadata JSON.
- **Como:** sistema
- **Quiero:** disponer de campos de metadata en formato JSON en las tablas relevantes
- **Para:** almacenar información flexible sin modificar el esquema constantemente.

**Criterios de aceptación**
- [x] Los campos metadata existen en las tablas clave (analyses, scores).
- [x] Permiten almacenar metadatos adicionales en formato JSON.

#### EP12-HU11 — Configurar PostgreSQL.
- **Como:** equipo de desarrollo
- **Quiero:** configurar PostgreSQL como base de datos del proyecto
- **Para:** garantizar consistencia e integridad de los datos.

**Criterios de aceptación**
- [x] La conexión a PostgreSQL está configurada en el entorno.
- [x] Las migraciones se ejecutan correctamente.
- [x] Se definen los índices necesarios.

### EP13 — Testing y calidad

- **Como:** desarrollador
- **Quiero:** una suite de pruebas automatizadas
- **Para:** garantizar que las diferentes capas continúan funcionando después de cada cambio.

#### EP13-HU1 — Tests de extracción de claims.
- **Como:** desarrollador
- **Quiero:** pruebas automatizadas de la extracción de claims
- **Para:** detectar regresiones en el comportamiento del sistema.

**Criterios de aceptación**
- [x] Se prueban casos con claims válidos.
- [x] Se prueban casos límite (sin claims, contenido vacío).

#### EP13-HU2 — Tests de Gemini Provider.
- **Como:** desarrollador
- **Quiero:** pruebas del proveedor Gemini
- **Para:** validar el manejo de respuestas válidas e inválidas.

**Criterios de aceptación**
- [x] Se prueba una respuesta exitosa.
- [x] Se prueba una respuesta malformada.
- [x] Se usan mocks para no depender de la API real.

#### EP13-HU3 — Tests de BERT.
- **Como:** desarrollador
- **Quiero:** pruebas del proveedor BERT
- **Para:** validar la integración con el microservicio de clasificación.

**Criterios de aceptación**
- [x] Se prueba una respuesta exitosa.
- [x] Se prueba la indisponibilidad del servicio.

#### EP13-HU4 — Tests de Google Fact Check.
- **Como:** desarrollador
- **Quiero:** pruebas del proveedor de Google Fact Check
- **Para:** validar el manejo de resultados y ausencia de resultados.

**Criterios de aceptación**
- [x] Se prueba un caso con resultados.
- [x] Se prueba un caso sin resultados.
- [x] Se prueba un error de la API.

#### EP13-HU5 — Tests de búsqueda.
- **Como:** desarrollador
- **Quiero:** pruebas del servicio de búsqueda de evidencia
- **Para:** validar el comportamiento de Tavily y su fallback a Brave.

**Criterios de aceptación**
- [x] Se prueba el flujo normal con Tavily.
- [x] Se prueba el fallback a Brave.
- [x] Se prueba la indisponibilidad de ambos proveedores.

#### EP13-HU6 — Tests de Source Analysis.
- **Como:** desarrollador
- **Quiero:** pruebas del servicio de análisis de fuentes
- **Para:** validar la clasificación correcta de distintos tipos de dominio.

**Criterios de aceptación**
- [x] Se prueban dominios institucionales, académicos y desconocidos.
- [x] Se valida el cálculo del resultado final.

#### EP13-HU7 — Tests de Gemini Analyst.
- **Como:** desarrollador
- **Quiero:** pruebas del servicio de análisis semántico
- **Para:** validar la construcción del contexto y el manejo de la respuesta.

**Criterios de aceptación**
- [x] Se prueba una síntesis válida.
- [x] Se prueba el manejo de errores y reintentos.

#### EP13-HU8 — Tests de Credibility Score.
- **Como:** desarrollador
- **Quiero:** pruebas del motor de scoring
- **Para:** asegurar que el cálculo sea determinista y reproducible.

**Criterios de aceptación**
- [x] Se prueban distintas combinaciones de subscores.
- [x] Se valida que el mismo input produzca siempre el mismo resultado.

#### EP13-HU9 — Tests de FinalizeAnalysisJob.
- **Como:** desarrollador
- **Quiero:** pruebas del job de finalización
- **Para:** validar que el análisis se cierre correctamente en distintos escenarios.

**Criterios de aceptación**
- [x] Se prueba el cierre exitoso.
- [x] Se prueba el cierre por fallo.

#### EP13-HU10 — Tests del pipeline completo.
- **Como:** desarrollador
- **Quiero:** pruebas de integración de todo el pipeline
- **Para:** validar que las etapas funcionen correctamente en conjunto.

**Criterios de aceptación**
- [x] Se ejecuta el pipeline completo con datos de prueba.
- [x] Se valida el resultado final end-to-end.

#### EP13-HU11 — Factories de modelos.
- **Como:** desarrollador
- **Quiero:** disponer de factories para los modelos principales
- **Para:** facilitar la creación de datos de prueba.

**Criterios de aceptación**
- [x] Existen factories para Article, Analysis, Claim, Evidence, Score, entre otros.

#### EP13-HU12 — Integración opcional con Gemini.
- **Como:** desarrollador
- **Quiero:** poder ejecutar pruebas de integración real con Gemini de forma opcional
- **Para:** validar el comportamiento contra la API real cuando sea necesario.

**Criterios de aceptación**
- [x] Las pruebas de integración real están separadas de las pruebas unitarias.
- [x] Se ejecutan solo bajo una condición o flag explícita.

### EP15 — Estado, reintentos e historial paginado

#### EP15-HU2 — Consultar el estado del análisis
- **Como:** usuario de la aplicación.
- **Quiero:** consultar estado y progreso del análisis.
- **Para:** saber cuándo el resultado está listo.
- **Criterios de aceptación**
  - [x] Un endpoint autenticado devuelve estado, etapa y progreso derivado del análisis.
  - [x] El acceso está limitado al propietario del análisis.
  - [x] El frontend consulta el estado y detiene el sondeo al completarse o fallar.

#### EP15-HU5 — Consultar historial paginado
- **Como:** usuario autenticado.
- **Quiero:** consultar mis artículos y análisis con paginación y filtros.
- **Para:** encontrar resultados anteriores de forma eficiente.
- **Criterios de aceptación**
  - [x] Existen endpoints de listado de artículos y análisis.
  - [x] Los resultados respetan la propiedad del usuario y admiten paginación.
  - [x] El historial muestra el estado/veredicto disponible.

### EP16 — Entorno local y CI

#### EP16-HU1 — Levantar servicios locales con Docker Compose
- **Como:** desarrollador.
- **Quiero:** iniciar dependencias y microservicios en un entorno local reproducible.
- **Para:** desarrollar y probar FactNode localmente.
- **Criterios de aceptación**
  - [x] Compose define PostgreSQL, Redis, ML y OCR para desarrollo.
  - [x] Los servicios se conectan por la configuración local documentada.

#### EP16-HU2 — Validar cambios con GitHub Actions
- **Como:** equipo de desarrollo.
- **Quiero:** ejecutar verificaciones automáticamente en cambios del repositorio.
- **Para:** detectar regresiones antes de integrar cambios.
- **Criterios de aceptación**
  - [x] El workflow valida backend, frontend, servicios Python, contrato OpenAPI y seguridad.
  - [x] La configuración y el badge de CI están documentados en el README.

### EP17 — Aplicación web Angular

#### EP17-HU1 — Estructura de frontend y consumo de API
- **Como:** desarrollador frontend.
- **Quiero:** una SPA organizada con rutas, modelos y servicios HTTP.
- **Para:** consumir la API de Laravel de manera consistente.
- **Criterios de aceptación**
  - [x] La SPA Angular incluye routing, autenticación y tratamiento común de errores.
  - [x] La URL base de API se configura por entorno.

#### EP17-HU2 — Ingresar noticias para analizar
- **Como:** usuario.
- **Quiero:** enviar una noticia por URL o texto.
- **Para:** iniciar su análisis desde la interfaz.
- **Criterios de aceptación**
  - [x] El formulario permite entrada URL/texto y muestra validaciones, carga y errores.
  - [x] La UI se adapta a tamaños de pantalla compatibles.

#### EP17-HU3 — Ver el estado del análisis
- **Como:** usuario.
- **Quiero:** ver si el análisis está en cola, ejecutándose, completado o fallido.
- **Para:** conocer su progreso sin esperar en una petición bloqueante.
- **Criterios de aceptación**
  - [x] Se muestran los estados del ciclo de vida y el progreso disponible.
  - [x] El sondeo termina al llegar a un estado terminal.

#### EP17-HU4 — Consultar el resultado
- **Como:** usuario.
- **Quiero:** ver puntaje, veredicto, confianza, explicación y límites del análisis.
- **Para:** entender cómo interpretar el resultado.
- **Criterios de aceptación**
  - [x] El resultado muestra score, veredicto y explicación.
  - [x] Se indica la cobertura/señales y se admite la abstención por evidencia insuficiente.

#### EP17-HU5 — Revisar claims y verificaciones
- **Como:** usuario.
- **Quiero:** consultar cada afirmación y su estado de evaluación.
- **Para:** identificar qué partes de la noticia tienen respaldo o contradicción.
- **Criterios de aceptación**
  - [x] Se presentan claims y evaluaciones con su estado y razonamiento disponible.
  - [x] Opiniones, predicciones y claims sin evidencia suficiente no se presentan como hechos verificados.

#### EP17-HU6 — Abrir las evidencias
- **Como:** usuario.
- **Quiero:** consultar fuentes y evidencias relacionadas con un claim.
- **Para:** revisar la procedencia del resultado.
- **Criterios de aceptación**
  - [x] La interfaz presenta título, fuente, URL y relación con el claim cuando los datos están disponibles.
  - [x] Las URLs externas se validan antes de ofrecer navegación.

#### EP17-HU7 — Subir una captura seleccionando o arrastrando un archivo
- **Como:** usuario que quiere analizar una noticia visual.
- **Quiero:** seleccionar una imagen o arrastrarla al área de carga.
- **Para:** iniciar la extracción de texto desde la captura.
- **Criterios de aceptación**
  - [x] El área admite selector de archivos y drag-and-drop.
  - [x] Muestra archivo/tamaño y permite retirarlo.
  - [x] Valida formatos admitidos y límite de 5 MB.

#### EP17-HU8 — Mostrar y editar el título del artículo
- **Como:** usuario.
- **Quiero:** conservar y corregir el título de una noticia.
- **Para:** reconocerla en el análisis y en el historial.
- **Criterios de aceptación**
  - [x] El sistema registra la procedencia del título.
  - [x] El usuario puede editarlo con validación de longitud.
  - [x] Un título fijado por el usuario no se sustituye silenciosamente.

#### EP17-HU9 — Consultar privacidad y documentación de API
- **Como:** usuario o desarrollador.
- **Quiero:** consultar información de privacidad y uso de la API.
- **Para:** entender el tratamiento de datos y los contratos disponibles.
- **Criterios de aceptación**
  - [x] La interfaz publica páginas de privacidad y documentación de API.
  - [x] La guía de API describe autenticación, límites y ejemplos.

### EP18 — Autenticación, cuentas y preferencias

#### EP18-HU1 — Crear una cuenta e iniciar sesión
- **Como:** usuario.
- **Quiero:** registrarme e iniciar sesión con credenciales locales.
- **Para:** conservar mi historial personal.
- **Criterios de aceptación**
  - [x] Registro e inicio de sesión emiten tokens Sanctum.
  - [x] Errores de autenticación se responden con códigos controlados.

#### EP18-HU2 — Proteger los recursos por propietario
- **Como:** usuario autenticado.
- **Quiero:** acceder solo a mis artículos, análisis y claves.
- **Para:** proteger mi información.
- **Criterios de aceptación**
  - [x] Las rutas privadas requieren autenticación y autorización por propiedad.
  - [x] Las claves API se almacenan como hash y pueden revocarse.

#### EP18-HU3 — Consultar historial personal
- **Como:** usuario.
- **Quiero:** ver mis análisis anteriores.
- **Para:** recuperar sus resultados.
- **Criterios de aceptación**
  - [x] La página de historial lista y permite abrir los análisis propios.
  - [x] La API pagina resultados y respeta el usuario autenticado.

#### EP18-HU4 — Iniciar sesión o vincular cuenta con Google
- **Como:** usuario.
- **Quiero:** usar Google Identity para acceder o vincular mi cuenta.
- **Para:** gestionar un método de acceso adicional.
- **Criterios de aceptación**
  - [x] El backend verifica firma y claims de la credencial.
  - [x] Una cuenta existente no se vincula automáticamente por coincidencia de correo.
  - [x] Se impide retirar el único método de acceso.

#### EP18-HU5 — Renovar y revocar tokens de sesión
- **Como:** usuario.
- **Quiero:** que mis tokens expiren y se roten al renovarlos.
- **Para:** limitar el uso de credenciales antiguas.
- **Criterios de aceptación**
  - [x] La expiración es configurable y aplicada a tokens web.
  - [x] Refresh rota el token; logout y logout-all revocan tokens.

#### EP18-HU6 — Gestionar preferencias de visualización
- **Como:** usuario.
- **Quiero:** guardar preferencias de lectura y accesibilidad.
- **Para:** adaptar la interfaz a mis necesidades.
- **Criterios de aceptación**
  - [x] El backend valida y persiste valores permitidos.
  - [x] La interfaz aplica contraste, movimiento, interlineado, densidad y tipografía compatibles.

#### EP18-HU7 — Consultar cuotas y borrar mi cuenta
- **Como:** usuario autenticado.
- **Quiero:** conocer mis cuotas y eliminar mi cuenta mediante reautenticación.
- **Para:** controlar el uso y mis datos.
- **Criterios de aceptación**
  - [x] La API informa límites, consumo y reinicio.
  - [x] Las cuotas diarias y concurrentes se aplican a análisis.
  - [x] El borrado requiere reautenticación y elimina los datos propios según las reglas del sistema.

### EP19 — Ingesta de capturas mediante OCR

#### EP19-HU1 — Enviar una captura de noticia
- **Como:** usuario.
- **Quiero:** subir una captura en formato permitido.
- **Para:** obtener el texto noticioso sin transcribirlo manualmente.
- **Criterios de aceptación**
  - [x] El endpoint autenticado acepta multipart con imagen y aplica el límite de tamaño.
  - [x] La interfaz permite seleccionar o arrastrar el archivo.

#### EP19-HU2 — Extraer y seleccionar texto mediante OCR
- **Como:** sistema.
- **Quiero:** extraer líneas y reconocer cuáles pertenecen al contenido de la noticia.
- **Para:** crear un artículo útil a partir de la captura.
- **Criterios de aceptación**
  - [x] PaddleOCR transcribe las líneas de la imagen.
  - [x] La selección de contenido usa las líneas de texto OCR y gestiona fallos de forma controlada.
  - [x] A Gemini se envía texto OCR, no la imagen original.

### EP20 — Perfil de credibilidad de fuentes

#### EP20-HU1 — Consultar perfil de una fuente
- **Como:** usuario autenticado.
- **Quiero:** consultar el perfil histórico disponible de una fuente.
- **Para:** contextualizar el medio que publica una noticia.
- **Criterios de aceptación**
  - [x] La API ofrece lista de fuentes y endpoint de perfil.
  - [x] El perfil utiliza las señales/historial disponibles en la base de datos.
  - [x] Se presenta como contexto, no como prueba de una noticia individual.

### EP23 — Informes PDF y JSON

#### EP23-HU1 — Descargar informe de análisis
- **Como:** usuario autorizado.
- **Quiero:** descargar el análisis completado como PDF o JSON.
- **Para:** conservar o revisar el resultado fuera de la interfaz.
- **Criterios de aceptación**
  - [x] Existen endpoints protegidos para PDF y JSON.
  - [x] Solo se exportan análisis completados con resultado disponible.
  - [x] El informe incluye el puntaje, veredicto, desglose y evidencia disponible.

### EP24 — API pública y documentación

#### EP24-HU1 — Crear y revocar API keys
- **Como:** desarrollador que integra FactNode.
- **Quiero:** administrar claves API independientes de mi sesión web.
- **Para:** autenticar una integración de servidor.
- **Criterios de aceptación**
  - [x] La clave en claro se muestra al crearla y su hash se guarda en el backend.
  - [x] Las claves pueden revocarse y están asociadas a su propietario.

#### EP24-HU2 — Consumir la API pública con límites y uso medido
- **Como:** cliente de API.
- **Quiero:** enviar análisis y consultar resultados bajo cuotas de plan.
- **Para:** integrar FactNode y controlar el consumo.
- **Criterios de aceptación**
  - [x] La API ofrece análisis, estado, informes y uso.
  - [x] Aplica rate limiting y cuotas configurables por plan.
  - [x] Expone uso agregado y errores con respuestas documentadas.

#### EP24-HU3 — Consultar contrato y guía rápida de API
- **Como:** desarrollador.
- **Quiero:** consultar el contrato OpenAPI y ejemplos.
- **Para:** integrar la API sin depender del código interno.
- **Criterios de aceptación**
  - [x] El contrato OpenAPI se valida en CI.
  - [x] Hay documentación de autenticación, rutas, límites y errores.

## Límites del producto documentados

- El puntaje es determinista y explicable, pero no representa una exactitud estadística ni una
  probabilidad calibrada.
- BERT y los resultados de búsqueda son señales auxiliares; el veredicto prioriza fact-checks,
  evidencia por claim y abstención cuando la cobertura no es suficiente.
- La calidad depende de la disponibilidad, cuotas y configuración de proveedores externos.
- El contenido puede ser difícil de extraer desde páginas con paywall o renderizado JavaScript.
- El OCR puede equivocarse; la selección del texto se basa en el resultado del modelo.

## Referencias del repositorio

- [README del proyecto](../../README.md) — arquitectura, ejecución, API y operación local.
- [PROJECT_CONTEXT.md](../../PROJECT_CONTEXT.md) — inventario técnico del estado inspeccionado.
- [Contrato OpenAPI](../../public/api-docs/openapi.yaml) — especificación de la API pública.
- [Workflow de CI](../../.github/workflows/ci.yml) — validaciones automatizadas.
- [Dossier de historias y Planning Poker](../historias-usuario/README.md) — fichas visuales con evidencia de código y estimaciones Fibonacci propuestas para las 164 historias.
