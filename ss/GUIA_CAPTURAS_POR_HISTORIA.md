# Guía de capturas de pantalla por historia de usuario

> Objetivo: mostrar una evidencia visual verificable de que cada historia está implementada.

## Antes de empezar

1. Levanta FactNode:
   - `composer start` o `scripts/start.ps1`.
   - Alternativa manual: `php artisan serve --host=127.0.0.1 --port=8000` y `npm --prefix frontend run start -- --host 127.0.0.1 --port 4200`.
2. Usa una cuenta de prueba propia. No uses datos personales reales ni captures claves/API keys completas.
3. Inicia sesión antes de abrir rutas protegidas.
4. Usa resoluciones consistentes: 1440×1000 para páginas completas y 1920×1080 para escritorio.
5. Oculta datos sensibles: tokens, contraseñas, correos reales y claves completas.
6. Guarda cada archivo como `EPx-HUy.png`, sin textos SVG ni imágenes generadas de código.
7. En la captura debe verse el identificador de la HU, el estado real o el dato producido.

## Reglas de evidencia

- Para historias de frontend: captura la pantalla real de Angular después de realizar la acción.
- Para historias de API: muestra la petición, el código HTTP y el JSON devuelto.
- Para historias de OCR: muestra la captura seleccionada, el texto extraído y el artículo creado.
- Para historias de jobs, scoring o proveedores: usa el resultado final y, si no existe UI, una prueba en terminal o una respuesta JSON real.
- Para historias de base de datos: muestra una consulta real y filas reales.
- Para historias de CI/Docker: captura el estado verde y el nombre exacto del job o contenedor.
- Para Google, Tavily, Brave, Gemini o OpenAI: si no hay cuota o credenciales disponibles, documenta la limitación y captura el mock/test aprobado.

## EP1 — Ingesta y extracción

### EP1-HU1 — Crear endpoint para recepción de URL.

- **Archivo:** `EP1-HU1.png`
- **Tipo de evidencia:** home/API
- **Lugar/acción:** http://127.0.0.1:4200/
- **Cómo capturar:** Enlace/texto/captura o respuesta POST /api/v1/articles.
- **Debes ver en pantalla:** Crear endpoint para recepción de URL..
- **Historia:** Como usuario quiero enviar la URL de una noticia al sistema para que se inicie el proceso de ingesta del artículo..
- **Referencia de implementación:** [`app/Http/Controllers/Api/ArticleController.php`](../../app/Http/Controllers/Api/ArticleController.php) (línea aproximada 89).

### EP1-HU2 — Validar URLs públicas y seguras.

- **Archivo:** `EP1-HU2.png`
- **Tipo de evidencia:** home/API
- **Lugar/acción:** http://127.0.0.1:4200/
- **Cómo capturar:** Enlace/texto/captura o respuesta POST /api/v1/articles.
- **Debes ver en pantalla:** Validar URLs públicas y seguras..
- **Historia:** Como sistema quiero validar que la URL proporcionada sea pública y segura para evitar procesar direcciones internas, maliciosas o inválidas..
- **Referencia de implementación:** [`app/Services/Article/ArticleExtractionService.php`](../../app/Services/Article/ArticleExtractionService.php) (línea aproximada 2).

### EP1-HU3 — Extraer título de la noticia.

- **Archivo:** `EP1-HU3.png`
- **Tipo de evidencia:** home/API
- **Lugar/acción:** http://127.0.0.1:4200/
- **Cómo capturar:** Enlace/texto/captura o respuesta POST /api/v1/articles.
- **Debes ver en pantalla:** Extraer título de la noticia..
- **Historia:** Como sistema de ingesta quiero extraer el título del artículo para identificar la noticia de forma legible..
- **Referencia de implementación:** [`app/Services/Article/ArticleExtractionService.php`](../../app/Services/Article/ArticleExtractionService.php) (línea aproximada 31).

### EP1-HU4 — Extraer contenido principal.

- **Archivo:** `EP1-HU4.png`
- **Tipo de evidencia:** home/API
- **Lugar/acción:** http://127.0.0.1:4200/
- **Cómo capturar:** Enlace/texto/captura o respuesta POST /api/v1/articles.
- **Debes ver en pantalla:** Extraer contenido principal..
- **Historia:** Como sistema de ingesta quiero extraer el contenido principal del artículo para disponer solo del texto relevante de la noticia..
- **Referencia de implementación:** [`app/Services/Article/ArticleExtractionService.php`](../../app/Services/Article/ArticleExtractionService.php) (línea aproximada 1).

### EP1-HU5 — Extraer autor y fecha de publicación.

- **Archivo:** `EP1-HU5.png`
- **Tipo de evidencia:** home/API
- **Lugar/acción:** http://127.0.0.1:4200/
- **Cómo capturar:** Enlace/texto/captura o respuesta POST /api/v1/articles.
- **Debes ver en pantalla:** Extraer autor y fecha de publicación..
- **Historia:** Como sistema de ingesta quiero extraer el autor y la fecha de publicación de la noticia para disponer de metadatos de trazabilidad..
- **Referencia de implementación:** [`app/Services/Article/ArticleExtractionService.php`](../../app/Services/Article/ArticleExtractionService.php) (línea aproximada 1).

### EP1-HU6 — Extraer dominio y URL canónica.

- **Archivo:** `EP1-HU6.png`
- **Tipo de evidencia:** home/API
- **Lugar/acción:** http://127.0.0.1:4200/
- **Cómo capturar:** Enlace/texto/captura o respuesta POST /api/v1/articles.
- **Debes ver en pantalla:** Extraer dominio y URL canónica..
- **Historia:** Como sistema de ingesta quiero extraer el dominio y la URL canónica de la noticia para identificar la fuente real y evitar duplicados por parámetros de URL..
- **Referencia de implementación:** [`app/Services/Article/SafeUrlFetcher.php`](../../app/Services/Article/SafeUrlFetcher.php) (línea aproximada 3).

### EP1-HU7 — Procesar metadatos JSON-LD y Open Graph.

- **Archivo:** `EP1-HU7.png`
- **Tipo de evidencia:** home/API
- **Lugar/acción:** http://127.0.0.1:4200/
- **Cómo capturar:** Enlace/texto/captura o respuesta POST /api/v1/articles.
- **Debes ver en pantalla:** Procesar metadatos JSON-LD y Open Graph..
- **Historia:** Como sistema de ingesta quiero procesar los metadatos estructurados JSON-LD y Open Graph para enriquecer el artículo con información adicional confiable..
- **Referencia de implementación:** [`app/Services/Article/ArticleExtractionService.php`](../../app/Services/Article/ArticleExtractionService.php) (línea aproximada 210).

### EP1-HU8 — Implementar deduplicación mediante SHA-256.

- **Archivo:** `EP1-HU8.png`
- **Tipo de evidencia:** home/API
- **Lugar/acción:** http://127.0.0.1:4200/
- **Cómo capturar:** Enlace/texto/captura o respuesta POST /api/v1/articles.
- **Debes ver en pantalla:** Implementar deduplicación mediante SHA-256..
- **Historia:** Como sistema quiero calcular un hash SHA-256 del contenido del artículo para evitar procesar la misma noticia más de una vez..
- **Referencia de implementación:** [`app/Services/Article/ArticleExtractionService.php`](../../app/Services/Article/ArticleExtractionService.php) (línea aproximada 2).

### EP1-HU9 — Persistir artículo y fuente en PostgreSQL.

- **Archivo:** `EP1-HU9.png`
- **Tipo de evidencia:** home/API
- **Lugar/acción:** http://127.0.0.1:4200/
- **Cómo capturar:** Enlace/texto/captura o respuesta POST /api/v1/articles.
- **Debes ver en pantalla:** Persistir artículo y fuente en PostgreSQL..
- **Historia:** Como sistema quiero guardar el artículo y su fuente en la base de datos para disponer de un registro persistente..
- **Referencia de implementación:** [`app/Services/Article/ArticleExtractionService.php`](../../app/Services/Article/ArticleExtractionService.php) (línea aproximada 1).

### EP1-HU10 — Manejar errores de extracción.

- **Archivo:** `EP1-HU10.png`
- **Tipo de evidencia:** home/API
- **Lugar/acción:** http://127.0.0.1:4200/
- **Cómo capturar:** Enlace/texto/captura o respuesta POST /api/v1/articles.
- **Debes ver en pantalla:** Manejar errores de extracción..
- **Historia:** Como sistema quiero manejar los errores que ocurran durante la extracción para evitar fallos no controlados del pipeline..
- **Referencia de implementación:** [`app/Services/Article/ArticleExtractionService.php`](../../app/Services/Article/ArticleExtractionService.php) (línea aproximada 1).

### EP1-HU11 — Normalizar idioma de artículos.

- **Archivo:** `EP1-HU11.png`
- **Tipo de evidencia:** home/API
- **Lugar/acción:** http://127.0.0.1:4200/
- **Cómo capturar:** Enlace/texto/captura o respuesta POST /api/v1/articles.
- **Debes ver en pantalla:** Normalizar idioma de artículos..
- **Historia:** Como sistema quiero detectar y normalizar el idioma del artículo para procesar correctamente el contenido en etapas posteriores..
- **Referencia de implementación:** [`app/Services/Article/ArticleExtractionService.php`](../../app/Services/Article/ArticleExtractionService.php) (línea aproximada 1).

## EP2 — Ciclo de análisis

### EP2-HU1 — Crear entidad Analysis.

- **Archivo:** `EP2-HU1.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Estado pending/processing/completed o respuesta POST/GET de análisis.
- **Debes ver en pantalla:** Crear entidad Analysis..
- **Historia:** Como sistema quiero disponer de una entidad Analysis para representar el proceso de verificación de un artículo..
- **Referencia de implementación:** [`app/Models/Analysis.php`](../../app/Models/Analysis.php) (línea aproximada 1).

### EP2-HU2 — Asociar análisis con artículo.

- **Archivo:** `EP2-HU2.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Estado pending/processing/completed o respuesta POST/GET de análisis.
- **Debes ver en pantalla:** Asociar análisis con artículo..
- **Historia:** Como sistema quiero asociar cada análisis con su artículo correspondiente para mantener la trazabilidad del proceso..
- **Referencia de implementación:** [`app/Models/Analysis.php`](../../app/Models/Analysis.php) (línea aproximada 14).

### EP2-HU3 — Implementar estados pending, processing, completed y failed.

- **Archivo:** `EP2-HU3.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Estado pending/processing/completed o respuesta POST/GET de análisis.
- **Debes ver en pantalla:** Implementar estados pending, processing, completed y failed..
- **Historia:** Como sistema quiero gestionar el ciclo de vida del análisis mediante estados para reflejar su progreso en todo momento..
- **Referencia de implementación:** [`frontend/src/app/core/labels.ts`](../../frontend/src/app/core/labels.ts) (línea aproximada 26).

### EP2-HU4 — Evitar análisis duplicados.

- **Archivo:** `EP2-HU4.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Estado pending/processing/completed o respuesta POST/GET de análisis.
- **Debes ver en pantalla:** Evitar análisis duplicados..
- **Historia:** Como sistema quiero evitar iniciar un nuevo análisis si ya existe uno en curso para el mismo artículo para no desperdiciar recursos de cómputo..
- **Referencia de implementación:** [`app/Http/Controllers/Api/PublicAnalysisController.php`](../../app/Http/Controllers/Api/PublicAnalysisController.php) (línea aproximada 21).

### EP2-HU5 — Crear endpoint POST /articles/{article}/analyze.

- **Archivo:** `EP2-HU5.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Estado pending/processing/completed o respuesta POST/GET de análisis.
- **Debes ver en pantalla:** Crear endpoint POST /articles/{article}/analyze..
- **Historia:** Como usuario quiero solicitar el análisis de un artículo ya ingresado para iniciar su proceso de verificación..
- **Referencia de implementación:** [`app/Jobs/AnalyzeArticleJob.php`](../../app/Jobs/AnalyzeArticleJob.php) (línea aproximada 11).

### EP2-HU6 — Implementar respuesta 202 Accepted.

- **Archivo:** `EP2-HU6.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Estado pending/processing/completed o respuesta POST/GET de análisis.
- **Debes ver en pantalla:** Implementar respuesta 202 Accepted..
- **Historia:** Como frontend quiero recibir una respuesta inmediata al solicitar un análisis para saber que la solicitud fue aceptada sin esperar el resultado completo..
- **Referencia de implementación:** [`app/Http/Controllers/Api/PublicAnalysisController.php`](../../app/Http/Controllers/Api/PublicAnalysisController.php) (línea aproximada 36).

### EP2-HU7 — Implementar consulta del análisis.

- **Archivo:** `EP2-HU7.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Estado pending/processing/completed o respuesta POST/GET de análisis.
- **Debes ver en pantalla:** Implementar consulta del análisis..
- **Historia:** Como usuario quiero consultar el resultado de un análisis para conocer su estado y resultado final..
- **Referencia de implementación:** [`app/Http/Controllers/Api/PublicAnalysisController.php`](../../app/Http/Controllers/Api/PublicAnalysisController.php) (línea aproximada 21).

### EP2-HU8 — Manejar errores sin exponer información interna.

- **Archivo:** `EP2-HU8.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Estado pending/processing/completed o respuesta POST/GET de análisis.
- **Debes ver en pantalla:** Manejar errores sin exponer información interna..
- **Historia:** Como sistema quiero manejar los errores del proceso de análisis de forma segura para no exponer detalles internos sensibles al usuario..
- **Referencia de implementación:** [`app/Services/AI/Providers/GeminiAnalystProvider.php`](../../app/Services/AI/Providers/GeminiAnalystProvider.php) (línea aproximada 325).

## EP3 — Extracción de claims

### EP3-HU1 — Crear modelo Claim.

