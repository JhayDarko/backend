# Guía optimizada para capturar evidencias por lotes

> Complementa [`GUIA_CAPTURAS_POR_HISTORIA.md`](./GUIA_CAPTURAS_POR_HISTORIA.md). La guía original conserva el nombre de archivo y el criterio particular de cada HU; este documento organiza las pruebas para reutilizar datos y acciones.

## Objetivo

Capturar primero los flujos que demuestran varias historias a la vez. Reutiliza el mismo artículo, análisis, cuenta y conjunto de resultados siempre que sea válido. No reutilices una imagen para una HU si no muestra directamente el comportamiento que esa HU solicita.

La evidencia puede ser una captura maestra copiada con varios nombres **solo cuando esa misma imagen demuestra cada HU asociada**. No retoques la imagen ni presentes una prueba aprobada si no lo está. Para historias internas (interfaces, modelos, jobs o persistencia), un resultado de pantalla por sí solo puede no probar la implementación: usa el test enfocado, la respuesta API o una consulta real indicada en esta guía.

## Preparación única

1. Inicia los servicios del proyecto con `composer start` o `scripts/start.ps1`. Como alternativa, sigue los comandos manuales de la guía original.
2. Comprueba que respondan el frontend (`http://127.0.0.1:4200`), el backend (normalmente `http://127.0.0.1:8000`) y, para BERT, el servicio de `http://127.0.0.1:8001`.
3. Comprueba que PostgreSQL y Redis estén disponibles y que el worker de cola esté activo para que el análisis pueda terminar.
4. Usa una cuenta ficticia propia y una noticia de prueba accesible. Evita información personal y artículos que requieran iniciar sesión.
5. Ten a mano una carpeta de trabajo con el ID del artículo, del análisis y de la fuente. No incluyas tokens ni claves en esa nota o en las capturas.
6. Conserva los nombres de archivo de la guía original: `EPx-HUy.png`. Captura en PNG con una resolución consistente y texto legible.

## Orden recomendado

### Lote 1: Ingestar una noticia y probar extracción

Haz una sola ingesta correcta por URL. Usa esa respuesta y el artículo creado para las etapas siguientes.

1. Abre la pantalla de analizar o envía `POST /api/v1/articles` desde Postman.
2. Envía una URL pública de prueba y revisa el código HTTP y el JSON.
3. Captura los datos que la respuesta exponga: título, contenido, autor/fecha, dominio, URL canónica e idioma. Esta captura puede respaldar más de una HU de extracción si los campos realmente aparecen.
4. Reenvía la misma URL para comprobar la deduplicación y compara el identificador de artículo. Captura ambas respuestas o el historial de peticiones.
5. Envía una URL inválida o no pública en una petición separada para evidenciar el rechazo seguro. No uses direcciones internas como parte de una prueba que pudiera acceder a servicios reales.
6. Para el manejo de errores de extracción, usa un caso de prueba aprobado o una URL de prueba que falle de manera controlada; no dependas de la caída accidental de un sitio externo.

**HUs que este lote puede cubrir:** `EP1-HU1–HU11` y `EP11-HU2`. La creación normal puede reutilizarse para los campos extraídos y persistidos; deduplicación, validación de URL y error controlado requieren evidencia de sus casos específicos.

**Capturas mínimas recomendadas:** respuesta de ingesta correcta; comparación de duplicado; validación/error. Guarda una copia por HU únicamente cuando esa captura muestre lo que exige la entrada correspondiente de la guía original.

### Lote 2: Iniciar el análisis una sola vez y demostrar que no se duplica

Usa el mismo artículo del Lote 1.

1. Autentícate con la cuenta propietaria del artículo. La ruta autenticada es `POST /api/v1/articles/{article}/analyze`.
2. Envía el `POST` una vez. Guarda el código HTTP, el estado devuelto y `data.id`.
3. Vuelve a enviar el mismo `POST` para el mismo artículo y usuario.
4. Compara las respuestas: el primer envío debe ser `202 Accepted`, el segundo `200 OK`, y ambos deben contener el mismo `data.id`.
5. Consulta `GET /api/v1/analyses/{analysis}/status` y luego `GET /api/v1/analyses/{analysis}`. Guarda el mismo ID para abrir `http://127.0.0.1:4200/analisis/{id}`.
6. Captura las respuestas de las dos solicitudes juntas si la herramienta lo permite; si no, toma dos capturas sin cerrar el historial de peticiones.

