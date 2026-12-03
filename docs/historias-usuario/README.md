# Dossier de historias de usuario — FactNode

> Capturas visuales de evidencia de implementación y estimación Planning Poker para las 164 HU del catálogo Trello.

## Criterio y alcance

Cada captura PNG reúne una muestra literal del repositorio (con ruta y líneas) y una propuesta de estimación Fibonacci. El mismo contenido está disponible en SVG editable. Las estimaciones de Jhojander y Daniel son **referenciales**, calculadas para esta documentación: no representan votos reales ni se atribuyen como decisiones históricas.

## Método de estimación

- Secuencia: **1, 2, 3, 5, 8, 13** puntos; se considera tamaño relativo, esfuerzo, integración, incertidumbre y criterios de aceptación.
- Jhojander representa la estimación base por alcance de implementación; Daniel incorpora un escalón Fibonacci cuando el título implica proveedor externo, integración o incertidumbre técnica explícita.
- El consenso es la opción Fibonacci más cercana al promedio de ambas estimaciones (en empate, la menor). No se incluyen 0, ½ ni valores fuera de la secuencia.
- Los puntos no equivalen a horas. Como el README no registra velocidad histórica del equipo, no se infiere velocidad real ni se asignan puntos por una cadencia de sprint supuesta.

## Resumen de consensos propuestos

| Puntos Fibonacci | Historias |
|---:|---:|
| 1 | 0 |
| 2 | 44 |
| 3 | 76 |
| 5 | 25 |
| 8 | 16 |
| 13 | 3 |

## Uso de las fichas

Las capturas son PNG con formato idéntico y una imagen por HU. Cada archivo muestra ruta, líneas y muestra real del repositorio asociada. Las versiones SVG editables conservan el mismo contenido. La HU debe leerse junto con los criterios del [catálogo Trello](../trello/README.md).

## Índice