- **Archivo:** `EP3-HU1.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Claims, entidades, fechas, cifras, lugares y su JSON asociado.
- **Debes ver en pantalla:** Crear modelo Claim..
- **Historia:** Como sistema quiero disponer de un modelo Claim para representar cada afirmación verificable extraída de una noticia..
- **Referencia de implementación:** [`app/Models/Claim.php`](../../app/Models/Claim.php) (línea aproximada 1).

### EP3-HU2 — Crear AiProviderInterface.

- **Archivo:** `EP3-HU2.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Claims, entidades, fechas, cifras, lugares y su JSON asociado.
- **Debes ver en pantalla:** Crear AiProviderInterface..
- **Historia:** Como desarrollador quiero definir una interfaz común para proveedores de IA para poder intercambiar proveedores sin afectar el resto del sistema..
- **Referencia de implementación:** [`app/Contracts/AiProviderInterface.php`](../../app/Contracts/AiProviderInterface.php) (línea aproximada 1).

### EP3-HU3 — Implementar GeminiProvider.

- **Archivo:** `EP3-HU3.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Claims, entidades, fechas, cifras, lugares y su JSON asociado.
- **Debes ver en pantalla:** Implementar GeminiProvider..
- **Historia:** Como sistema quiero implementar un proveedor basado en Gemini para extraer los claims de una noticia usando IA generativa..
- **Referencia de implementación:** [`app/Services/AI/Providers/GeminiAnalystProvider.php`](../../app/Services/AI/Providers/GeminiAnalystProvider.php) (línea aproximada 61).

### EP3-HU4 — Implementar Structured Outputs mediante JSON Schema.

- **Archivo:** `EP3-HU4.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Claims, entidades, fechas, cifras, lugares y su JSON asociado.
- **Debes ver en pantalla:** Implementar Structured Outputs mediante JSON Schema..
- **Historia:** Como sistema quiero forzar que la respuesta de Gemini siga un esquema JSON definido para garantizar respuestas parseables y consistentes..
- **Referencia de implementación:** [`app/Services/Verification/ClaimExtractionService.php`](../../app/Services/Verification/ClaimExtractionService.php) (línea aproximada 28).

### EP3-HU5 — Extraer claims principales.

- **Archivo:** `EP3-HU5.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Claims, entidades, fechas, cifras, lugares y su JSON asociado.
- **Debes ver en pantalla:** Extraer claims principales..
- **Historia:** Como sistema quiero identificar las afirmaciones verificables principales del artículo para analizarlas individualmente..
- **Referencia de implementación:** [`app/Jobs/ExtractClaimsJob.php`](../../app/Jobs/ExtractClaimsJob.php) (línea aproximada 25).

### EP3-HU6 — Extraer entidades.

- **Archivo:** `EP3-HU6.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Claims, entidades, fechas, cifras, lugares y su JSON asociado.
- **Debes ver en pantalla:** Extraer entidades..
- **Historia:** Como sistema quiero identificar las entidades mencionadas en cada claim (personas, organizaciones, lugares) para enriquecer el contexto de verificación..
- **Referencia de implementación:** [`app/Services/Verification/ClaimExtractionService.php`](../../app/Services/Verification/ClaimExtractionService.php) (línea aproximada 4).

### EP3-HU7 — Extraer fechas, cifras y lugares.

- **Archivo:** `EP3-HU7.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Claims, entidades, fechas, cifras, lugares y su JSON asociado.
- **Debes ver en pantalla:** Extraer fechas, cifras y lugares..
- **Historia:** Como sistema quiero extraer fechas, cifras y lugares mencionados en cada claim para facilitar su verificación posterior..
- **Referencia de implementación:** [`app/Services/Verification/ClaimExtractionService.php`](../../app/Services/Verification/ClaimExtractionService.php) (línea aproximada 4).

### EP3-HU8 — Detectar posibles red flags.

- **Archivo:** `EP3-HU8.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Claims, entidades, fechas, cifras, lugares y su JSON asociado.
- **Debes ver en pantalla:** Detectar posibles red flags..
- **Historia:** Como sistema quiero detectar señales de alerta en el contenido (lenguaje sensacionalista, afirmaciones extremas) para incorporarlas como contexto adicional del análisis..
- **Referencia de implementación:** [`app/Services/Verification/ClaimExtractionService.php`](../../app/Services/Verification/ClaimExtractionService.php) (línea aproximada 45).

### EP3-HU9 — Validar respuesta de Gemini.

- **Archivo:** `EP3-HU9.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Claims, entidades, fechas, cifras, lugares y su JSON asociado.
- **Debes ver en pantalla:** Validar respuesta de Gemini..
- **Historia:** Como sistema quiero validar la respuesta recibida de Gemini antes de usarla para evitar procesar datos malformados o incompletos..
- **Referencia de implementación:** [`app/Services/Verification/ClaimExtractionService.php`](../../app/Services/Verification/ClaimExtractionService.php) (línea aproximada 28).

### EP3-HU10 — Deduplicar claims mediante fingerprint.

- **Archivo:** `EP3-HU10.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Claims, entidades, fechas, cifras, lugares y su JSON asociado.
- **Debes ver en pantalla:** Deduplicar claims mediante fingerprint..
- **Historia:** Como sistema quiero generar un fingerprint de cada claim para evitar procesar afirmaciones duplicadas o muy similares..
- **Referencia de implementación:** [`app/Services/Verification/ClaimExtractionService.php`](../../app/Services/Verification/ClaimExtractionService.php) (línea aproximada 72).

### EP3-HU11 — Persistir claims de forma idempotente.

- **Archivo:** `EP3-HU11.png`
- **Tipo de evidencia:** resultado/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Claims, entidades, fechas, cifras, lugares y su JSON asociado.
- **Debes ver en pantalla:** Persistir claims de forma idempotente..
- **Historia:** Como sistema quiero persistir los claims de forma idempotente para que los reintentos del proceso no generen registros duplicados..
- **Referencia de implementación:** [`app/Jobs/ExtractClaimsJob.php`](../../app/Jobs/ExtractClaimsJob.php) (línea aproximada 122).

## EP4 — Clasificador BERT

### EP4-HU1 — Crear ClassifierProviderInterface.

- **Archivo:** `EP4-HU1.png`
- **Tipo de evidencia:** resultado/servicio
- **Lugar/acción:** http://127.0.0.1:8001/health y GET /docs
- **Cómo capturar:** Salud del microservicio BERT, clasificación y modelo_prediction.
- **Debes ver en pantalla:** Crear ClassifierProviderInterface..
- **Historia:** Como desarrollador quiero definir una interfaz para proveedores de clasificación para desacoplar el sistema del modelo específico utilizado..
- **Referencia de implementación:** [`app/Contracts/ClassifierProviderInterface.php`](../../app/Contracts/ClassifierProviderInterface.php) (línea aproximada 1).

### EP4-HU2 — Crear ClassificationResult.

- **Archivo:** `EP4-HU2.png`
- **Tipo de evidencia:** resultado/servicio
- **Lugar/acción:** http://127.0.0.1:8001/health y GET /docs
- **Cómo capturar:** Salud del microservicio BERT, clasificación y modelo_prediction.
- **Debes ver en pantalla:** Crear ClassificationResult..
- **Historia:** Como sistema quiero representar el resultado de una clasificación de forma estructurada para almacenarlo y reutilizarlo en el scoring..
- **Referencia de implementación:** [`app/Services/AI/DTO/ClassificationResult.php`](../../app/Services/AI/DTO/ClassificationResult.php) (línea aproximada 1).

### EP4-HU3 — Implementar BertFakeNewsProvider.

- **Archivo:** `EP4-HU3.png`
- **Tipo de evidencia:** resultado/servicio
- **Lugar/acción:** http://127.0.0.1:8001/health y GET /docs
- **Cómo capturar:** Salud del microservicio BERT, clasificación y modelo_prediction.
- **Debes ver en pantalla:** Implementar BertFakeNewsProvider..
- **Historia:** Como sistema quiero implementar un proveedor que use un modelo BERT especializado en fake news en español para obtener una señal estadística sobre la noticia..
- **Referencia de implementación:** [`app/Services/AI/Providers/BertFakeNewsProvider.php`](../../app/Services/AI/Providers/BertFakeNewsProvider.php) (línea aproximada 1).

### EP4-HU4 — Crear microservicio Python.

- **Archivo:** `EP4-HU4.png`
- **Tipo de evidencia:** resultado/servicio
- **Lugar/acción:** http://127.0.0.1:8001/health y GET /docs
- **Cómo capturar:** Salud del microservicio BERT, clasificación y modelo_prediction.
- **Debes ver en pantalla:** Crear microservicio Python..
- **Historia:** Como equipo de desarrollo quiero un microservicio independiente en Python para ejecutar el modelo de clasificación de forma aislada..
- **Referencia de implementación:** [`app/Contracts/ClassifierProviderInterface.php`](../../app/Contracts/ClassifierProviderInterface.php) (línea aproximada 1).

### EP4-HU5 — Integrar FastAPI.

- **Archivo:** `EP4-HU5.png`
- **Tipo de evidencia:** resultado/servicio
- **Lugar/acción:** http://127.0.0.1:8001/health y GET /docs
- **Cómo capturar:** Salud del microservicio BERT, clasificación y modelo_prediction.
- **Debes ver en pantalla:** Integrar FastAPI..
- **Historia:** Como desarrollador quiero exponer el microservicio mediante FastAPI para ofrecer una API HTTP simple y documentada..
- **Referencia de implementación:** [`frontend/src/app/pages/api-docs.ts`](../../frontend/src/app/pages/api-docs.ts) (línea aproximada 25).

### EP4-HU6 — Integrar Transformers.

- **Archivo:** `EP4-HU6.png`
- **Tipo de evidencia:** resultado/servicio
- **Lugar/acción:** http://127.0.0.1:8001/health y GET /docs
- **Cómo capturar:** Salud del microservicio BERT, clasificación y modelo_prediction.
- **Debes ver en pantalla:** Integrar Transformers..
- **Historia:** Como desarrollador quiero utilizar la librería Transformers para cargar el modelo BERT para ejecutar la clasificación de texto..
- **Referencia de implementación:** [`app/Contracts/ClassifierProviderInterface.php`](../../app/Contracts/ClassifierProviderInterface.php) (línea aproximada 1).

### EP4-HU7 — Implementar endpoint /classify.

- **Archivo:** `EP4-HU7.png`
- **Tipo de evidencia:** resultado/servicio
- **Lugar/acción:** http://127.0.0.1:8001/health y GET /docs
- **Cómo capturar:** Abre http://127.0.0.1:8001/docs y prueba POST /classify con texto visible.
- **Debes ver en pantalla:** Implementar endpoint /classify..
- **Historia:** Como backend Laravel quiero enviar un texto al endpoint /classify para obtener una predicción de autenticidad..
- **Referencia de implementación:** [`app/Jobs/ClassifyArticleJob.php`](../../app/Jobs/ClassifyArticleJob.php) (línea aproximada 3).

### EP4-HU8 — Crear ClassifyArticleJob.

- **Archivo:** `EP4-HU8.png`
- **Tipo de evidencia:** resultado/servicio
- **Lugar/acción:** http://127.0.0.1:8001/health y GET /docs
- **Cómo capturar:** Salud del microservicio BERT, clasificación y modelo_prediction.
- **Debes ver en pantalla:** Crear ClassifyArticleJob..
- **Historia:** Como sistema quiero ejecutar la clasificación BERT como un job asíncrono para no bloquear el pipeline principal..
- **Referencia de implementación:** [`app/Jobs/ClassifyArticleJob.php`](../../app/Jobs/ClassifyArticleJob.php) (línea aproximada 79).

### EP4-HU9 — Persistir ModelPrediction.

- **Archivo:** `EP4-HU9.png`
- **Tipo de evidencia:** resultado/servicio
- **Lugar/acción:** http://127.0.0.1:8001/health y GET /docs
- **Cómo capturar:** Salud del microservicio BERT, clasificación y modelo_prediction.
- **Debes ver en pantalla:** Persistir ModelPrediction..
- **Historia:** Como sistema quiero almacenar el resultado de la clasificación BERT para poder auditar y reutilizar la predicción..
- **Referencia de implementación:** [`app/Http/Resources/ModelPredictionResource.php`](../../app/Http/Resources/ModelPredictionResource.php) (línea aproximada 1).

### EP4-HU10 — Ejecutar BERT en paralelo con extracción de claims.

- **Archivo:** `EP4-HU10.png`
- **Tipo de evidencia:** resultado/servicio
- **Lugar/acción:** http://127.0.0.1:8001/health y GET /docs
- **Cómo capturar:** Salud del microservicio BERT, clasificación y modelo_prediction.
- **Debes ver en pantalla:** Ejecutar BERT en paralelo con extracción de claims..
- **Historia:** Como sistema quiero ejecutar la clasificación BERT en paralelo con la extracción de claims para reducir el tiempo total del pipeline..
- **Referencia de implementación:** [`app/Services/AI/Providers/GeminiAnalystProvider.php`](../../app/Services/AI/Providers/GeminiAnalystProvider.php) (línea aproximada 303).

## EP5 — Google Fact Check

### EP5-HU1 — Crear FactCheckProviderInterface.

- **Archivo:** `EP5-HU1.png`
- **Tipo de evidencia:** resultado/fact-check
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Fact-check, publisher, rating, URL y asociación con claim.
- **Debes ver en pantalla:** Crear FactCheckProviderInterface..
- **Historia:** Como desarrollador quiero definir una interfaz para proveedores de fact-checking para poder integrar distintas fuentes de verificación..
- **Referencia de implementación:** [`app/Contracts/FactCheck/FactCheckProviderInterface.php`](../../app/Contracts/FactCheck/FactCheckProviderInterface.php) (línea aproximada 1).

### EP5-HU2 — Implementar GoogleFactCheckProvider.

- **Archivo:** `EP5-HU2.png`
- **Tipo de evidencia:** resultado/fact-check
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Fact-check, publisher, rating, URL y asociación con claim.
- **Debes ver en pantalla:** Implementar GoogleFactCheckProvider..
- **Historia:** Como sistema quiero consultar la API de Google Fact Check para encontrar verificaciones previas sobre un claim..
- **Referencia de implementación:** [`app/Services/FactCheck/GoogleFactCheckProvider.php`](../../app/Services/FactCheck/GoogleFactCheckProvider.php) (línea aproximada 1).

