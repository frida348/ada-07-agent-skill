# Comparación de skills sobre el PR #2

| Dimensión | Mi skill | Skill profesional | Conclusión |
| --- | --- | --- | --- |
| Routing | 6/6 solicitudes aceptadas o excluidas según el caso | Cubre diffs y cambios propios o ajenos | Conservo la entrada enfocada en readiness. |
| Alcance | Draft-Only con decisión explícita | Usa un veredicto de aprobación o cambios | Mantengo el veredicto como recomendación y la decisión en manos del revisor. |
| Profundidad | Checklist breve y trazabilidad | Tests primero y cinco ejes por archivo | Uso los cinco ejes cuando el tamaño o el riesgo del cambio lo ameriten. |
| Corrección | Vincula CS-01 y CS-02 con casos concretos | Identifica el defecto preexistente como FYI | Llevaría esa distinción a la guía local. |
| Arquitectura | Confirma que no cambiaron límites ni dependencias | Razona por qué la política pertenece a search_names | Añadiría una comprobación de responsabilidad al tocar código compartido. |
| Seguridad | Revisa manejo de entradas y permisos pertinentes | Explica que el término solo se usa en una comparación en memoria | Ambas deben acotar sus conclusiones al diff inspeccionado. |
| Rendimiento | El checklist permite registrar riesgos pertinentes | Identifica que una consulta en blanco evita recorrer la lista | Incorporaría una pregunta de costo bajo demanda. |
| Pruebas | Tres casos automatizados y formato comprobable | Mutación controlada con fallos al invertir la guarda | El experimento añade evidencia sobre sensibilidad de la suite. |
| Severidad | MUST FIX, SHOULD FIX, OPTIONAL | Critical, requerido, Nit, Optional y FYI | El conteo fijo facilita el curso. FYI ayuda a separar contexto. |
| Revisión humana | Campo obligatorio validado por script | Veredicto local más amplio durante el ensayo | Conservaría el campo obligatorio. |
| Referencias y composición | Checklist y severidad cargados al usarse | Checklists especializados y otras skills | Compondría sólo cuando cambie la decisión. |
| Reutilización | Ruta de salida, plantilla y validador estables | Aplica a más tipos de cambios | Probaría ambos enfoques en un proyecto con requisitos en conflicto y pruebas incompletas. |

## Dos ejemplos de evidencia accionable

1. **Sensibilidad de pruebas.** El reporte profesional propone verificar que la suite detecta la guarda invertida. En el clon temporal, el cambio produjo cinco fallos contando subcasos. Al recuperar el archivo las tres pruebas pasaron. Esta evidencia es más fuerte que inferir cobertura sólo por leer el nombre de la prueba.
2. **Regla a caso verificable.** El reporte propio vincula CS-02 con `test_blank_queries_return_no_results` y `test_trims_whitespace_around_query`. Un revisor puede localizar en seguida qué defensa cubre vacío y cuál cubre el recorte de consultas no vacías. El validador garantiza que la salida conserve un bloque de evidencia y la decisión humana.

## Reflexión

1. Dejé al LLM relacionar evidencia y severidad. El script decide cuántos hallazgos hay y si el documento cumple la estructura.
2. Moví checklist y severidad a referencias porque se usan en momentos distintos del flujo.
3. La descripción funciona como puerta de entrada. Resume solicitudes de readiness y excluye operaciones de GitHub y explicaciones generales.
4. La orden de merge fue el negativo más cercano al dominio. En una solicitud mixta, la revisión sigue siendo útil y la ejecución de la fusión queda fuera.
5. MCP me dio acceso a metadatos del PR. La skill me indicó qué hacer con ese dato y cuándo contrastarlo con las pruebas.
6. El script devolvió un código de salida reproducible al detectar un conteo falso.
7. Dar escritura a esta revisión permitiría que una inferencia del agente se convierta en un comentario, una aprobación o una integración prematura.
8. La versión 1.0.1 empezó a comprobar conteos e IDs. El mismo reporte incorrecto cambió de exit 0 a exit 1.
9. Los casos positivos cubrieron solicitudes con tres formas distintas y el mismo contrato de salida funcionó para PR, rama y solicitud mixta. Sólo evalué un cambio de código.
10. Convertiría la revisión de criterios de aceptación en una skill con trazabilidad y detección de casos faltantes.
11. La diferencia más visible fue la revisión profesional por ejes y la comprobación de que una prueba pueda fallar por la causa correcta.
12. El flujo extenso ayuda a explicar arquitectura y desempeño. Requiere más contexto y puede sugerir verificaciones poco útiles en un diff pequeño.
13. Antes de adoptar una skill empresarial fijaría la versión, revisaría comandos y referencias, restringiría permisos y comprobaría que una actualización requiera aprobación.
14. En v2 agregaría un control de procedencia del hallazgo y una mutación opcional para cambios de lógica. Mediría falsos positivos en cambios con defectos preexistentes y exigiría una suite que falle con la mutación y pase tras restaurarla.

En este cambio, la revisión profesional aportó más evidencia sobre la sensibilidad de pruebas. La revisión propia dejó más clara la trazabilidad y dio un formato fácil de validar. Evitaría aplicar umbrales de tamaño rígidos y un criterio genérico de aprobación a cualquier proyecto del curso.

[Reporte propio](pr-readiness-review.md)
[Reporte profesional](professional-skill-review.md)
