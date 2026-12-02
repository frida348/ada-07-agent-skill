# Professional Skill Study

## Fuente e instalación
Elegí `code-review-and-quality` de Addy Osmani porque revisa un diff antes de integrar cambios, el mismo problema de mi skill. Fijé la colección a `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74`. El instalador listó y copió 26 skills a una copia temporal de ADA-06. Codex usó `%TEMP%\ada07-professional-368f\.agents\skills\code-review-and-quality\SKILL.md` en una sesión nueva.

## Anatomía
- **Routing.** Abarca revisiones de cambios propios, ajenos y suministrados como diff. El criterio es más amplio que un PR formal.
- **Workflow.** Entiende el propósito, inspecciona pruebas primero, evalúa implementación, descarta falsos positivos contra llamadores y distingue regresiones del PR de defectos preexistentes. Antes de verificar exige confirmar referencia y limpieza de la copia.
- **Ejes.** Corrección, legibilidad y simplicidad, arquitectura, seguridad y rendimiento.
- **Severidad.** Critical y cambios requeridos pesan en el veredicto. Nit, Optional y Consider son sugerencias. FYI conserva contexto sin acción.
- **Verificación.** Solicita evidencia de ejecución y puede probar sensibilidad de la suite mediante una alteración reversible en una copia controlada.
- **Composición.** Incluye checklists locales de seguridad y rendimiento, y remite a skills especializadas cuando el cambio lo exige.
- **Límites.** La colección formula un veredicto de revisión. Esta práctica restringió la herramienta a una recomendación local y mantuvo al humano como autoridad.

## Ejecución y conclusiones
Usé el PR #2 de ADA-06 entre `8cac69d` y `b2169f3`. Pedí que invocara explícitamente `$code-review-and-quality`, evaluara los cinco ejes y justificara severidades sin cambiar código ni publicar. El primer proceso en lectura no pudo iniciar comandos. Repetí con el diff, las pruebas y la skill instalada como entrada y conservé su salida en `results/professional-skill-review.md`.

La ejecución profesional destacó el retorno temprano que evita recorrer la lista y separó como FYI el defecto preexistente. La revisión propia destacó la correspondencia explícita CS-01 y CS-02 y produjo un reporte verificable con un conteo de hallazgos y decisión humana. En la versión 2 adoptaría la distinción entre defectos preexistentes y regresiones, y el uso condicional de una prueba que deba fallar antes de afirmar que cubre una regresión. Estas decisiones se sustentan en el mismo diff y en la mutación ejecutada en una copia independiente.

[Auditoría previa](third_party_skill_audit.md)
[Reporte profesional](../results/professional-skill-review.md)