### EP5-HU3 — Crear FactCheckRatingNormalizer.

- **Archivo:** `EP5-HU3.png`
- **Tipo de evidencia:** resultado/fact-check
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Fact-check, publisher, rating, URL y asociación con claim.
- **Debes ver en pantalla:** Crear FactCheckRatingNormalizer..
- **Historia:** Como sistema quiero normalizar los ratings textuales de distintos fact-checkers para poder compararlos de forma consistente..
- **Referencia de implementación:** [`app/Services/FactCheck/FactCheckRatingNormalizer.php`](../../app/Services/FactCheck/FactCheckRatingNormalizer.php) (línea aproximada 1).

### EP5-HU4 — Crear FactCheckService.

- **Archivo:** `EP5-HU4.png`
- **Tipo de evidencia:** resultado/fact-check
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Fact-check, publisher, rating, URL y asociación con claim.
- **Debes ver en pantalla:** Crear FactCheckService..
- **Historia:** Como sistema quiero centralizar la lógica de fact-checking en un servicio para coordinar la búsqueda y normalización de resultados..
- **Referencia de implementación:** [`app/Services/FactCheck/FactCheckService.php`](../../app/Services/FactCheck/FactCheckService.php) (línea aproximada 9).

### EP5-HU5 — Crear VerifyClaimJob.

- **Archivo:** `EP5-HU5.png`
- **Tipo de evidencia:** resultado/fact-check
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Fact-check, publisher, rating, URL y asociación con claim.
- **Debes ver en pantalla:** Crear VerifyClaimJob..
- **Historia:** Como sistema quiero ejecutar la verificación de cada claim como un job asíncrono para procesar múltiples claims sin bloquear el pipeline..
- **Referencia de implementación:** [`app/Jobs/VerifyClaimJob.php`](../../app/Jobs/VerifyClaimJob.php) (línea aproximada 20).

### EP5-HU6 — Buscar cada claim relevante.

- **Archivo:** `EP5-HU6.png`
- **Tipo de evidencia:** resultado/fact-check
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Fact-check, publisher, rating, URL y asociación con claim.
- **Debes ver en pantalla:** Buscar cada claim relevante..
- **Historia:** Como sistema quiero buscar fact-checks para cada claim identificado para maximizar la cobertura de verificación del artículo..
- **Referencia de implementación:** [`app/Jobs/VerifyClaimJob.php`](../../app/Jobs/VerifyClaimJob.php) (línea aproximada 15).

### EP5-HU7 — Persistir publisher y URL.

- **Archivo:** `EP5-HU7.png`
- **Tipo de evidencia:** resultado/fact-check
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Fact-check, publisher, rating, URL y asociación con claim.
- **Debes ver en pantalla:** Persistir publisher y URL..
- **Historia:** Como sistema quiero almacenar el publisher y la URL del fact-check encontrado para que el usuario pueda consultar la fuente original..
- **Referencia de implementación:** [`app/Services/FactCheck/FactCheckService.php`](../../app/Services/FactCheck/FactCheckService.php) (línea aproximada 78).

### EP5-HU8 — Persistir rating textual.

- **Archivo:** `EP5-HU8.png`
- **Tipo de evidencia:** resultado/fact-check
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Fact-check, publisher, rating, URL y asociación con claim.
- **Debes ver en pantalla:** Persistir rating textual..
- **Historia:** Como sistema quiero almacenar el rating original del fact-check para conservar la evaluación exacta del verificador..
- **Referencia de implementación:** [`app/Services/FactCheck/FactCheckRatingNormalizer.php`](../../app/Services/FactCheck/FactCheckRatingNormalizer.php) (línea aproximada 1).

### EP5-HU9 — Asociar fact-check con evidencia.

- **Archivo:** `EP5-HU9.png`
- **Tipo de evidencia:** resultado/fact-check
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Fact-check, publisher, rating, URL y asociación con claim.
- **Debes ver en pantalla:** Asociar fact-check con evidencia..
- **Historia:** Como sistema quiero vincular cada fact-check encontrado como una pieza de evidencia para incorporarlo al análisis global del claim..
- **Referencia de implementación:** [`app/Contracts/FactCheck/FactCheckProviderInterface.php`](../../app/Contracts/FactCheck/FactCheckProviderInterface.php) (línea aproximada 1).

### EP5-HU10 — Continuar el pipeline cuando Google no encuentre resultados.

- **Archivo:** `EP5-HU10.png`
- **Tipo de evidencia:** resultado/fact-check
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Fact-check, publisher, rating, URL y asociación con claim.
- **Debes ver en pantalla:** Continuar el pipeline cuando Google no encuentre resultados..
- **Historia:** Como sistema quiero continuar el proceso de análisis aunque no se encuentren fact-checks para no bloquear el pipeline por falta de resultados externos..
- **Referencia de implementación:** [`app/Services/FactCheck/GoogleFactCheckProvider.php`](../../app/Services/FactCheck/GoogleFactCheckProvider.php) (línea aproximada 61).

## EP6 — Búsqueda de evidencia

### EP6-HU1 — Crear SearchProviderInterface.

- **Archivo:** `EP6-HU1.png`
- **Tipo de evidencia:** fuentes/evidencias
- **Lugar/acción:** http://127.0.0.1:4200/fuentes o /analisis/{id}
- **Cómo capturar:** Lista de evidencias, URL, dominio y relación con el claim.
- **Debes ver en pantalla:** Crear SearchProviderInterface..
- **Historia:** Como desarrollador quiero definir una interfaz común para proveedores de búsqueda web para poder alternar entre proveedores..
- **Referencia de implementación:** [`app/Contracts/Search/SearchProviderInterface.php`](../../app/Contracts/Search/SearchProviderInterface.php) (línea aproximada 1).

### EP6-HU2 — Implementar Tavily.

- **Archivo:** `EP6-HU2.png`
- **Tipo de evidencia:** fuentes/evidencias
- **Lugar/acción:** http://127.0.0.1:4200/fuentes o /analisis/{id}
- **Cómo capturar:** Lista de evidencias, URL, dominio y relación con el claim.
- **Debes ver en pantalla:** Implementar Tavily..
- **Historia:** Como sistema quiero utilizar Tavily como proveedor principal de búsqueda para obtener evidencia web relevante sobre cada claim..
- **Referencia de implementación:** [`app/Services/Search/TavilySearchProvider.php`](../../app/Services/Search/TavilySearchProvider.php) (línea aproximada 2).

### EP6-HU3 — Implementar Brave como fallback.

- **Archivo:** `EP6-HU3.png`
- **Tipo de evidencia:** fuentes/evidencias
- **Lugar/acción:** http://127.0.0.1:4200/fuentes o /analisis/{id}
- **Cómo capturar:** Lista de evidencias, URL, dominio y relación con el claim.
- **Debes ver en pantalla:** Implementar Brave como fallback..
- **Historia:** Como sistema quiero utilizar Brave Search como proveedor alternativo para garantizar disponibilidad si Tavily falla..
- **Referencia de implementación:** [`app/Services/Search/BraveSearchProvider.php`](../../app/Services/Search/BraveSearchProvider.php) (línea aproximada 1).

### EP6-HU4 — Crear EvidenceSearchService.

- **Archivo:** `EP6-HU4.png`
- **Tipo de evidencia:** fuentes/evidencias
- **Lugar/acción:** http://127.0.0.1:4200/fuentes o /analisis/{id}
- **Cómo capturar:** Lista de evidencias, URL, dominio y relación con el claim.
- **Debes ver en pantalla:** Crear EvidenceSearchService..
- **Historia:** Como sistema quiero centralizar la lógica de búsqueda de evidencia para coordinar el uso de los distintos proveedores..
- **Referencia de implementación:** [`app/Services/Search/EvidenceSearchService.php`](../../app/Services/Search/EvidenceSearchService.php) (línea aproximada 1).

### EP6-HU5 — Crear SearchClaimEvidenceJob.

- **Archivo:** `EP6-HU5.png`
- **Tipo de evidencia:** fuentes/evidencias
- **Lugar/acción:** http://127.0.0.1:4200/fuentes o /analisis/{id}
- **Cómo capturar:** Lista de evidencias, URL, dominio y relación con el claim.
- **Debes ver en pantalla:** Crear SearchClaimEvidenceJob..
- **Historia:** Como sistema quiero ejecutar la búsqueda de evidencia por claim como un job asíncrono para procesar múltiples claims en paralelo..
- **Referencia de implementación:** [`app/Jobs/SearchClaimEvidenceJob.php`](../../app/Jobs/SearchClaimEvidenceJob.php) (línea aproximada 19).

### EP6-HU6 — Buscar evidencia por claim.

- **Archivo:** `EP6-HU6.png`
- **Tipo de evidencia:** fuentes/evidencias
- **Lugar/acción:** http://127.0.0.1:4200/fuentes o /analisis/{id}
- **Cómo capturar:** Lista de evidencias, URL, dominio y relación con el claim.
- **Debes ver en pantalla:** Buscar evidencia por claim..
- **Historia:** Como sistema quiero generar una búsqueda específica para cada claim para obtener fuentes relevantes y actuales..
- **Referencia de implementación:** [`app/Jobs/SearchClaimEvidenceJob.php`](../../app/Jobs/SearchClaimEvidenceJob.php) (línea aproximada 2).

### EP6-HU7 — Deduplicar resultados.

- **Archivo:** `EP6-HU7.png`
- **Tipo de evidencia:** fuentes/evidencias
- **Lugar/acción:** http://127.0.0.1:4200/fuentes o /analisis/{id}
- **Cómo capturar:** Lista de evidencias, URL, dominio y relación con el claim.
- **Debes ver en pantalla:** Deduplicar resultados..
- **Historia:** Como sistema quiero eliminar resultados duplicados de la búsqueda para evitar evidencia redundante..
- **Referencia de implementación:** [`app/Contracts/Search/SearchProviderInterface.php`](../../app/Contracts/Search/SearchProviderInterface.php) (línea aproximada 1).

### EP6-HU8 — Persistir evidencias.

- **Archivo:** `EP6-HU8.png`
- **Tipo de evidencia:** fuentes/evidencias
- **Lugar/acción:** http://127.0.0.1:4200/fuentes o /analisis/{id}
- **Cómo capturar:** Lista de evidencias, URL, dominio y relación con el claim.
- **Debes ver en pantalla:** Persistir evidencias..
- **Historia:** Como sistema quiero almacenar las evidencias encontradas para poder auditar y reutilizar los resultados de búsqueda..
- **Referencia de implementación:** [`app/Services/Search/EvidenceSearchService.php`](../../app/Services/Search/EvidenceSearchService.php) (línea aproximada 39).

### EP6-HU9 — Asociar evidencias con verificaciones.

- **Archivo:** `EP6-HU9.png`
- **Tipo de evidencia:** fuentes/evidencias
- **Lugar/acción:** http://127.0.0.1:4200/fuentes o /analisis/{id}
- **Cómo capturar:** Lista de evidencias, URL, dominio y relación con el claim.
- **Debes ver en pantalla:** Asociar evidencias con verificaciones..
- **Historia:** Como sistema quiero vincular cada evidencia con la verificación del claim correspondiente para mantener la trazabilidad del análisis..
- **Referencia de implementación:** [`app/Services/AI/Providers/GeminiAnalystProvider.php`](../../app/Services/AI/Providers/GeminiAnalystProvider.php) (línea aproximada 294).

### EP6-HU10 — Manejar indisponibilidad de proveedores.

- **Archivo:** `EP6-HU10.png`
- **Tipo de evidencia:** fuentes/evidencias
- **Lugar/acción:** http://127.0.0.1:4200/fuentes o /analisis/{id}
- **Cómo capturar:** Lista de evidencias, URL, dominio y relación con el claim.
- **Debes ver en pantalla:** Manejar indisponibilidad de proveedores..
- **Historia:** Como sistema quiero manejar los casos en que ningún proveedor de búsqueda esté disponible para que el pipeline continúe de forma controlada..
- **Referencia de implementación:** [`app/Services/AI/Providers/GeminiAnalystProvider.php`](../../app/Services/AI/Providers/GeminiAnalystProvider.php) (línea aproximada 303).

## EP7 — Análisis de fuentes

### EP7-HU1 — Crear SourceAnalysisService.

- **Archivo:** `EP7-HU1.png`
- **Tipo de evidencia:** fuentes
- **Lugar/acción:** http://127.0.0.1:4200/fuentes
- **Cómo capturar:** Perfil y señales de reputación institucional, académica o fact-checker.
- **Debes ver en pantalla:** Crear SourceAnalysisService..
- **Historia:** Como sistema quiero disponer de un servicio dedicado al análisis de fuentes para evaluar la calidad de cada fuente utilizada como evidencia..
- **Referencia de implementación:** [`app/Services/Source/SourceAnalysisService.php`](../../app/Services/Source/SourceAnalysisService.php) (línea aproximada 1).

### EP7-HU2 — Crear SourceAnalysisResult.

- **Archivo:** `EP7-HU2.png`
- **Tipo de evidencia:** fuentes
- **Lugar/acción:** http://127.0.0.1:4200/fuentes
- **Cómo capturar:** Perfil y señales de reputación institucional, académica o fact-checker.
- **Debes ver en pantalla:** Crear SourceAnalysisResult..
- **Historia:** Como sistema quiero representar el resultado del análisis de fuente de forma estructurada para incorporarlo al scoring general..
- **Referencia de implementación:** [`app/Services/Source/SourceAnalysisService.php`](../../app/Services/Source/SourceAnalysisService.php) (línea aproximada 73).

### EP7-HU3 — Detectar dominios institucionales.

