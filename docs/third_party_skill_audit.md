# Third-Party Skill Pre-Install Audit

Repositorio: addyosmani/agent-skills. Mantenedor: Addy Osmani. Skill: code-review-and-quality. Commit inspeccionado: `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74`.

## Purpose y routing

La descripción cubre revisiones de código propio o ajeno, diffs pegados y cambios antes de integrar. Su selección es más amplia que la preparación formal de un PR. Implementar, explicar Git o escribir en GitHub carece de una razón de uso por sí solo en esta práctica.

## Supporting References

Revisé SKILL.md y los dos checklists empaquetados en `references/shared/`. Seguridad trata límites de confianza, dependencias y secretos. Rendimiento incluye medición, operaciones costosas y contexto de ejecución. La skill menciona variantes especializadas de seguridad, rendimiento y pruebas de mutación. La colección también tiene referencias compartidas en su raíz.

## Tools, commands y permisos

El paquete de la skill contiene archivos Markdown y carece de un script obligatorio. Sugiere consultar el estado y el commit con Git, ejecutar pruebas, invertir temporalmente una condición para probar sensibilidad y consultar auditorías de dependencias si corresponde. Los ejemplos de comandos en las referencias son documentación. Su ejecución depende del idioma, del proyecto y de la autorización de la sesión.

## Risks y decisión

Decidí instalar la colección en un entorno temporal del proyecto, a partir de la copia auditada y fijada al commit. Para ejecutar la revisión profesional limité la sesión a lectura y a la skill elegida. Su texto usa un veredicto de aprobación o cambios, lo cual puede confundirse con una acción remota. En la práctica lo trato como recomendación local. Las pruebas de mutación, cuando se hagan, se realizan en un entorno temporal separado. No detecté credenciales embebidas en la skill elegida ni en sus dos referencias. Una actualización requiere repetir la inspección.

[Fuente fijada](https://github.com/addyosmani/agent-skills/tree/e997ac5b9a74eab332d5e9793bb38a38c8cfdd74/skills/code-review-and-quality)