| Historia | Historia de usuario | Consenso | Evidencia |
|---|---|---:|---|
| EP1-HU1 | Crear endpoint para recepción de URL. | 3 | [Ver ficha](fichas/ep1-hu1.png) |
| EP1-HU2 | Validar URLs públicas y seguras. | 3 | [Ver ficha](fichas/ep1-hu2.png) |
| EP1-HU3 | Extraer título de la noticia. | 3 | [Ver ficha](fichas/ep1-hu3.png) |
| EP1-HU4 | Extraer contenido principal. | 3 | [Ver ficha](fichas/ep1-hu4.png) |
| EP1-HU5 | Extraer autor y fecha de publicación. | 3 | [Ver ficha](fichas/ep1-hu5.png) |
| EP1-HU6 | Extraer dominio y URL canónica. | 3 | [Ver ficha](fichas/ep1-hu6.png) |
| EP1-HU7 | Procesar metadatos JSON-LD y Open Graph. | 2 | [Ver ficha](fichas/ep1-hu7.png) |
| EP1-HU8 | Implementar deduplicación mediante SHA-256. | 2 | [Ver ficha](fichas/ep1-hu8.png) |
| EP1-HU9 | Persistir artículo y fuente en PostgreSQL. | 3 | [Ver ficha](fichas/ep1-hu9.png) |
| EP1-HU10 | Manejar errores de extracción. | 3 | [Ver ficha](fichas/ep1-hu10.png) |
| EP1-HU11 | Normalizar idioma de artículos. | 3 | [Ver ficha](fichas/ep1-hu11.png) |
| EP2-HU1 | Crear entidad Analysis. | 3 | [Ver ficha](fichas/ep2-hu1.png) |
| EP2-HU2 | Asociar análisis con artículo. | 3 | [Ver ficha](fichas/ep2-hu2.png) |
| EP2-HU3 | Implementar estados pending, processing, completed y failed. | 3 | [Ver ficha](fichas/ep2-hu3.png) |
| EP2-HU4 | Evitar análisis duplicados. | 2 | [Ver ficha](fichas/ep2-hu4.png) |
| EP2-HU5 | Crear endpoint POST /articles/{article}/analyze. | 3 | [Ver ficha](fichas/ep2-hu5.png) |
| EP2-HU6 | Implementar respuesta 202 Accepted. | 2 | [Ver ficha](fichas/ep2-hu6.png) |
| EP2-HU7 | Implementar consulta del análisis. | 3 | [Ver ficha](fichas/ep2-hu7.png) |
| EP2-HU8 | Manejar errores sin exponer información interna. | 3 | [Ver ficha](fichas/ep2-hu8.png) |
| EP3-HU1 | Crear modelo Claim. | 3 | [Ver ficha](fichas/ep3-hu1.png) |
| EP3-HU2 | Crear AiProviderInterface. | 2 | [Ver ficha](fichas/ep3-hu2.png) |
| EP3-HU3 | Implementar GeminiProvider. | 8 | [Ver ficha](fichas/ep3-hu3.png) |
| EP3-HU4 | Implementar Structured Outputs mediante JSON Schema. | 2 | [Ver ficha](fichas/ep3-hu4.png) |
| EP3-HU5 | Extraer claims principales. | 3 | [Ver ficha](fichas/ep3-hu5.png) |
| EP3-HU6 | Extraer entidades. | 3 | [Ver ficha](fichas/ep3-hu6.png) |
| EP3-HU7 | Extraer fechas, cifras y lugares. | 3 | [Ver ficha](fichas/ep3-hu7.png) |
| EP3-HU8 | Detectar posibles red flags. | 2 | [Ver ficha](fichas/ep3-hu8.png) |
| EP3-HU9 | Validar respuesta de Gemini. | 8 | [Ver ficha](fichas/ep3-hu9.png) |
| EP3-HU10 | Deduplicar claims mediante fingerprint. | 3 | [Ver ficha](fichas/ep3-hu10.png) |
| EP3-HU11 | Persistir claims de forma idempotente. | 3 | [Ver ficha](fichas/ep3-hu11.png) |
| EP4-HU1 | Crear ClassifierProviderInterface. | 2 | [Ver ficha](fichas/ep4-hu1.png) |
| EP4-HU2 | Crear ClassificationResult. | 3 | [Ver ficha](fichas/ep4-hu2.png) |
| EP4-HU3 | Implementar BertFakeNewsProvider. | 8 | [Ver ficha](fichas/ep4-hu3.png) |
| EP4-HU4 | Crear microservicio Python. | 8 | [Ver ficha](fichas/ep4-hu4.png) |
| EP4-HU5 | Integrar FastAPI. | 3 | [Ver ficha](fichas/ep4-hu5.png) |
| EP4-HU6 | Integrar Transformers. | 2 | [Ver ficha](fichas/ep4-hu6.png) |
| EP4-HU7 | Implementar endpoint /classify. | 3 | [Ver ficha](fichas/ep4-hu7.png) |
| EP4-HU8 | Crear ClassifyArticleJob. | 3 | [Ver ficha](fichas/ep4-hu8.png) |
| EP4-HU9 | Persistir ModelPrediction. | 3 | [Ver ficha](fichas/ep4-hu9.png) |
| EP4-HU10 | Ejecutar BERT en paralelo con extracción de claims. | 13 | [Ver ficha](fichas/ep4-hu10.png) |
| EP5-HU1 | Crear FactCheckProviderInterface. | 2 | [Ver ficha](fichas/ep5-hu1.png) |
| EP5-HU2 | Implementar GoogleFactCheckProvider. | 5 | [Ver ficha](fichas/ep5-hu2.png) |
| EP5-HU3 | Crear FactCheckRatingNormalizer. | 3 | [Ver ficha](fichas/ep5-hu3.png) |
| EP5-HU4 | Crear FactCheckService. | 3 | [Ver ficha](fichas/ep5-hu4.png) |
| EP5-HU5 | Crear VerifyClaimJob. | 3 | [Ver ficha](fichas/ep5-hu5.png) |
| EP5-HU6 | Buscar cada claim relevante. | 3 | [Ver ficha](fichas/ep5-hu6.png) |
| EP5-HU7 | Persistir publisher y URL. | 3 | [Ver ficha](fichas/ep5-hu7.png) |
| EP5-HU8 | Persistir rating textual. | 3 | [Ver ficha](fichas/ep5-hu8.png) |
| EP5-HU9 | Asociar fact-check con evidencia. | 5 | [Ver ficha](fichas/ep5-hu9.png) |
| EP5-HU10 | Continuar el pipeline cuando Google no encuentre resultados. | 2 | [Ver ficha](fichas/ep5-hu10.png) |
| EP6-HU1 | Crear SearchProviderInterface. | 2 | [Ver ficha](fichas/ep6-hu1.png) |
| EP6-HU2 | Implementar Tavily. | 2 | [Ver ficha](fichas/ep6-hu2.png) |
| EP6-HU3 | Implementar Brave como fallback. | 8 | [Ver ficha](fichas/ep6-hu3.png) |
| EP6-HU4 | Crear EvidenceSearchService. | 3 | [Ver ficha](fichas/ep6-hu4.png) |
| EP6-HU5 | Crear SearchClaimEvidenceJob. | 3 | [Ver ficha](fichas/ep6-hu5.png) |
| EP6-HU6 | Buscar evidencia por claim. | 5 | [Ver ficha](fichas/ep6-hu6.png) |
| EP6-HU7 | Deduplicar resultados. | 2 | [Ver ficha](fichas/ep6-hu7.png) |
| EP6-HU8 | Persistir evidencias. | 5 | [Ver ficha](fichas/ep6-hu8.png) |
| EP6-HU9 | Asociar evidencias con verificaciones. | 5 | [Ver ficha](fichas/ep6-hu9.png) |
| EP6-HU10 | Manejar indisponibilidad de proveedores. | 5 | [Ver ficha](fichas/ep6-hu10.png) |
| EP7-HU1 | Crear SourceAnalysisService. | 3 | [Ver ficha](fichas/ep7-hu1.png) |
| EP7-HU2 | Crear SourceAnalysisResult. | 3 | [Ver ficha](fichas/ep7-hu2.png) |
| EP7-HU3 | Detectar dominios institucionales. | 2 | [Ver ficha](fichas/ep7-hu3.png) |
| EP7-HU4 | Identificar fuentes académicas. | 3 | [Ver ficha](fichas/ep7-hu4.png) |
| EP7-HU5 | Reconocer fact-checkers acreditados. | 2 | [Ver ficha](fichas/ep7-hu5.png) |
| EP7-HU6 | Utilizar reputación configurada de fuentes. | 3 | [Ver ficha](fichas/ep7-hu6.png) |
| EP7-HU7 | Diferenciar fuentes primarias y secundarias. | 3 | [Ver ficha](fichas/ep7-hu7.png) |
| EP7-HU8 | Incorporar calidad de fuente al scoring. | 3 | [Ver ficha](fichas/ep7-hu8.png) |
| EP8-HU1 | Crear AnalystProviderInterface. | 2 | [Ver ficha](fichas/ep8-hu1.png) |
| EP8-HU2 | Crear GeminiAnalystProvider. | 8 | [Ver ficha](fichas/ep8-hu2.png) |
| EP8-HU3 | Crear GeminiAnalystService. | 8 | [Ver ficha](fichas/ep8-hu3.png) |
| EP8-HU4 | Crear AnalystSynthesisResult. | 3 | [Ver ficha](fichas/ep8-hu4.png) |
| EP8-HU5 | Crear AnalystClaimEvaluation. | 3 | [Ver ficha](fichas/ep8-hu5.png) |
| EP8-HU6 | Incorporar BERT como contexto. | 8 | [Ver ficha](fichas/ep8-hu6.png) |
| EP8-HU7 | Incorporar fact-checks. | 2 | [Ver ficha](fichas/ep8-hu7.png) |
| EP8-HU8 | Incorporar evidencia web. | 5 | [Ver ficha](fichas/ep8-hu8.png) |
| EP8-HU9 | Incorporar análisis de fuentes. | 3 | [Ver ficha](fichas/ep8-hu9.png) |
| EP8-HU10 | Implementar respuesta estructurada. | 2 | [Ver ficha](fichas/ep8-hu10.png) |
| EP8-HU11 | Implementar protección contra alucinaciones. | 2 | [Ver ficha](fichas/ep8-hu11.png) |
| EP8-HU12 | Implementar retry y fallback de modelos. | 8 | [Ver ficha](fichas/ep8-hu12.png) |
| EP9-HU1 | Crear CredibilityScoreService. | 5 | [Ver ficha](fichas/ep9-hu1.png) |
| EP9-HU2 | Crear ScoreResult. | 5 | [Ver ficha](fichas/ep9-hu2.png) |
| EP9-HU3 | Implementar evidence_score. | 5 | [Ver ficha](fichas/ep9-hu3.png) |
| EP9-HU4 | Implementar source_quality_score. | 5 | [Ver ficha](fichas/ep9-hu4.png) |
| EP9-HU5 | Implementar corroboration_score. | 5 | [Ver ficha](fichas/ep9-hu5.png) |
| EP9-HU6 | Implementar independence_score. | 5 | [Ver ficha](fichas/ep9-hu6.png) |
| EP9-HU7 | Implementar consistency_score. | 5 | [Ver ficha](fichas/ep9-hu7.png) |
| EP9-HU8 | Implementar language_score. | 5 | [Ver ficha](fichas/ep9-hu8.png) |
| EP9-HU9 | Implementar transparency_score. | 5 | [Ver ficha](fichas/ep9-hu9.png) |
| EP9-HU10 | Implementar pesos configurables. | 2 | [Ver ficha](fichas/ep9-hu10.png) |
| EP9-HU11 | Implementar confidence_score. | 5 | [Ver ficha](fichas/ep9-hu11.png) |
| EP9-HU12 | Implementar veredicto final. | 2 | [Ver ficha](fichas/ep9-hu12.png) |
| EP9-HU13 | Persistir metadata del cálculo. | 3 | [Ver ficha](fichas/ep9-hu13.png) |
| EP10-HU1 | Crear AnalyzeArticleJob. | 3 | [Ver ficha](fichas/ep10-hu1.png) |
| EP10-HU2 | Ejecutar extracción y BERT en paralelo. | 13 | [Ver ficha](fichas/ep10-hu2.png) |
| EP10-HU3 | Ejecutar verificación de claims. | 3 | [Ver ficha](fichas/ep10-hu3.png) |
| EP10-HU4 | Ejecutar búsqueda de evidencias. | 5 | [Ver ficha](fichas/ep10-hu4.png) |
| EP10-HU5 | Ejecutar análisis de fuentes. | 3 | [Ver ficha](fichas/ep10-hu5.png) |
| EP10-HU6 | Ejecutar Gemini Analyst. | 8 | [Ver ficha](fichas/ep10-hu6.png) |
| EP10-HU7 | Ejecutar scoring determinista. | 2 | [Ver ficha](fichas/ep10-hu7.png) |
| EP10-HU8 | Crear FinalizeAnalysisJob. | 3 | [Ver ficha](fichas/ep10-hu8.png) |
| EP10-HU9 | Implementar idempotencia. | 2 | [Ver ficha](fichas/ep10-hu9.png) |
| EP10-HU10 | Utilizar Redis Queue. | 8 | [Ver ficha](fichas/ep10-hu10.png) |
| EP11-HU1 | Crear API /api/v1. | 3 | [Ver ficha](fichas/ep11-hu1.png) |
| EP11-HU2 | POST /articles. | 2 | [Ver ficha](fichas/ep11-hu2.png) |
| EP11-HU3 | POST /articles/{article}/analyze. | 2 | [Ver ficha](fichas/ep11-hu3.png) |
| EP11-HU4 | GET /analyses/{analysis}. | 2 | [Ver ficha](fichas/ep11-hu4.png) |
| EP11-HU5 | Crear ArticleResource. | 2 | [Ver ficha](fichas/ep11-hu5.png) |
| EP11-HU6 | Crear SourceResource. | 2 | [Ver ficha](fichas/ep11-hu6.png) |
| EP11-HU7 | Crear AnalysisResource. | 2 | [Ver ficha](fichas/ep11-hu7.png) |
| EP11-HU8 | Crear ScoreResource. | 2 | [Ver ficha](fichas/ep11-hu8.png) |
| EP11-HU9 | Crear ModelPredictionResource. | 2 | [Ver ficha](fichas/ep11-hu9.png) |
| EP11-HU10 | Implementar rate limiting. | 2 | [Ver ficha](fichas/ep11-hu10.png) |
| EP11-HU11 | Evitar exposición de errores internos. | 3 | [Ver ficha](fichas/ep11-hu11.png) |
| EP12-HU1 | Crear sources. | 3 | [Ver ficha](fichas/ep12-hu1.png) |
| EP12-HU2 | Crear articles. | 3 | [Ver ficha](fichas/ep12-hu2.png) |
| EP12-HU3 | Crear analyses. | 3 | [Ver ficha](fichas/ep12-hu3.png) |
| EP12-HU4 | Crear claims. | 3 | [Ver ficha](fichas/ep12-hu4.png) |
| EP12-HU5 | Crear claim_verifications. | 3 | [Ver ficha](fichas/ep12-hu5.png) |
| EP12-HU6 | Crear evidences. | 3 | [Ver ficha](fichas/ep12-hu6.png) |
| EP12-HU7 | Crear verification_evidence. | 3 | [Ver ficha](fichas/ep12-hu7.png) |
| EP12-HU8 | Crear scores. | 5 | [Ver ficha](fichas/ep12-hu8.png) |
| EP12-HU9 | Crear model_predictions. | 3 | [Ver ficha](fichas/ep12-hu9.png) |
| EP12-HU10 | Agregar metadata JSON. | 2 | [Ver ficha](fichas/ep12-hu10.png) |
| EP12-HU11 | Configurar PostgreSQL. | 2 | [Ver ficha](fichas/ep12-hu11.png) |
| EP13-HU1 | Tests de extracción de claims. | 3 | [Ver ficha](fichas/ep13-hu1.png) |
| EP13-HU2 | Tests de Gemini Provider. | 8 | [Ver ficha](fichas/ep13-hu2.png) |
| EP13-HU3 | Tests de BERT. | 8 | [Ver ficha](fichas/ep13-hu3.png) |
| EP13-HU4 | Tests de Google Fact Check. | 2 | [Ver ficha](fichas/ep13-hu4.png) |
| EP13-HU5 | Tests de búsqueda. | 2 | [Ver ficha](fichas/ep13-hu5.png) |
| EP13-HU6 | Tests de Source Analysis. | 2 | [Ver ficha](fichas/ep13-hu6.png) |
| EP13-HU7 | Tests de Gemini Analyst. | 8 | [Ver ficha](fichas/ep13-hu7.png) |
| EP13-HU8 | Tests de Credibility Score. | 5 | [Ver ficha](fichas/ep13-hu8.png) |
| EP13-HU9 | Tests de FinalizeAnalysisJob. | 3 | [Ver ficha](fichas/ep13-hu9.png) |
| EP13-HU10 | Tests del pipeline completo. | 13 | [Ver ficha](fichas/ep13-hu10.png) |
| EP13-HU11 | Factories de modelos. | 3 | [Ver ficha](fichas/ep13-hu11.png) |
| EP13-HU12 | Integración opcional con Gemini. | 8 | [Ver ficha](fichas/ep13-hu12.png) |
| EP15-HU2 | Consultar el estado del análisis | 3 | [Ver ficha](fichas/ep15-hu2.png) |
| EP15-HU5 | Consultar historial paginado | 5 | [Ver ficha](fichas/ep15-hu5.png) |
| EP16-HU1 | Levantar servicios locales con Docker Compose | 3 | [Ver ficha](fichas/ep16-hu1.png) |
| EP16-HU2 | Validar cambios con GitHub Actions | 3 | [Ver ficha](fichas/ep16-hu2.png) |
| EP17-HU1 | Estructura de frontend y consumo de API | 3 | [Ver ficha](fichas/ep17-hu1.png) |
| EP17-HU2 | Ingresar noticias para analizar | 3 | [Ver ficha](fichas/ep17-hu2.png) |
| EP17-HU3 | Ver el estado del análisis | 3 | [Ver ficha](fichas/ep17-hu3.png) |
| EP17-HU4 | Consultar el resultado | 3 | [Ver ficha](fichas/ep17-hu4.png) |
| EP17-HU5 | Revisar claims y verificaciones | 3 | [Ver ficha](fichas/ep17-hu5.png) |
| EP17-HU6 | Abrir las evidencias | 5 | [Ver ficha](fichas/ep17-hu6.png) |
| EP17-HU7 | Subir una captura seleccionando o arrastrando un archivo | 2 | [Ver ficha](fichas/ep17-hu7.png) |
| EP17-HU8 | Mostrar y editar el título del artículo | 3 | [Ver ficha](fichas/ep17-hu8.png) |
| EP17-HU9 | Consultar privacidad y documentación de API | 3 | [Ver ficha](fichas/ep17-hu9.png) |
| EP18-HU1 | Crear una cuenta e iniciar sesión | 3 | [Ver ficha](fichas/ep18-hu1.png) |
| EP18-HU2 | Proteger los recursos por propietario | 3 | [Ver ficha](fichas/ep18-hu2.png) |
| EP18-HU3 | Consultar historial personal | 5 | [Ver ficha](fichas/ep18-hu3.png) |
| EP18-HU4 | Iniciar sesión o vincular cuenta con Google | 2 | [Ver ficha](fichas/ep18-hu4.png) |
| EP18-HU5 | Renovar y revocar tokens de sesión | 2 | [Ver ficha](fichas/ep18-hu5.png) |
| EP18-HU6 | Gestionar preferencias de visualización | 2 | [Ver ficha](fichas/ep18-hu6.png) |
| EP18-HU7 | Consultar cuotas y borrar mi cuenta | 8 | [Ver ficha](fichas/ep18-hu7.png) |
| EP19-HU1 | Enviar una captura de noticia | 2 | [Ver ficha](fichas/ep19-hu1.png) |
| EP19-HU2 | Extraer y seleccionar texto mediante OCR | 3 | [Ver ficha](fichas/ep19-hu2.png) |
| EP20-HU1 | Consultar perfil de una fuente | 5 | [Ver ficha](fichas/ep20-hu1.png) |
| EP23-HU1 | Descargar informe de análisis | 5 | [Ver ficha](fichas/ep23-hu1.png) |
| EP24-HU1 | Crear y revocar API keys | 3 | [Ver ficha](fichas/ep24-hu1.png) |
| EP24-HU2 | Consumir la API pública con límites y uso medido | 3 | [Ver ficha](fichas/ep24-hu2.png) |
| EP24-HU3 | Consultar contrato y guía rápida de API | 2 | [Ver ficha](fichas/ep24-hu3.png) |

**Total documentado:** 164 HU · **Fichas generadas:** 164