- **Archivo:** `EP7-HU3.png`
- **Tipo de evidencia:** fuentes
- **Lugar/acción:** http://127.0.0.1:4200/fuentes
- **Cómo capturar:** Perfil y señales de reputación institucional, académica o fact-checker.
- **Debes ver en pantalla:** Detectar dominios institucionales..
- **Historia:** Como sistema quiero identificar si una fuente pertenece a una institución oficial (gobierno, organismos) para ponderar su fiabilidad..
- **Referencia de implementación:** [`app/Services/Source/SourceAnalysisService.php`](../../app/Services/Source/SourceAnalysisService.php) (línea aproximada 73).

### EP7-HU4 — Identificar fuentes académicas.

- **Archivo:** `EP7-HU4.png`
- **Tipo de evidencia:** fuentes
- **Lugar/acción:** http://127.0.0.1:4200/fuentes
- **Cómo capturar:** Perfil y señales de reputación institucional, académica o fact-checker.
- **Debes ver en pantalla:** Identificar fuentes académicas..
- **Historia:** Como sistema quiero identificar si una fuente es de origen académico para valorar su rigor y fiabilidad..
- **Referencia de implementación:** [`app/Services/Source/SourceAnalysisService.php`](../../app/Services/Source/SourceAnalysisService.php) (línea aproximada 73).

### EP7-HU5 — Reconocer fact-checkers acreditados.

- **Archivo:** `EP7-HU5.png`
- **Tipo de evidencia:** fuentes
- **Lugar/acción:** http://127.0.0.1:4200/fuentes
- **Cómo capturar:** Perfil y señales de reputación institucional, académica o fact-checker.
- **Debes ver en pantalla:** Reconocer fact-checkers acreditados..
- **Historia:** Como sistema quiero identificar si una fuente corresponde a un verificador de hechos acreditado para otorgarle mayor peso en el análisis..
- **Referencia de implementación:** [`app/Services/Source/SourceAnalysisService.php`](../../app/Services/Source/SourceAnalysisService.php) (línea aproximada 4).

### EP7-HU6 — Utilizar reputación configurada de fuentes.

- **Archivo:** `EP7-HU6.png`
- **Tipo de evidencia:** fuentes
- **Lugar/acción:** http://127.0.0.1:4200/fuentes
- **Cómo capturar:** Perfil y señales de reputación institucional, académica o fact-checker.
- **Debes ver en pantalla:** Utilizar reputación configurada de fuentes..
- **Historia:** Como sistema quiero aplicar una reputación configurable por fuente para ajustar la evaluación según criterios definidos por el equipo..
- **Referencia de implementación:** [`app/Services/Source/SourceAnalysisService.php`](../../app/Services/Source/SourceAnalysisService.php) (línea aproximada 73).

### EP7-HU7 — Diferenciar fuentes primarias y secundarias.

- **Archivo:** `EP7-HU7.png`
- **Tipo de evidencia:** fuentes
- **Lugar/acción:** http://127.0.0.1:4200/fuentes
- **Cómo capturar:** Perfil y señales de reputación institucional, académica o fact-checker.
- **Debes ver en pantalla:** Diferenciar fuentes primarias y secundarias..
- **Historia:** Como sistema quiero distinguir entre fuentes primarias y secundarias para valorar mejor la evidencia disponible..
- **Referencia de implementación:** [`app/Services/Source/SourceAnalysisService.php`](../../app/Services/Source/SourceAnalysisService.php) (línea aproximada 73).

### EP7-HU8 — Incorporar calidad de fuente al scoring.

- **Archivo:** `EP7-HU8.png`
- **Tipo de evidencia:** fuentes
- **Lugar/acción:** http://127.0.0.1:4200/fuentes
- **Cómo capturar:** Perfil y señales de reputación institucional, académica o fact-checker.
- **Debes ver en pantalla:** Incorporar calidad de fuente al scoring..
- **Historia:** Como sistema quiero utilizar el resultado del análisis de fuentes en el cálculo del score de credibilidad para reflejar la fiabilidad real de la evidencia usada..
- **Referencia de implementación:** [`app/Services/Scoring/CredibilityScoreService.php`](../../app/Services/Scoring/CredibilityScoreService.php) (línea aproximada 41).

## EP8 — Síntesis con analista

### EP8-HU1 — Crear AnalystProviderInterface.

- **Archivo:** `EP8-HU1.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Síntesis, postura por claim, limitaciones y protección contra alucinaciones.
- **Debes ver en pantalla:** Crear AnalystProviderInterface..
- **Historia:** Como desarrollador quiero definir una interfaz para proveedores de análisis semántico para desacoplar el sistema del modelo de IA usado..
- **Referencia de implementación:** [`app/Contracts/Analyst/AnalystProviderInterface.php`](../../app/Contracts/Analyst/AnalystProviderInterface.php) (línea aproximada 11).

### EP8-HU2 — Crear GeminiAnalystProvider.

- **Archivo:** `EP8-HU2.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Síntesis, postura por claim, limitaciones y protección contra alucinaciones.
- **Debes ver en pantalla:** Crear GeminiAnalystProvider..
- **Historia:** Como sistema quiero implementar un proveedor de análisis basado en Gemini para interpretar conjuntamente claims y evidencia..
- **Referencia de implementación:** [`app/Services/AI/Providers/GeminiAnalystProvider.php`](../../app/Services/AI/Providers/GeminiAnalystProvider.php) (línea aproximada 13).

### EP8-HU3 — Crear GeminiAnalystService.

- **Archivo:** `EP8-HU3.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Síntesis, postura por claim, limitaciones y protección contra alucinaciones.
- **Debes ver en pantalla:** Crear GeminiAnalystService..
- **Historia:** Como sistema quiero centralizar la lógica de orquestación del análisis semántico para coordinar la construcción del prompt y el manejo de la respuesta..
- **Referencia de implementación:** [`app/Services/AI/GeminiAnalystService.php`](../../app/Services/AI/GeminiAnalystService.php) (línea aproximada 1).

### EP8-HU4 — Crear AnalystSynthesisResult.

- **Archivo:** `EP8-HU4.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Síntesis, postura por claim, limitaciones y protección contra alucinaciones.
- **Debes ver en pantalla:** Crear AnalystSynthesisResult..
- **Historia:** Como sistema quiero representar la síntesis global del análisis de forma estructurada para su uso posterior en el scoring..
- **Referencia de implementación:** [`app/DTO/Analyst/AnalystSynthesisResult.php`](../../app/DTO/Analyst/AnalystSynthesisResult.php) (línea aproximada 5).

### EP8-HU5 — Crear AnalystClaimEvaluation.

- **Archivo:** `EP8-HU5.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Síntesis, postura por claim, limitaciones y protección contra alucinaciones.
- **Debes ver en pantalla:** Crear AnalystClaimEvaluation..
- **Historia:** Como sistema quiero representar la evaluación individual de cada claim para reflejar si está respaldado, contradicho o no verificado..
- **Referencia de implementación:** [`app/DTO/Analyst/AnalystClaimEvaluation.php`](../../app/DTO/Analyst/AnalystClaimEvaluation.php) (línea aproximada 1).

### EP8-HU6 — Incorporar BERT como contexto.

- **Archivo:** `EP8-HU6.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Síntesis, postura por claim, limitaciones y protección contra alucinaciones.
- **Debes ver en pantalla:** Incorporar BERT como contexto..
- **Historia:** Como sistema quiero incluir el resultado de la clasificación BERT como contexto adicional en el análisis de Gemini para enriquecer la interpretación sin que sea determinante por sí sola..
- **Referencia de implementación:** [`app/Services/AI/Providers/GeminiAnalystProvider.php`](../../app/Services/AI/Providers/GeminiAnalystProvider.php) (línea aproximada 308).

### EP8-HU7 — Incorporar fact-checks.

- **Archivo:** `EP8-HU7.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Síntesis, postura por claim, limitaciones y protección contra alucinaciones.
- **Debes ver en pantalla:** Incorporar fact-checks..
- **Historia:** Como sistema quiero incluir los fact-checks encontrados como contexto del análisis para que Gemini los considere en su evaluación..
- **Referencia de implementación:** [`app/Services/AI/Providers/GeminiAnalystProvider.php`](../../app/Services/AI/Providers/GeminiAnalystProvider.php) (línea aproximada 306).

### EP8-HU8 — Incorporar evidencia web.

- **Archivo:** `EP8-HU8.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Síntesis, postura por claim, limitaciones y protección contra alucinaciones.
- **Debes ver en pantalla:** Incorporar evidencia web..
- **Historia:** Como sistema quiero incluir la evidencia web recolectada como contexto del análisis para fundamentar la evaluación de cada claim..
- **Referencia de implementación:** [`app/Services/AI/Providers/GeminiAnalystProvider.php`](../../app/Services/AI/Providers/GeminiAnalystProvider.php) (línea aproximada 306).

### EP8-HU9 — Incorporar análisis de fuentes.

- **Archivo:** `EP8-HU9.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Síntesis, postura por claim, limitaciones y protección contra alucinaciones.
- **Debes ver en pantalla:** Incorporar análisis de fuentes..
- **Historia:** Como sistema quiero incluir el resultado del análisis de fuentes como contexto del análisis semántico para que la fiabilidad de las fuentes influya en la interpretación..
- **Referencia de implementación:** [`app/Services/AI/Providers/GeminiAnalystProvider.php`](../../app/Services/AI/Providers/GeminiAnalystProvider.php) (línea aproximada 293).

### EP8-HU10 — Implementar respuesta estructurada.

- **Archivo:** `EP8-HU10.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Síntesis, postura por claim, limitaciones y protección contra alucinaciones.
- **Debes ver en pantalla:** Implementar respuesta estructurada..
- **Historia:** Como sistema quiero forzar que la respuesta del análisis semántico siga un esquema definido para garantizar que sea procesable de forma consistente..
- **Referencia de implementación:** [`app/Contracts/Analyst/AnalystProviderInterface.php`](../../app/Contracts/Analyst/AnalystProviderInterface.php) (línea aproximada 1).

### EP8-HU11 — Implementar protección contra alucinaciones.

- **Archivo:** `EP8-HU11.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Síntesis, postura por claim, limitaciones y protección contra alucinaciones.
- **Debes ver en pantalla:** Implementar protección contra alucinaciones..
- **Historia:** Como sistema quiero mitigar el riesgo de que el modelo genere información no respaldada por la evidencia para mantener la fiabilidad del análisis..
- **Referencia de implementación:** [`app/Services/AI/Providers/GeminiAnalystProvider.php`](../../app/Services/AI/Providers/GeminiAnalystProvider.php) (línea aproximada 308).

### EP8-HU12 — Implementar retry y fallback de modelos.

- **Archivo:** `EP8-HU12.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Síntesis, postura por claim, limitaciones y protección contra alucinaciones.
- **Debes ver en pantalla:** Implementar retry y fallback de modelos..
- **Historia:** Como sistema quiero reintentar la llamada al modelo ante fallos temporales y usar un modelo alternativo si es necesario para aumentar la resiliencia del análisis..
- **Referencia de implementación:** [`app/Services/AI/Providers/GeminiAnalystProvider.php`](../../app/Services/AI/Providers/GeminiAnalystProvider.php) (línea aproximada 46).

## EP9 — Credibilidad y scoring

### EP9-HU1 — Crear CredibilityScoreService.

- **Archivo:** `EP9-HU1.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Puntaje total, siete subscores, confianza y veredicto.
- **Debes ver en pantalla:** Crear CredibilityScoreService..
- **Historia:** Como sistema quiero disponer de un servicio central de cálculo de credibilidad para combinar todas las señales del pipeline en un score final..
- **Referencia de implementación:** [`app/Services/Scoring/CredibilityScoreService.php`](../../app/Services/Scoring/CredibilityScoreService.php) (línea aproximada 7).

### EP9-HU2 — Crear ScoreResult.

- **Archivo:** `EP9-HU2.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Puntaje total, siete subscores, confianza y veredicto.
- **Debes ver en pantalla:** Crear ScoreResult..
- **Historia:** Como sistema quiero representar el resultado del cálculo de credibilidad de forma estructurada para persistirlo y exponerlo mediante la API..
- **Referencia de implementación:** [`app/Services/Scoring/CredibilityScoreService.php`](../../app/Services/Scoring/CredibilityScoreService.php) (línea aproximada 131).

### EP9-HU3 — Implementar evidence_score.

- **Archivo:** `EP9-HU3.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Puntaje total, siete subscores, confianza y veredicto.
- **Debes ver en pantalla:** Implementar evidence_score..
- **Historia:** Como sistema quiero calcular un subscore basado en la cantidad y calidad de evidencia encontrada para reflejar cuánto respaldo tiene la noticia..
- **Referencia de implementación:** [`app/Services/Scoring/CredibilityScoreService.php`](../../app/Services/Scoring/CredibilityScoreService.php) (línea aproximada 42).

### EP9-HU4 — Implementar source_quality_score.

- **Archivo:** `EP9-HU4.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Puntaje total, siete subscores, confianza y veredicto.
- **Debes ver en pantalla:** Implementar source_quality_score..
- **Historia:** Como sistema quiero calcular un subscore basado en la calidad de las fuentes utilizadas para reflejar la fiabilidad de la evidencia..
- **Referencia de implementación:** [`app/Services/Scoring/CredibilityScoreService.php`](../../app/Services/Scoring/CredibilityScoreService.php) (línea aproximada 42).

### EP9-HU5 — Implementar corroboration_score.

- **Archivo:** `EP9-HU5.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Puntaje total, siete subscores, confianza y veredicto.
- **Debes ver en pantalla:** Implementar corroboration_score..
- **Historia:** Como sistema quiero calcular un subscore de corroboración entre fuentes para medir cuántas fuentes independientes coinciden en la información..
- **Referencia de implementación:** [`app/Services/Scoring/CredibilityScoreService.php`](../../app/Services/Scoring/CredibilityScoreService.php) (línea aproximada 42).

### EP9-HU6 — Implementar independence_score.

- **Archivo:** `EP9-HU6.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Puntaje total, siete subscores, confianza y veredicto.
- **Debes ver en pantalla:** Implementar independence_score..
- **Historia:** Como sistema quiero calcular un subscore de independencia de las fuentes para evitar sobreponderar fuentes relacionadas entre sí..
- **Referencia de implementación:** [`app/Services/Scoring/CredibilityScoreService.php`](../../app/Services/Scoring/CredibilityScoreService.php) (línea aproximada 43).

