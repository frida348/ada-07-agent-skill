# PR Review Checklist

- **Requisitos.** Vincula cada cambio con una regla o criterio. Marca las inferencias y verifica que el diff conserve reglas previas.
- **Código y arquitectura.** Confirma que el alcance, manejo de errores y dependencias correspondan al problema. Si cambian límites entre módulos, contrasta la documentación arquitectónica.
- **Pruebas.** Busca casos del comportamiento nuevo, regresión previa, bordes y fallos pertinentes. Registra qué referencia se ejecutó y con qué resultado.
- **Seguridad.** Revisa cambios en manejo de entradas, secretos, permisos o datos. Cuando el área queda fuera del diff, documenta el alcance de la observación.
- **Evidencia.** Cada hallazgo debe poder reproducirse usando una ruta, referencia de requisito, prueba o salida de ejecución.
