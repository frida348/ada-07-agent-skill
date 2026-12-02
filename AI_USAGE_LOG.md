# AI Usage Log — ADA-07

Frida Pineda Alvarado. Fecha de las entradas: 2026-12-02. Herramienta: Codex. Las decisiones de diseño se presentan como propuesta de la entrega. La verificación personal de la estudiante queda pendiente.

| Etapa | Prompt u objetivo | Aporte de IA | Decisión e impacto |
| --- | --- | --- | --- |
| Observación | Revisar el PR #2 antes de crear la skill. | Comparó CS-01 y CS-02 con el diff y ejecutó 1 prueba en la base y 3 en el cambio. | Adopté el mismo PR en ambas partes para comparar evidencia equivalente. |
| Authoring | Formular triggers, anti-triggers y un flujo de readiness. | Preparó seis prompts antes de redactar la skill y diseñó la ruta de salida. | Limité el encargo a revisión local y separé solicitudes mixtas de órdenes de merge aisladas. |
| Diseño de script y referencias | Separar criterio profesional de comprobaciones repetibles. | Preparó checklist, severidad y plantilla. Implementó el contrato de reporte en Python. | Dejé el juicio de severidad al modelo y las secciones, IDs y conteos al script. |
| Evaluación y refinamiento | Probar un conteo falso y ejecutar los casos. | Reprodujo la aceptación incorrecta y verificó el rechazo con 1.0.1. Un segundo ensayo suministró evidencia donde el entorno bloqueaba procesos. | Corregí el validador y preservé el estado de la ejecución inicial para distinguir formatos validados de autonomía no comprobada. |
| Auditoría externa | Inspeccionar code-review-and-quality antes de instalar. | Fijó el commit, localizó dos referencias y señaló mutation testing y veredictos como decisiones de ejecución. | Instalé la colección en una copia temporal y restringí la sesión a un reporte local. |
| Comparación profesional | Comparar ambos reportes sobre el mismo diff y verificar sensibilidad. | Aplicó cinco ejes y documentó una mutación detectada por las tres pruebas. | Adoptaría el control de sensibilidad como verificación condicional y conservaría el validador propio de trazabilidad y formato. |