### EP9-HU7 — Implementar consistency_score.

- **Archivo:** `EP9-HU7.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Puntaje total, siete subscores, confianza y veredicto.
- **Debes ver en pantalla:** Implementar consistency_score..
- **Historia:** Como sistema quiero calcular un subscore de consistencia entre los claims y la evidencia para detectar contradicciones internas..
- **Referencia de implementación:** [`app/Services/Scoring/CredibilityScoreService.php`](../../app/Services/Scoring/CredibilityScoreService.php) (línea aproximada 44).

### EP9-HU8 — Implementar language_score.

- **Archivo:** `EP9-HU8.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Puntaje total, siete subscores, confianza y veredicto.
- **Debes ver en pantalla:** Implementar language_score..
- **Historia:** Como sistema quiero calcular un subscore basado en características del lenguaje del artículo para detectar señales de manipulación retórica..
- **Referencia de implementación:** [`app/Services/Scoring/CredibilityScoreService.php`](../../app/Services/Scoring/CredibilityScoreService.php) (línea aproximada 45).

### EP9-HU9 — Implementar transparency_score.

- **Archivo:** `EP9-HU9.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Puntaje total, siete subscores, confianza y veredicto.
- **Debes ver en pantalla:** Implementar transparency_score..
- **Historia:** Como sistema quiero calcular un subscore de transparencia del artículo para valorar si cita fuentes, autor y fecha claramente..
- **Referencia de implementación:** [`app/Services/Scoring/CredibilityScoreService.php`](../../app/Services/Scoring/CredibilityScoreService.php) (línea aproximada 46).

### EP9-HU10 — Implementar pesos configurables.

- **Archivo:** `EP9-HU10.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Puntaje total, siete subscores, confianza y veredicto.
- **Debes ver en pantalla:** Implementar pesos configurables..
- **Historia:** Como equipo del proyecto quiero definir los pesos de cada subscore de forma configurable para poder ajustar el modelo sin modificar código..
- **Referencia de implementación:** [`app/Services/Scoring/CredibilityScoreService.php`](../../app/Services/Scoring/CredibilityScoreService.php) (línea aproximada 76).

### EP9-HU11 — Implementar confidence_score.

- **Archivo:** `EP9-HU11.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Puntaje total, siete subscores, confianza y veredicto.
- **Debes ver en pantalla:** Implementar confidence_score..
- **Historia:** Como sistema quiero calcular un nivel de confianza del resultado para indicar cuán robusto es el veredicto según la cantidad y calidad de datos disponibles..
- **Referencia de implementación:** [`app/Services/Scoring/CredibilityScoreService.php`](../../app/Services/Scoring/CredibilityScoreService.php) (línea aproximada 84).

### EP9-HU12 — Implementar veredicto final.

- **Archivo:** `EP9-HU12.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Puntaje total, siete subscores, confianza y veredicto.
- **Debes ver en pantalla:** Implementar veredicto final..
- **Historia:** Como sistema quiero traducir el score numérico en un veredicto textual para que el usuario entienda fácilmente el resultado..
- **Referencia de implementación:** [`app/Services/Scoring/CredibilityScoreService.php`](../../app/Services/Scoring/CredibilityScoreService.php) (línea aproximada 68).

### EP9-HU13 — Persistir metadata del cálculo.

- **Archivo:** `EP9-HU13.png`
- **Tipo de evidencia:** resultado
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Puntaje total, siete subscores, confianza y veredicto.
- **Debes ver en pantalla:** Persistir metadata del cálculo..
- **Historia:** Como sistema quiero almacenar la metadata completa del cálculo de score para poder auditar cómo se llegó a un resultado determinado..
- **Referencia de implementación:** [`app/Services/Scoring/CredibilityScoreService.php`](../../app/Services/Scoring/CredibilityScoreService.php) (línea aproximada 272).

## EP10 — Orquestación del pipeline

### EP10-HU1 — Crear AnalyzeArticleJob.

- **Archivo:** `EP10-HU1.png`
- **Tipo de evidencia:** flujo completo
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Captura progreso, cola/job y resultado final o reintento.
- **Debes ver en pantalla:** Crear AnalyzeArticleJob..
- **Historia:** Como sistema quiero disponer de un job orquestador principal para coordinar todas las etapas del análisis de un artículo..
- **Referencia de implementación:** [`app/Jobs/AnalyzeArticleJob.php`](../../app/Jobs/AnalyzeArticleJob.php) (línea aproximada 1).

### EP10-HU2 — Ejecutar extracción y BERT en paralelo.

- **Archivo:** `EP10-HU2.png`
- **Tipo de evidencia:** flujo completo
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Captura progreso, cola/job y resultado final o reintento.
- **Debes ver en pantalla:** Ejecutar extracción y BERT en paralelo..
- **Historia:** Como sistema quiero ejecutar la extracción de claims y la clasificación BERT de forma simultánea para reducir el tiempo total del análisis..
- **Referencia de implementación:** [`app/Services/AI/Providers/BertFakeNewsProvider.php`](../../app/Services/AI/Providers/BertFakeNewsProvider.php) (línea aproximada 1).

### EP10-HU3 — Ejecutar verificación de claims.

- **Archivo:** `EP10-HU3.png`
- **Tipo de evidencia:** flujo completo
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Captura progreso, cola/job y resultado final o reintento.
- **Debes ver en pantalla:** Ejecutar verificación de claims..
- **Historia:** Como sistema quiero ejecutar la verificación de cada claim tras su extracción para obtener los fact-checks disponibles..
- **Referencia de implementación:** [`app/Jobs/ExtractClaimsJob.php`](../../app/Jobs/ExtractClaimsJob.php) (línea aproximada 84).

### EP10-HU4 — Ejecutar búsqueda de evidencias.

- **Archivo:** `EP10-HU4.png`
- **Tipo de evidencia:** flujo completo
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Captura progreso, cola/job y resultado final o reintento.
- **Debes ver en pantalla:** Ejecutar búsqueda de evidencias..
- **Historia:** Como sistema quiero ejecutar la búsqueda de evidencia web para cada claim para complementar los fact-checks encontrados..
- **Referencia de implementación:** [`app/Services/AI/Providers/GeminiAnalystProvider.php`](../../app/Services/AI/Providers/GeminiAnalystProvider.php) (línea aproximada 296).

### EP10-HU5 — Ejecutar análisis de fuentes.

- **Archivo:** `EP10-HU5.png`
- **Tipo de evidencia:** flujo completo
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Captura progreso, cola/job y resultado final o reintento.
- **Debes ver en pantalla:** Ejecutar análisis de fuentes..
- **Historia:** Como sistema quiero ejecutar el análisis de las fuentes de evidencia recolectadas para evaluar su calidad antes del análisis semántico..
- **Referencia de implementación:** [`frontend/src/app/pages/analysis.ts`](../../frontend/src/app/pages/analysis.ts) (línea aproximada 19).

### EP10-HU6 — Ejecutar Gemini Analyst.

- **Archivo:** `EP10-HU6.png`
- **Tipo de evidencia:** flujo completo
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Captura progreso, cola/job y resultado final o reintento.
- **Debes ver en pantalla:** Ejecutar Gemini Analyst..
- **Historia:** Como sistema quiero ejecutar el análisis semántico una vez recolectada toda la evidencia para obtener la síntesis final por claim..
- **Referencia de implementación:** [`app/Services/AI/Providers/GeminiAnalystProvider.php`](../../app/Services/AI/Providers/GeminiAnalystProvider.php) (línea aproximada 13).

### EP10-HU7 — Ejecutar scoring determinista.

- **Archivo:** `EP10-HU7.png`
- **Tipo de evidencia:** flujo completo
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Captura progreso, cola/job y resultado final o reintento.
- **Debes ver en pantalla:** Ejecutar scoring determinista..
- **Historia:** Como sistema quiero ejecutar el cálculo de credibilidad tras el análisis semántico para obtener el score y veredicto final..
- **Referencia de implementación:** [`app/Services/Scoring/CredibilityScoreService.php`](../../app/Services/Scoring/CredibilityScoreService.php) (línea aproximada 91).

### EP10-HU8 — Crear FinalizeAnalysisJob.

- **Archivo:** `EP10-HU8.png`
- **Tipo de evidencia:** flujo completo
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Captura progreso, cola/job y resultado final o reintento.
- **Debes ver en pantalla:** Crear FinalizeAnalysisJob..
- **Historia:** Como sistema quiero un job que finalice el análisis para consolidar el resultado y actualizar su estado final..
- **Referencia de implementación:** [`app/Jobs/FinalizeAnalysisJob.php`](../../app/Jobs/FinalizeAnalysisJob.php) (línea aproximada 128).

### EP10-HU9 — Implementar idempotencia.

- **Archivo:** `EP10-HU9.png`
- **Tipo de evidencia:** flujo completo
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Captura progreso, cola/job y resultado final o reintento.
- **Debes ver en pantalla:** Implementar idempotencia..
- **Historia:** Como sistema quiero que los jobs del pipeline sean idempotentes para que los reintentos no generen resultados duplicados o inconsistentes..
- **Referencia de implementación:** [`app/Actions/StartAnalysis.php`](../../app/Actions/StartAnalysis.php) (línea aproximada 1).

### EP10-HU10 — Utilizar Redis Queue.

- **Archivo:** `EP10-HU10.png`
- **Tipo de evidencia:** flujo completo
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Captura progreso, cola/job y resultado final o reintento.
- **Debes ver en pantalla:** Utilizar Redis Queue..
- **Historia:** Como sistema quiero ejecutar los jobs del pipeline mediante colas Redis para procesar el análisis de forma asíncrona y escalable..
- **Referencia de implementación:** [`config/queue.php`](../../config/queue.php) (línea aproximada 65).

## EP11 — API REST

### EP11-HU1 — Crear API /api/v1.

- **Archivo:** `EP11-HU1.png`
- **Tipo de evidencia:** API/REST
- **Lugar/acción:** REST Client o http://127.0.0.1:8000/api/v1
- **Cómo capturar:** Usa requests.http o REST Client y muestra request, respuesta, código HTTP y JSON.
- **Debes ver en pantalla:** Crear API /api/v1..
- **Historia:** Como cliente externo quiero acceder a una API versionada para integrar el sistema de forma estable..
- **Referencia de implementación:** [`routes/api.php`](../../routes/api.php) (línea aproximada 13).

### EP11-HU2 — POST /articles.

- **Archivo:** `EP11-HU2.png`
- **Tipo de evidencia:** API/REST
- **Lugar/acción:** REST Client o http://127.0.0.1:8000/api/v1
- **Cómo capturar:** Usa requests.http o REST Client y muestra request, respuesta, código HTTP y JSON.
- **Debes ver en pantalla:** POST /articles..
- **Historia:** Como usuario quiero enviar una noticia mediante este endpoint para iniciar su ingesta..
- **Referencia de implementación:** [`app/Http/Controllers/Api/ArticleController.php`](../../app/Http/Controllers/Api/ArticleController.php) (línea aproximada 32).

### EP11-HU3 — POST /articles/{article}/analyze.

- **Archivo:** `EP11-HU3.png`
- **Tipo de evidencia:** API/REST
- **Lugar/acción:** REST Client o http://127.0.0.1:8000/api/v1
- **Cómo capturar:** Usa requests.http o REST Client y muestra request, respuesta, código HTTP y JSON.
- **Debes ver en pantalla:** POST /articles/{article}/analyze..
- **Historia:** Como usuario quiero solicitar el análisis de un artículo mediante este endpoint para iniciar el proceso de verificación..
- **Referencia de implementación:** [`app/Http/Controllers/Api/ArticleAnalysisController.php`](../../app/Http/Controllers/Api/ArticleAnalysisController.php) (línea aproximada 6).

### EP11-HU4 — GET /analyses/{analysis}.

- **Archivo:** `EP11-HU4.png`
- **Tipo de evidencia:** API/REST
- **Lugar/acción:** REST Client o http://127.0.0.1:8000/api/v1
- **Cómo capturar:** Usa requests.http o REST Client y muestra request, respuesta, código HTTP y JSON.
- **Debes ver en pantalla:** GET /analyses/{analysis}..
- **Historia:** Como usuario quiero consultar el resultado de un análisis mediante este endpoint para conocer el estado y resultado final..
- **Referencia de implementación:** [`app/Http/Controllers/Api/AnalysisController.php`](../../app/Http/Controllers/Api/AnalysisController.php) (línea aproximada 33).

### EP11-HU5 — Crear ArticleResource.

- **Archivo:** `EP11-HU5.png`
- **Tipo de evidencia:** API/REST
- **Lugar/acción:** REST Client o http://127.0.0.1:8000/api/v1
- **Cómo capturar:** Usa requests.http o REST Client y muestra request, respuesta, código HTTP y JSON.
- **Debes ver en pantalla:** Crear ArticleResource..
- **Historia:** Como cliente de la API quiero recibir los artículos en un formato consistente para facilitar su consumo..
- **Referencia de implementación:** [`app/Http/Resources/ArticleResource.php`](../../app/Http/Resources/ArticleResource.php) (línea aproximada 1).

### EP11-HU6 — Crear SourceResource.

- **Archivo:** `EP11-HU6.png`
- **Tipo de evidencia:** API/REST
- **Lugar/acción:** REST Client o http://127.0.0.1:8000/api/v1
- **Cómo capturar:** Usa requests.http o REST Client y muestra request, respuesta, código HTTP y JSON.
- **Debes ver en pantalla:** Crear SourceResource..
- **Historia:** Como cliente de la API quiero recibir la información de la fuente en un formato consistente para mostrarla en el frontend..
- **Referencia de implementación:** [`app/Http/Resources/SourceResource.php`](../../app/Http/Resources/SourceResource.php) (línea aproximada 1).

