# Workflow Observation

## Trigger
Uso este flujo cuando alguien pide revisar un PR o un diff y decidir qué evidencia necesita una persona para revisarlo.

## Inputs
PR #2 de frida348/ada-06-github-mcp. Base 8cac69d, cambio b2169f3, SPEC.md con CS-01 y CS-02, código y pruebas de unittest.

## Steps Performed
1. Leí la especificación en la base y separé CS-01, que debía seguir funcionando, de CS-02, que motivaba el cambio.
2. Revisé el diff de los dos archivos. La búsqueda recorta el término y devuelve una lista vacía cuando ya no queda texto.
3. Exporté las dos referencias a carpetas temporales y ejecuté `python -B -m unittest discover -s tests -v`. Pasó 1 prueba en la base y 3 en el cambio.
4. Contrasté el comportamiento pedido con los casos para vacío, espacios, tabulador, salto de línea y términos con texto.
5. Clasifiqué el resultado preliminar. Cero MUST FIX y cero SHOULD FIX. Como OPTIONAL, consideré documentar el conjunto de espacios Unicode si el producto necesita un contrato independiente de Python.
6. Registré que el cambio está listo para revisión humana, con la aprobación fuera del alcance del reporte.

## Decisions
El agente relaciona cambios con criterios, separa hallazgos de preguntas y decide si un caso adicional es obligatorio según el contrato.

## Deterministic Work
Git identifica las referencias y el diff. El runner registra pruebas y códigos de salida. Un script comprueba que la estructura y los conteos del reporte sean coherentes.

## Reference Knowledge
Me basé en CS-01, CS-02 y la clasificación MUST FIX, SHOULD FIX y OPTIONAL de la actividad.

## Output
Borrador local con referencias, requisitos, pruebas, hallazgos, preguntas y decisión humana.

## Stop Conditions
Falta una referencia inequívoca, el contenido no es accesible o existe un conflicto normativo que cambia el veredicto. Si faltan tests ejecutables, registro la limitación y la decisión que requiere evidencia adicional.

[PR utilizado](https://github.com/frida348/ada-06-github-mcp/pull/2)