**HUs que este lote puede cubrir:** `EP2-HU1–HU7`, `EP10-HU9`, `EP11-HU3–HU4`, `EP15-HU2` y `EP17-HU3`. Para los estados `pending`/`processing`, captura la respuesta o pantalla mientras ocurren realmente; no inventes ni fuerces estados en la imagen. El caso de error seguro de `EP2-HU8` requiere su propia respuesta de error controlado.

> Nota: `http://127.0.0.1:4200/analisis/{id}` es la vista del análisis; no es la petición que inicia el análisis. La ruta pública con API key es distinta: `POST /api/public/v1/analyses`.

### Lote 3: Reutilizar el análisis completado

Deja que el worker termine el análisis del mismo artículo. No crees otro artículo para cada historia. Usa distintas secciones de la misma página de resultado y el JSON de `GET /api/v1/analyses/{analysis}`.

1. Captura la vista general con puntaje, veredicto, confianza, síntesis y limitaciones.
2. Captura la sección de claims con sus entidades/datos y estados de verificación.
3. Captura la sección de fact-checks y evidencias mostrando claim relacionado, título/fuente y URL.
4. Captura el detalle del perfil o calidad de fuente cuando esté visible.
5. Captura la respuesta API que muestre los recursos y datos estructurados que la interfaz no presente.
6. Abre el historial y localiza el análisis existente. Usa el mismo registro para la historia de paginación/filtros; demuestra el filtro solo si encuentras datos que lo hagan significativo.
7. Descarga el informe PDF y el JSON del mismo análisis completado.

**HUs que pueden compartir este conjunto de datos:** `EP3-HU1–HU11`, `EP5-HU1–HU10`, `EP6-HU1–HU10`, `EP7-HU1–HU8`, `EP8-HU1–HU12`, `EP9-HU1–HU13`, `EP10-HU1–HU8`, `EP11-HU4–HU9`, `EP15-HU5`, `EP17-HU4–HU6` y `EP23-HU1`.

**Importante:** una captura del resultado respalda el comportamiento observable (por ejemplo, claims extraídos o score mostrado), pero no prueba por sí sola que exista una interfaz de proveedor, un DTO o un job. Para esas HUs, agrega una salida de test enfocado o una respuesta API que evidencie el comportamiento técnico. Para `EP5` y `EP6`, si no hay credenciales o cuota de proveedores, usa el mock/test aprobado que indique la guía; no muestres una respuesta fabricada como si fuera de un proveedor real.

### Lote 4: Microservicio BERT

1. Abre `http://127.0.0.1:8001/health` y captura el servicio saludable.
2. Abre `http://127.0.0.1:8001/docs`, ejecuta `POST /classify` con texto de prueba y captura la petición y respuesta.
3. Usa el análisis del Lote 3 para mostrar la predicción persistida en el resultado o API.

**HUs que puede cubrir:** `EP4-HU1–HU10`. La prueba de `/classify` y el resultado persistido son más útiles que capturar solo la página `/health`. Si alguna HU se refiere específicamente a un job o ejecución en paralelo, acompaña la captura con el test enfocado correspondiente.

### Lote 5: OCR

1. En la pantalla de analizar, selecciona la opción de captura y sube una imagen ficticia JPG, PNG o WebP.
2. Captura el nombre/tamaño del archivo seleccionado.
3. Ejecuta el OCR y captura el texto reconocido y el artículo generado.
4. No muestres la imagen original si contiene información personal.

**HUs que puede cubrir:** `EP17-HU7`, `EP19-HU1` y `EP19-HU2`.

### Lote 6: Cuenta, historial y preferencias

Conserva una sola sesión autenticada durante este lote.

1. Captura el registro y luego el ingreso de la cuenta de prueba; oculta contraseñas y códigos.
2. En `/historial`, muestra los análisis de esa cuenta y aplica un filtro disponible.
3. En `/preferencias`, cambia una preferencia, guarda y muestra que se mantuvo al recargar.
4. En `/`, consulta la cuota. Para probar límites o eliminación de cuenta, usa una cuenta descartable y una prueba controlada; no borres una cuenta personal.
5. Para propiedad/privacidad, consulta un recurso como propietario y luego como otro usuario de prueba; captura el acceso permitido y el rechazo `401`/`403`.

**HUs que puede cubrir:** `EP18-HU1–HU7`, `EP17-HU1` y `EP17-HU9` (esta última requiere además capturar las páginas públicas de privacidad y documentación).