### EP11-HU7 — Crear AnalysisResource.

- **Archivo:** `EP11-HU7.png`
- **Tipo de evidencia:** API/REST
- **Lugar/acción:** REST Client o http://127.0.0.1:8000/api/v1
- **Cómo capturar:** Usa requests.http o REST Client y muestra request, respuesta, código HTTP y JSON.
- **Debes ver en pantalla:** Crear AnalysisResource..
- **Historia:** Como cliente de la API quiero recibir el análisis en un formato consistente para mostrarlo en el frontend..
- **Referencia de implementación:** [`app/Http/Resources/AnalysisStatusResource.php`](../../app/Http/Resources/AnalysisStatusResource.php) (línea aproximada 5).

### EP11-HU8 — Crear ScoreResource.

- **Archivo:** `EP11-HU8.png`
- **Tipo de evidencia:** API/REST
- **Lugar/acción:** REST Client o http://127.0.0.1:8000/api/v1
- **Cómo capturar:** Usa requests.http o REST Client y muestra request, respuesta, código HTTP y JSON.
- **Debes ver en pantalla:** Crear ScoreResource..
- **Historia:** Como cliente de la API quiero recibir el score de credibilidad en un formato consistente para mostrarlo de forma clara al usuario..
- **Referencia de implementación:** [`app/Http/Resources/ScoreResource.php`](../../app/Http/Resources/ScoreResource.php) (línea aproximada 1).

### EP11-HU9 — Crear ModelPredictionResource.

- **Archivo:** `EP11-HU9.png`
- **Tipo de evidencia:** API/REST
- **Lugar/acción:** REST Client o http://127.0.0.1:8000/api/v1
- **Cómo capturar:** Usa requests.http o REST Client y muestra request, respuesta, código HTTP y JSON.
- **Debes ver en pantalla:** Crear ModelPredictionResource..
- **Historia:** Como cliente de la API quiero recibir la predicción del modelo BERT en un formato consistente para mostrarla como señal auxiliar..
- **Referencia de implementación:** [`app/Http/Resources/ModelPredictionResource.php`](../../app/Http/Resources/ModelPredictionResource.php) (línea aproximada 1).

### EP11-HU10 — Implementar rate limiting.

- **Archivo:** `EP11-HU10.png`
- **Tipo de evidencia:** API/REST
- **Lugar/acción:** REST Client o http://127.0.0.1:8000/api/v1
- **Cómo capturar:** Usa requests.http o REST Client y muestra request, respuesta, código HTTP y JSON.
- **Debes ver en pantalla:** Implementar rate limiting..
- **Historia:** Como plataforma quiero limitar la cantidad de peticiones por cliente para proteger el sistema de abuso o sobrecarga..
- **Referencia de implementación:** [`app/Providers/AppServiceProvider.php`](../../app/Providers/AppServiceProvider.php) (línea aproximada 64).

### EP11-HU11 — Evitar exposición de errores internos.

- **Archivo:** `EP11-HU11.png`
- **Tipo de evidencia:** API/REST
- **Lugar/acción:** REST Client o http://127.0.0.1:8000/api/v1
- **Cómo capturar:** Usa requests.http o REST Client y muestra request, respuesta, código HTTP y JSON.
- **Debes ver en pantalla:** Evitar exposición de errores internos..
- **Historia:** Como plataforma quiero evitar exponer detalles técnicos internos en las respuestas de error para proteger la seguridad del sistema..
- **Referencia de implementación:** [`app/Http/Controllers/Api/AccountController.php`](../../app/Http/Controllers/Api/AccountController.php) (línea aproximada 52).

## EP12 — Base de datos

### EP12-HU1 — Crear sources.

- **Archivo:** `EP12-HU1.png`
- **Tipo de evidencia:** base de datos
- **Lugar/acción:** PostgreSQL / pgAdmin o SQL de Laravel
- **Cómo capturar:** Abre pgAdmin/psql y ejecuta una consulta SELECT de la tabla indicada en la historia; muestra columnas, claves y una fila.
- **Debes ver en pantalla:** Crear sources..
- **Historia:** Como sistema quiero una tabla sources para almacenar la información de cada fuente/dominio de noticias..
- **Referencia de implementación:** [`database/migrations/2026_08_25_035755_create_sources_table.php`](../../database/migrations/2026_08_25_035755_create_sources_table.php) (línea aproximada 3).

### EP12-HU2 — Crear articles.

- **Archivo:** `EP12-HU2.png`
- **Tipo de evidencia:** base de datos
- **Lugar/acción:** PostgreSQL / pgAdmin o SQL de Laravel
- **Cómo capturar:** Abre pgAdmin/psql y ejecuta una consulta SELECT de la tabla indicada en la historia; muestra columnas, claves y una fila.
- **Debes ver en pantalla:** Crear articles..
- **Historia:** Como sistema quiero una tabla articles para almacenar el contenido y metadatos de cada noticia ingresada..
- **Referencia de implementación:** [`database/migrations/2026_08_25_040108_create_articles_table.php`](../../database/migrations/2026_08_25_040108_create_articles_table.php) (línea aproximada 11).

### EP12-HU3 — Crear analyses.

- **Archivo:** `EP12-HU3.png`
- **Tipo de evidencia:** base de datos
- **Lugar/acción:** PostgreSQL / pgAdmin o SQL de Laravel
- **Cómo capturar:** Abre pgAdmin/psql y ejecuta una consulta SELECT de la tabla indicada en la historia; muestra columnas, claves y una fila.
- **Debes ver en pantalla:** Crear analyses..
- **Historia:** Como sistema quiero una tabla analyses para almacenar el estado y resultado de cada proceso de análisis..
- **Referencia de implementación:** [`database/migrations/2026_08_25_040227_create_analyses_table.php`](../../database/migrations/2026_08_25_040227_create_analyses_table.php) (línea aproximada 36).

### EP12-HU4 — Crear claims.

- **Archivo:** `EP12-HU4.png`
- **Tipo de evidencia:** base de datos
- **Lugar/acción:** PostgreSQL / pgAdmin o SQL de Laravel
- **Cómo capturar:** Abre pgAdmin/psql y ejecuta una consulta SELECT de la tabla indicada en la historia; muestra columnas, claves y una fila.
- **Debes ver en pantalla:** Crear claims..
- **Historia:** Como sistema quiero una tabla claims para almacenar cada afirmación extraída de un artículo..
- **Referencia de implementación:** [`database/migrations/2026_09_01_000001_alter_claims_table_for_extraction.php`](../../database/migrations/2026_09_01_000001_alter_claims_table_for_extraction.php) (línea aproximada 23).

### EP12-HU5 — Crear claim_verifications.

- **Archivo:** `EP12-HU5.png`
- **Tipo de evidencia:** base de datos
- **Lugar/acción:** PostgreSQL / pgAdmin o SQL de Laravel
- **Cómo capturar:** Abre pgAdmin/psql y ejecuta una consulta SELECT de la tabla indicada en la historia; muestra columnas, claves y una fila.
- **Debes ver en pantalla:** Crear claim_verifications..
- **Historia:** Como sistema quiero una tabla claim_verifications para almacenar el resultado de la verificación de cada claim..
- **Referencia de implementación:** [`database/migrations/2026_09_01_000002_alter_claim_verifications_table_for_fact_check.php`](../../database/migrations/2026_09_01_000002_alter_claim_verifications_table_for_fact_check.php) (línea aproximada 28).

### EP12-HU6 — Crear evidences.

- **Archivo:** `EP12-HU6.png`
- **Tipo de evidencia:** base de datos
- **Lugar/acción:** PostgreSQL / pgAdmin o SQL de Laravel
- **Cómo capturar:** Abre pgAdmin/psql y ejecuta una consulta SELECT de la tabla indicada en la historia; muestra columnas, claves y una fila.
- **Debes ver en pantalla:** Crear evidences..
- **Historia:** Como sistema quiero una tabla evidences para almacenar cada pieza de evidencia encontrada..
- **Referencia de implementación:** [`database/migrations/2026_08_25_040338_create_evidence_table.php`](../../database/migrations/2026_08_25_040338_create_evidence_table.php) (línea aproximada 11).

### EP12-HU7 — Crear verification_evidence.

- **Archivo:** `EP12-HU7.png`
- **Tipo de evidencia:** base de datos
- **Lugar/acción:** PostgreSQL / pgAdmin o SQL de Laravel
- **Cómo capturar:** Abre pgAdmin/psql y ejecuta una consulta SELECT de la tabla indicada en la historia; muestra columnas, claves y una fila.
- **Debes ver en pantalla:** Crear verification_evidence..
- **Historia:** Como sistema quiero una tabla pivote verification_evidence para asociar evidencias con verificaciones de claims..
- **Referencia de implementación:** [`database/migrations/2026_08_25_182230_create_verification_evidence_table.php`](../../database/migrations/2026_08_25_182230_create_verification_evidence_table.php) (línea aproximada 9).

### EP12-HU8 — Crear scores.

- **Archivo:** `EP12-HU8.png`
- **Tipo de evidencia:** base de datos
- **Lugar/acción:** PostgreSQL / pgAdmin o SQL de Laravel
- **Cómo capturar:** Abre pgAdmin/psql y ejecuta una consulta SELECT de la tabla indicada en la historia; muestra columnas, claves y una fila.
- **Debes ver en pantalla:** Crear scores..
- **Historia:** Como sistema quiero una tabla scores para almacenar el resultado del cálculo de credibilidad de cada análisis..
- **Referencia de implementación:** [`database/migrations/2026_08_25_040444_create_scores_table.php`](../../database/migrations/2026_08_25_040444_create_scores_table.php) (línea aproximada 11).

### EP12-HU9 — Crear model_predictions.

- **Archivo:** `EP12-HU9.png`
- **Tipo de evidencia:** base de datos
- **Lugar/acción:** PostgreSQL / pgAdmin o SQL de Laravel
- **Cómo capturar:** Abre pgAdmin/psql y ejecuta una consulta SELECT de la tabla indicada en la historia; muestra columnas, claves y una fila.
- **Debes ver en pantalla:** Crear model_predictions..
- **Historia:** Como sistema quiero una tabla model_predictions para almacenar las predicciones generadas por modelos como BERT..
- **Referencia de implementación:** [`database/migrations/2026_09_01_000001_create_model_predictions_table.php`](../../database/migrations/2026_09_01_000001_create_model_predictions_table.php) (línea aproximada 3).

### EP12-HU10 — Agregar metadata JSON.

- **Archivo:** `EP12-HU10.png`
- **Tipo de evidencia:** base de datos
- **Lugar/acción:** PostgreSQL / pgAdmin o SQL de Laravel
- **Cómo capturar:** Abre pgAdmin/psql y ejecuta una consulta SELECT de la tabla indicada en la historia; muestra columnas, claves y una fila.
- **Debes ver en pantalla:** Agregar metadata JSON..
- **Historia:** Como sistema quiero disponer de campos de metadata en formato JSON en las tablas relevantes para almacenar información flexible sin modificar el esquema constantemente..
- **Referencia de implementación:** [`database/migrations/2026_09_02_000001_add_metadata_to_scores_table.php`](../../database/migrations/2026_09_02_000001_add_metadata_to_scores_table.php) (línea aproximada 4).

### EP12-HU11 — Configurar PostgreSQL.

- **Archivo:** `EP12-HU11.png`
- **Tipo de evidencia:** base de datos
- **Lugar/acción:** PostgreSQL / pgAdmin o SQL de Laravel
- **Cómo capturar:** Abre pgAdmin/psql y ejecuta una consulta SELECT de la tabla indicada en la historia; muestra columnas, claves y una fila.
- **Debes ver en pantalla:** Configurar PostgreSQL..
- **Historia:** Como equipo de desarrollo quiero configurar PostgreSQL como base de datos del proyecto para garantizar consistencia e integridad de los datos..
- **Referencia de implementación:** [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) (línea aproximada 69).

## EP13 — Pruebas automatizadas

### EP13-HU1 — Tests de extracción de claims.

- **Archivo:** `EP13-HU1.png`
- **Tipo de evidencia:** terminal de pruebas
- **Lugar/acción:** php artisan test y npm test
- **Cómo capturar:** Ejecuta el test relacionado y captura el nombre del test aprobado. Si es una prueba interna, muestra php artisan test --filter=<nombre>.
- **Debes ver en pantalla:** Tests de extracción de claims..
- **Historia:** Como desarrollador quiero pruebas automatizadas de la extracción de claims para detectar regresiones en el comportamiento del sistema..
- **Referencia de implementación:** [`tests/Unit/Jobs/ExtractClaimsJobTest.php`](../../tests/Unit/Jobs/ExtractClaimsJobTest.php) (línea aproximada 308).

### EP13-HU2 — Tests de Gemini Provider.

- **Archivo:** `EP13-HU2.png`
- **Tipo de evidencia:** terminal de pruebas
- **Lugar/acción:** php artisan test y npm test
- **Cómo capturar:** Ejecuta el test relacionado y captura el nombre del test aprobado. Si es una prueba interna, muestra php artisan test --filter=<nombre>.
- **Debes ver en pantalla:** Tests de Gemini Provider..
- **Historia:** Como desarrollador quiero pruebas del proveedor Gemini para validar el manejo de respuestas válidas e inválidas..
- **Referencia de implementación:** [`tests/Unit/Services/AI/GeminiAnalystProviderTest.php`](../../tests/Unit/Services/AI/GeminiAnalystProviderTest.php) (línea aproximada 10).

### EP13-HU3 — Tests de BERT.

- **Archivo:** `EP13-HU3.png`
- **Tipo de evidencia:** terminal de pruebas
- **Lugar/acción:** php artisan test y npm test
- **Cómo capturar:** Ejecuta el test relacionado y captura el nombre del test aprobado. Si es una prueba interna, muestra php artisan test --filter=<nombre>.
- **Debes ver en pantalla:** Tests de BERT..
- **Historia:** Como desarrollador quiero pruebas del proveedor BERT para validar la integración con el microservicio de clasificación..
- **Referencia de implementación:** [`tests/Unit/Services/AI/BertFakeNewsProviderTest.php`](../../tests/Unit/Services/AI/BertFakeNewsProviderTest.php) (línea aproximada 24).

### EP13-HU4 — Tests de Google Fact Check.

- **Archivo:** `EP13-HU4.png`
- **Tipo de evidencia:** terminal de pruebas
- **Lugar/acción:** php artisan test y npm test
- **Cómo capturar:** Ejecuta el test relacionado y captura el nombre del test aprobado. Si es una prueba interna, muestra php artisan test --filter=<nombre>.
- **Debes ver en pantalla:** Tests de Google Fact Check..
- **Historia:** Como desarrollador quiero pruebas del proveedor de Google Fact Check para validar el manejo de resultados y ausencia de resultados..
- **Referencia de implementación:** [`tests/Unit/Services/FactCheck/GoogleFactCheckProviderTest.php`](../../tests/Unit/Services/FactCheck/GoogleFactCheckProviderTest.php) (línea aproximada 74).

### EP13-HU5 — Tests de búsqueda.

- **Archivo:** `EP13-HU5.png`
- **Tipo de evidencia:** terminal de pruebas
- **Lugar/acción:** php artisan test y npm test
- **Cómo capturar:** Ejecuta el test relacionado y captura el nombre del test aprobado. Si es una prueba interna, muestra php artisan test --filter=<nombre>.
- **Debes ver en pantalla:** Tests de búsqueda..
- **Historia:** Como desarrollador quiero pruebas del servicio de búsqueda de evidencia para validar el comportamiento de Tavily y su fallback a Brave..
- **Referencia de implementación:** [`tests/Unit/Services/Search/SearchProviderManagerTest.php`](../../tests/Unit/Services/Search/SearchProviderManagerTest.php) (línea aproximada 6).

### EP13-HU6 — Tests de Source Analysis.

- **Archivo:** `EP13-HU6.png`
- **Tipo de evidencia:** terminal de pruebas
- **Lugar/acción:** php artisan test y npm test
- **Cómo capturar:** Ejecuta el test relacionado y captura el nombre del test aprobado. Si es una prueba interna, muestra php artisan test --filter=<nombre>.
- **Debes ver en pantalla:** Tests de Source Analysis..
- **Historia:** Como desarrollador quiero pruebas del servicio de análisis de fuentes para validar la clasificación correcta de distintos tipos de dominio..
- **Referencia de implementación:** [`tests/Unit/Services/Source/SourceAnalysisServiceTest.php`](../../tests/Unit/Services/Source/SourceAnalysisServiceTest.php) (línea aproximada 1).

### EP13-HU7 — Tests de Gemini Analyst.

- **Archivo:** `EP13-HU7.png`
- **Tipo de evidencia:** terminal de pruebas
- **Lugar/acción:** php artisan test y npm test
- **Cómo capturar:** Ejecuta el test relacionado y captura el nombre del test aprobado. Si es una prueba interna, muestra php artisan test --filter=<nombre>.
- **Debes ver en pantalla:** Tests de Gemini Analyst..
- **Historia:** Como desarrollador quiero pruebas del servicio de análisis semántico para validar la construcción del contexto y el manejo de la respuesta..
- **Referencia de implementación:** [`tests/Unit/Services/AI/GeminiAnalystProviderTest.php`](../../tests/Unit/Services/AI/GeminiAnalystProviderTest.php) (línea aproximada 3).

### EP13-HU8 — Tests de Credibility Score.

- **Archivo:** `EP13-HU8.png`
- **Tipo de evidencia:** terminal de pruebas
- **Lugar/acción:** php artisan test y npm test
- **Cómo capturar:** Ejecuta el test relacionado y captura el nombre del test aprobado. Si es una prueba interna, muestra php artisan test --filter=<nombre>.
- **Debes ver en pantalla:** Tests de Credibility Score..
- **Historia:** Como desarrollador quiero pruebas del motor de scoring para asegurar que el cálculo sea determinista y reproducible..
- **Referencia de implementación:** [`tests/Unit/Services/Scoring/CredibilityScoreServiceTest.php`](../../tests/Unit/Services/Scoring/CredibilityScoreServiceTest.php) (línea aproximada 8).

### EP13-HU9 — Tests de FinalizeAnalysisJob.

- **Archivo:** `EP13-HU9.png`
- **Tipo de evidencia:** terminal de pruebas
- **Lugar/acción:** php artisan test y npm test
- **Cómo capturar:** Ejecuta el test relacionado y captura el nombre del test aprobado. Si es una prueba interna, muestra php artisan test --filter=<nombre>.
- **Debes ver en pantalla:** Tests de FinalizeAnalysisJob..
- **Historia:** Como desarrollador quiero pruebas del job de finalización para validar que el análisis se cierre correctamente en distintos escenarios..
- **Referencia de implementación:** [`tests/Unit/Jobs/FinalizeAnalysisJobTest.php`](../../tests/Unit/Jobs/FinalizeAnalysisJobTest.php) (línea aproximada 188).

### EP13-HU10 — Tests del pipeline completo.

- **Archivo:** `EP13-HU10.png`
- **Tipo de evidencia:** terminal de pruebas
- **Lugar/acción:** php artisan test y npm test
- **Cómo capturar:** Ejecuta el test relacionado y captura el nombre del test aprobado. Si es una prueba interna, muestra php artisan test --filter=<nombre>.
- **Debes ver en pantalla:** Tests del pipeline completo..
- **Historia:** Como desarrollador quiero pruebas de integración de todo el pipeline para validar que las etapas funcionen correctamente en conjunto..
- **Referencia de implementación:** [`tests/Feature/Api/ArticleAnalysisPipelineTest.php`](../../tests/Feature/Api/ArticleAnalysisPipelineTest.php) (línea aproximada 32).

### EP13-HU11 — Factories de modelos.

- **Archivo:** `EP13-HU11.png`
- **Tipo de evidencia:** terminal de pruebas
- **Lugar/acción:** php artisan test y npm test
- **Cómo capturar:** Ejecuta el test relacionado y captura el nombre del test aprobado. Si es una prueba interna, muestra php artisan test --filter=<nombre>.
- **Debes ver en pantalla:** Factories de modelos..
- **Historia:** Como desarrollador quiero disponer de factories para los modelos principales para facilitar la creación de datos de prueba..
- **Referencia de implementación:** [`database/factories/AnalysisFactory.php`](../../database/factories/AnalysisFactory.php) (línea aproximada 10).

### EP13-HU12 — Integración opcional con Gemini.

- **Archivo:** `EP13-HU12.png`
- **Tipo de evidencia:** terminal de pruebas
- **Lugar/acción:** php artisan test y npm test
- **Cómo capturar:** Ejecuta el test relacionado y captura el nombre del test aprobado. Si es una prueba interna, muestra php artisan test --filter=<nombre>.
- **Debes ver en pantalla:** Integración opcional con Gemini..
- **Historia:** Como desarrollador quiero poder ejecutar pruebas de integración real con Gemini de forma opcional para validar el comportamiento contra la API real cuando sea necesario..
- **Referencia de implementación:** [`tests/Feature/Ai/GeminiStructuredOutputOptionalIntegrationTest.php`](../../tests/Feature/Ai/GeminiStructuredOutputOptionalIntegrationTest.php) (línea aproximada 4).

## EP15 — Estado e historial

### EP15-HU2 — Consultar el estado del análisis

- **Archivo:** `EP15-HU2.png`
- **Tipo de evidencia:** Frontend/API
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Captura estado, etapa y progreso; luego termina el sondeo.
- **Debes ver en pantalla:** Consultar el estado del análisis.
- **Historia:** Como usuario de la aplicación. quiero consultar estado y progreso del análisis. para saber cuándo el resultado está listo..
- **Referencia de implementación:** [`frontend/src/app/pages/api-docs.ts`](../../frontend/src/app/pages/api-docs.ts) (línea aproximada 32).

### EP15-HU5 — Consultar historial paginado

- **Archivo:** `EP15-HU5.png`
- **Tipo de evidencia:** Frontend Angular
- **Lugar/acción:** http://127.0.0.1:4200/historial
- **Cómo capturar:** Captura filtros, estado/veredicto, página siguiente y propietario.
- **Debes ver en pantalla:** Consultar historial paginado.
- **Historia:** Como usuario autenticado. quiero consultar mis artículos y análisis con paginación y filtros. para encontrar resultados anteriores de forma eficiente..
- **Referencia de implementación:** [`frontend/src/app/pages/analysis.ts`](../../frontend/src/app/pages/analysis.ts) (línea aproximada 90).

## EP16 — Docker y CI

### EP16-HU1 — Levantar servicios locales con Docker Compose

- **Archivo:** `EP16-HU1.png`
- **Tipo de evidencia:** Docker/CI
- **Lugar/acción:** docker compose ps o GitHub Actions
- **Cómo capturar:** Ejecuta docker compose ps y docker compose logs --tail=30; captura contenedores/healthchecks.
- **Debes ver en pantalla:** Levantar servicios locales con Docker Compose.
- **Historia:** Como desarrollador. quiero iniciar dependencias y microservicios en un entorno local reproducible. para desarrollar y probar FactNode localmente..
- **Referencia de implementación:** [`docker-compose.yml`](../../docker-compose.yml) (línea aproximada 25).

### EP16-HU2 — Validar cambios con GitHub Actions

- **Archivo:** `EP16-HU2.png`
- **Tipo de evidencia:** Docker/CI
- **Lugar/acción:** docker compose ps o GitHub Actions
- **Cómo capturar:** Abre GitHub Actions y captura el workflow CI en verde con backend, frontend y servicios Python.
- **Debes ver en pantalla:** Validar cambios con GitHub Actions.
- **Historia:** Como equipo de desarrollo. quiero ejecutar verificaciones automáticamente en cambios del repositorio. para detectar regresiones antes de integrar cambios..
- **Referencia de implementación:** [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) (línea aproximada 181).

## EP17 — Frontend Angular

### EP17-HU1 — Estructura de frontend y consumo de API

- **Archivo:** `EP17-HU1.png`
- **Tipo de evidencia:** Frontend Angular
- **Lugar/acción:** http://127.0.0.1:4200/
- **Cómo capturar:** Comprueba la barra superior, las rutas Analizar/Historial/Fuentes/API/Preferencias y el diseño FactNode.
- **Debes ver en pantalla:** Estructura de frontend y consumo de API.
- **Historia:** Como desarrollador frontend. quiero una SPA organizada con rutas, modelos y servicios HTTP. para consumir la API de Laravel de manera consistente..
- **Referencia de implementación:** [`frontend/src/app/app.config.ts`](../../frontend/src/app/app.config.ts) (línea aproximada 5).

### EP17-HU2 — Ingresar noticias para analizar

- **Archivo:** `EP17-HU2.png`
- **Tipo de evidencia:** Frontend Angular
- **Lugar/acción:** http://127.0.0.1:4200/
- **Cómo capturar:** Selecciona Texto o Enlace, escribe una noticia real y muestra validación, carga o resultado.
- **Debes ver en pantalla:** Ingresar noticias para analizar.
- **Historia:** Como usuario. quiero enviar una noticia por URL o texto. para iniciar su análisis desde la interfaz..
- **Referencia de implementación:** [`frontend/src/app/pages/api-docs.ts`](../../frontend/src/app/pages/api-docs.ts) (línea aproximada 32).

### EP17-HU3 — Ver el estado del análisis

- **Archivo:** `EP17-HU3.png`
- **Tipo de evidencia:** Frontend Angular
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Captura la barra de progreso y los estados del análisis mientras está pending/processing.
- **Debes ver en pantalla:** Ver el estado del análisis.
- **Historia:** Como usuario. quiero ver si el análisis está en cola, ejecutándose, completado o fallido. para conocer su progreso sin esperar en una petición bloqueante..
- **Referencia de implementación:** [`frontend/src/app/pages/api-docs.ts`](../../frontend/src/app/pages/api-docs.ts) (línea aproximada 32).

### EP17-HU4 — Consultar el resultado

- **Archivo:** `EP17-HU4.png`
- **Tipo de evidencia:** Frontend Angular
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Captura el puntaje, veredicto, confianza, síntesis y limitaciones.
- **Debes ver en pantalla:** Consultar el resultado.
- **Historia:** Como usuario. quiero ver puntaje, veredicto, confianza, explicación y límites del análisis. para entender cómo interpretar el resultado..
- **Referencia de implementación:** [`frontend/src/app/pages/analysis.ts`](../../frontend/src/app/pages/analysis.ts) (línea aproximada 440).

### EP17-HU5 — Revisar claims y verificaciones

- **Archivo:** `EP17-HU5.png`
- **Tipo de evidencia:** Frontend Angular
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Abre el apartado de claims y captura estado, postura y razonamiento.
- **Debes ver en pantalla:** Revisar claims y verificaciones.
- **Historia:** Como usuario. quiero consultar cada afirmación y su estado de evaluación. para identificar qué partes de la noticia tienen respaldo o contradicción..
- **Referencia de implementación:** [`frontend/src/app/pages/analysis.ts`](../../frontend/src/app/pages/analysis.ts) (línea aproximada 257).

### EP17-HU6 — Abrir las evidencias

- **Archivo:** `EP17-HU6.png`
- **Tipo de evidencia:** Frontend Angular
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Abre las fuentes/evidencias y muestra título, fuente, URL y relación.
- **Debes ver en pantalla:** Abrir las evidencias.
- **Historia:** Como usuario. quiero consultar fuentes y evidencias relacionadas con un claim. para revisar la procedencia del resultado..
- **Referencia de implementación:** [`frontend/src/app/pages/analysis.ts`](../../frontend/src/app/pages/analysis.ts) (línea aproximada 62).