### Lote 7: Fuentes

1. Abre `/fuentes` y captura la lista.
2. Abre el perfil de una fuente de prueba y captura los datos históricos y señales mostradas.
3. Si la fuente aparece en el análisis del Lote 3, usa el mismo dominio para relacionar evidencia, perfil y scoring.

**HUs que puede cubrir:** `EP7-HU1–HU8` y `EP20-HU1`. La clasificación institucional/académica/fact-checker debe ser visible en la respuesta o respaldada por una prueba si la pantalla no la expone.

### Lote 8: API keys y API pública

1. En `/api`, crea una clave de prueba.
2. No guardes ni captures la clave completa. Si la pantalla solo la muestra una vez, ocúltala antes de capturar o usa una clave descartable y redacta el secreto sin ocultar el estado de creación.
3. Revoca la clave y captura el estado revocado.
4. Para la API pública, envía `POST /api/public/v1/analyses` con la clave en `X-FactNode-Key`; captura solicitud y respuesta sin que el valor del encabezado sea visible.
5. Consulta estado, resultado/uso y límite de plan con la misma clave.
6. Abre `/documentacion-api` y muestra los endpoints y ejemplos.

**HUs que puede cubrir:** `EP24-HU1–HU3` y partes de `EP17-HU9`.

### Lote 9: Base de datos

1. Abre PostgreSQL desde pgAdmin o `psql`.
2. En una consulta, muestra las tablas y columnas relacionadas con el modelo de datos descrito por la HU.
3. Para persistencia, consulta filas del mismo artículo/análisis/claims de los lotes anteriores; muestra sus IDs o relaciones y evita datos personales.
4. Guarda una captura por conjunto de tablas si no caben legiblemente en una sola imagen.

**HUs que puede cubrir:** `EP12-HU1–HU11`. La captura debe mostrar el resultado de la consulta real, no solo el nombre de una migración en el editor.

### Lote 10: Pruebas, Docker y CI

1. Para modelos, contratos, servicios, jobs, fallbacks e idempotencia, ejecuta las pruebas enfocadas existentes. Captura el comando y el resumen aprobado con el nombre de la prueba visible.
2. Para pruebas de integración opcionales con servicios externos, ejecuta solo cuando las credenciales estén configuradas; si no, usa el mock/test aprobado.
3. Para Docker, captura `docker compose ps` con los servicios y su estado. Si hace falta, agrega `docker compose logs --tail=30` del servicio relevante.
4. Para CI, abre el workflow del repositorio y captura el run verde con el nombre de los jobs.

**HUs que puede cubrir:** `EP13-HU1–HU12`, `EP16-HU1–HU2` y las HUs técnicas de `EP3–EP10` que no queden demostradas directamente por la interfaz, API o base de datos.

## Guardado y revisión

1. Conserva una captura maestra por acción.
2. Copia esa imagen con los nombres de HU pertinentes solo cuando la evidencia sea válida para todas ellas. Usa el identificador exacto solicitado en la guía original.
3. No reutilices una captura de éxito para una HU de error, seguridad, duplicación, fallback o límite; cada una necesita el resultado específico.
4. Revisa las imágenes en `ss` y confirma que no haya tokens, contraseñas, correos reales, claves API completas, rutas locales sensibles ni datos ajenos.
5. Marca las HUs sin evidencia como pendientes; no sustituyas la prueba que falta con una captura de código o de una pantalla no relacionada.

## Referencia rápida de rutas

| Acción | Ruta |
|---|---|
| Analizar noticia | `http://127.0.0.1:4200/` |
| Ver análisis | `http://127.0.0.1:4200/analisis/{id}` |
| Historial | `http://127.0.0.1:4200/historial` |
| Fuentes | `http://127.0.0.1:4200/fuentes` |
| Preferencias | `http://127.0.0.1:4200/preferencias` |
| API keys | `http://127.0.0.1:4200/api` |
| Documentación de API | `http://127.0.0.1:4200/documentacion-api` |
| Iniciar análisis autenticado | `POST /api/v1/articles/{article}/analyze` |
| Consultar estado | `GET /api/v1/analyses/{analysis}/status` |
| Consultar resultado | `GET /api/v1/analyses/{analysis}` |
| API pública | `POST /api/public/v1/analyses` |
| Salud BERT | `http://127.0.0.1:8001/health` |
| Documentación BERT | `http://127.0.0.1:8001/docs` |