### EP17-HU7 — Subir una captura seleccionando o arrastrando un archivo

- **Archivo:** `EP17-HU7.png`
- **Tipo de evidencia:** Frontend Angular
- **Lugar/acción:** http://127.0.0.1:4200/
- **Cómo capturar:** Selecciona Captura y muestra el selector/drag-and-drop, nombre y tamaño.
- **Debes ver en pantalla:** Subir una captura seleccionando o arrastrando un archivo.
- **Historia:** Como usuario que quiere analizar una noticia visual. quiero seleccionar una imagen o arrastrarla al área de carga. para iniciar la extracción de texto desde la captura..
- **Referencia de implementación:** [`frontend/src/app/pages/home.ts`](../../frontend/src/app/pages/home.ts) (línea aproximada 157).

### EP17-HU8 — Mostrar y editar el título del artículo

- **Archivo:** `EP17-HU8.png`
- **Tipo de evidencia:** Frontend Angular
- **Lugar/acción:** http://127.0.0.1:4200/analisis/{id}
- **Cómo capturar:** Pulsa Editar título, cambia el texto, guarda y muestra el título actualizado.
- **Debes ver en pantalla:** Mostrar y editar el título del artículo.
- **Historia:** Como usuario. quiero conservar y corregir el título de una noticia. para reconocerla en el análisis y en el historial..
- **Referencia de implementación:** [`frontend/src/app/pages/analysis.ts`](../../frontend/src/app/pages/analysis.ts) (línea aproximada 29).

### EP17-HU9 — Consultar privacidad y documentación de API

- **Archivo:** `EP17-HU9.png`
- **Tipo de evidencia:** Frontend Angular
- **Lugar/acción:** http://127.0.0.1:4200/privacidad y /documentacion-api
- **Cómo capturar:** Captura ambas páginas públicas.
- **Debes ver en pantalla:** Consultar privacidad y documentación de API.
- **Historia:** Como usuario o desarrollador. quiero consultar información de privacidad y uso de la API. para entender el tratamiento de datos y los contratos disponibles..
- **Referencia de implementación:** [`frontend/src/app/pages/api-docs.ts`](../../frontend/src/app/pages/api-docs.ts) (línea aproximada 26).

## EP18 — Autenticación y preferencias

### EP18-HU1 — Crear una cuenta e iniciar sesión

- **Archivo:** `EP18-HU1.png`
- **Tipo de evidencia:** Frontend Angular
- **Lugar/acción:** http://127.0.0.1:4200/registro y /ingresar
- **Cómo capturar:** Captura registro e ingreso correctos y el nombre en la barra.
- **Debes ver en pantalla:** Crear una cuenta e iniciar sesión.
- **Historia:** Como usuario. quiero registrarme e iniciar sesión con credenciales locales. para conservar mi historial personal..
- **Referencia de implementación:** [`app/Http/Controllers/Api/AuthController.php`](../../app/Http/Controllers/Api/AuthController.php) (línea aproximada 68).

### EP18-HU2 — Proteger los recursos por propietario

- **Archivo:** `EP18-HU2.png`
- **Tipo de evidencia:** API protegida
- **Lugar/acción:** GET /api/v1/analyses/{id}
- **Cómo capturar:** Primero demuestra acceso con el propietario; luego usa otro usuario o sin token y muestra 401/403.
- **Debes ver en pantalla:** Proteger los recursos por propietario.
- **Historia:** Como usuario autenticado. quiero acceder solo a mis artículos, análisis y claves. para proteger mi información..
- **Referencia de implementación:** [`app/Http/Controllers/Api/AccountController.php`](../../app/Http/Controllers/Api/AccountController.php) (línea aproximada 41).

### EP18-HU3 — Consultar historial personal

- **Archivo:** `EP18-HU3.png`
- **Tipo de evidencia:** Frontend Angular
- **Lugar/acción:** http://127.0.0.1:4200/historial
- **Cómo capturar:** Filtra por estado/veredicto y muestra el resultado del usuario autenticado.
- **Debes ver en pantalla:** Consultar historial personal.
- **Historia:** Como usuario. quiero ver mis análisis anteriores. para recuperar sus resultados..
- **Referencia de implementación:** [`frontend/src/app/pages/analysis.ts`](../../frontend/src/app/pages/analysis.ts) (línea aproximada 90).

### EP18-HU4 — Iniciar sesión o vincular cuenta con Google

- **Archivo:** `EP18-HU4.png`
- **Tipo de evidencia:** Frontend Angular
- **Lugar/acción:** http://127.0.0.1:4200/registro o /preferencias
- **Cómo capturar:** Muestra el bloque Continuar con Google; si está disponible, captura vinculación exitosa.
- **Debes ver en pantalla:** Iniciar sesión o vincular cuenta con Google.
- **Historia:** Como usuario. quiero usar Google Identity para acceder o vincular mi cuenta. para gestionar un método de acceso adicional..
- **Referencia de implementación:** [`frontend/src/app/pages/preferences.ts`](../../frontend/src/app/pages/preferences.ts) (línea aproximada 276).

### EP18-HU5 — Renovar y revocar tokens de sesión

- **Archivo:** `EP18-HU5.png`
- **Tipo de evidencia:** API protegida
- **Lugar/acción:** POST /api/v1/auth/refresh, logout y logout-all
- **Cómo capturar:** Usa Insomnia/Postman/VS Code REST y muestra código, token nuevo o revocación.
- **Debes ver en pantalla:** Renovar y revocar tokens de sesión.
- **Historia:** Como usuario. quiero que mis tokens expiren y se roten al renovarlos. para limitar el uso de credenciales antiguas..
- **Referencia de implementación:** [`app/Http/Controllers/Api/AuthController.php`](../../app/Http/Controllers/Api/AuthController.php) (línea aproximada 247).

### EP18-HU6 — Gestionar preferencias de visualización

- **Archivo:** `EP18-HU6.png`
- **Tipo de evidencia:** Frontend Angular
- **Lugar/acción:** http://127.0.0.1:4200/preferencias
- **Cómo capturar:** Cambia tema, tamaño, alto contraste y interlineado; muestra antes/después.
- **Debes ver en pantalla:** Gestionar preferencias de visualización.
- **Historia:** Como usuario. quiero guardar preferencias de lectura y accesibilidad. para adaptar la interfaz a mis necesidades..
- **Referencia de implementación:** [`frontend/src/app/pages/preferences.ts`](../../frontend/src/app/pages/preferences.ts) (línea aproximada 30).

### EP18-HU7 — Consultar cuotas y borrar mi cuenta

- **Archivo:** `EP18-HU7.png`
- **Tipo de evidencia:** Frontend Angular/API
- **Lugar/acción:** http://127.0.0.1:4200/ y GET /api/v1/auth/quota
- **Cómo capturar:** Captura el cupo diario/concurrente y una respuesta 429 si el límite se supera.
- **Debes ver en pantalla:** Consultar cuotas y borrar mi cuenta.
- **Historia:** Como usuario autenticado. quiero conocer mis cuotas y eliminar mi cuenta mediante reautenticación. para controlar el uso y mis datos..
- **Referencia de implementación:** [`frontend/src/app/pages/privacy.ts`](../../frontend/src/app/pages/privacy.ts) (línea aproximada 16).

## EP19 — OCR de capturas

### EP19-HU1 — Enviar una captura de noticia

- **Archivo:** `EP19-HU1.png`
- **Tipo de evidencia:** Frontend Angular
- **Lugar/acción:** http://127.0.0.1:4200/
- **Cómo capturar:** Selecciona una imagen JPG/PNG/WebP válida y captura nombre/tamaño.
- **Debes ver en pantalla:** Enviar una captura de noticia.
- **Historia:** Como usuario. quiero subir una captura en formato permitido. para obtener el texto noticioso sin transcribirlo manualmente..
- **Referencia de implementación:** [`app/Http/Controllers/Api/OcrController.php`](../../app/Http/Controllers/Api/OcrController.php) (línea aproximada 50).

### EP19-HU2 — Extraer y seleccionar texto mediante OCR

- **Archivo:** `EP19-HU2.png`
- **Tipo de evidencia:** API o resultado
- **Lugar/acción:** POST /api/v1/articles/ocr
- **Cómo capturar:** Captura el texto devuelto por OCR y el artículo creado sin mostrar la imagen original.
- **Debes ver en pantalla:** Extraer y seleccionar texto mediante OCR.
- **Historia:** Como sistema. quiero extraer líneas y reconocer cuáles pertenecen al contenido de la noticia. para crear un artículo útil a partir de la captura..
- **Referencia de implementación:** [`app/Services/OCR/GeminiImageTextClassifier.php`](../../app/Services/OCR/GeminiImageTextClassifier.php) (línea aproximada 81).

## EP20 — Perfil de fuentes

### EP20-HU1 — Consultar perfil de una fuente

- **Archivo:** `EP20-HU1.png`
- **Tipo de evidencia:** Frontend Angular/API
- **Lugar/acción:** http://127.0.0.1:4200/fuentes y GET /api/v1/sources/{source}/profile
- **Cómo capturar:** Captura el perfil histórico y aclara que es contexto, no veredicto.
- **Debes ver en pantalla:** Consultar perfil de una fuente.
- **Historia:** Como usuario autenticado. quiero consultar el perfil histórico disponible de una fuente. para contextualizar el medio que publica una noticia..
- **Referencia de implementación:** [`app/Services/Source/SourceProfileService.php`](../../app/Services/Source/SourceProfileService.php) (línea aproximada 8).

## EP23 — Informes

### EP23-HU1 — Descargar informe de análisis

- **Archivo:** `EP23-HU1.png`
- **Tipo de evidencia:** Frontend Angular/API
- **Lugar/acción:** GET /api/v1/analyses/{id}/report/pdf y /report/json
- **Cómo capturar:** Abre/descarga ambos formatos y muestra análisis completado.
- **Debes ver en pantalla:** Descargar informe de análisis.
- **Historia:** Como usuario autorizado. quiero descargar el análisis completado como PDF o JSON. para conservar o revisar el resultado fuera de la interfaz..
- **Referencia de implementación:** [`app/Http/Controllers/Api/ReportController.php`](../../app/Http/Controllers/Api/ReportController.php) (línea aproximada 34).

## EP24 — API pública

### EP24-HU1 — Crear y revocar API keys

- **Archivo:** `EP24-HU1.png`
- **Tipo de evidencia:** Frontend Angular
- **Lugar/acción:** http://127.0.0.1:4200/api
- **Cómo capturar:** Crea una API key y muestra la clave solo una vez; luego muestra su revocación.
- **Debes ver en pantalla:** Crear y revocar API keys.
- **Historia:** Como desarrollador que integra FactNode. quiero administrar claves API independientes de mi sesión web. para autenticar una integración de servidor..
- **Referencia de implementación:** [`app/Http/Controllers/Api/ApiKeyController.php`](../../app/Http/Controllers/Api/ApiKeyController.php) (línea aproximada 46).

### EP24-HU2 — Consumir la API pública con límites y uso medido

- **Archivo:** `EP24-HU2.png`
- **Tipo de evidencia:** API pública
- **Lugar/acción:** POST /api/public/v1/analyses con X-FactNode-Key
- **Cómo capturar:** Captura autorización, análisis, estado, informe, uso y un límite/plan.
- **Debes ver en pantalla:** Consumir la API pública con límites y uso medido.
- **Historia:** Como cliente de API. quiero enviar análisis y consultar resultados bajo cuotas de plan. para integrar FactNode y controlar el consumo..
- **Referencia de implementación:** [`public/api-docs/openapi.yaml`](../../public/api-docs/openapi.yaml) (línea aproximada 1).

### EP24-HU3 — Consultar contrato y guía rápida de API

- **Archivo:** `EP24-HU3.png`
- **Tipo de evidencia:** Frontend/contrato
- **Lugar/acción:** http://127.0.0.1:4200/documentacion-api y public/api-docs/openapi.yaml
- **Cómo capturar:** Captura la guía y las rutas autenticadas del contrato.
- **Debes ver en pantalla:** Consultar contrato y guía rápida de API.
- **Historia:** Como desarrollador. quiero consultar el contrato OpenAPI y ejemplos. para integrar la API sin depender del código interno..
- **Referencia de implementación:** [`frontend/src/app/pages/api-docs.ts`](../../frontend/src/app/pages/api-docs.ts) (línea aproximada 33).

## Lista rápida de rutas útiles

| Pantalla | Ruta |
|---|---|
| Analizar | http://127.0.0.1:4200/ |
| Resultado | http://127.0.0.1:4200/analisis/{id} |
| Historial | http://127.0.0.1:4200/historial |
| Fuentes | http://127.0.0.1:4200/fuentes |
| API keys | http://127.0.0.1:4200/api |
| Preferencias | http://127.0.0.1:4200/preferencias |
| Privacidad | http://127.0.0.1:4200/privacidad |
| Documentación | http://127.0.0.1:4200/documentacion-api |
| Registro | http://127.0.0.1:4200/registro |
| Ingreso | http://127.0.0.1:4200/ingresar |

## Endpoints más útiles

| Acción | Request |
|---|---|
| Crear artículo por URL/texto | `POST /api/v1/articles` |
| Crear artículo por OCR | `POST /api/v1/articles/ocr` |
| Iniciar análisis | `POST /api/v1/articles/{article}/analyze` |
| Consultar estado | `GET /api/v1/analyses/{analysis}/status` |
| Consultar resultado | `GET /api/v1/analyses/{analysis}` |
| Historial | `GET /api/v1/analyses` |
| Fuentes | `GET /api/v1/sources` |
| Perfil | `GET /api/v1/sources/{source}/profile` |
| Cuota | `GET /api/v1/auth/quota` |
| Informe PDF | `GET /api/v1/analyses/{analysis}/report/pdf` |
| Informe JSON | `GET /api/v1/analyses/{analysis}/report/json` |
| API pública | `POST /api/public/v1/analyses` |