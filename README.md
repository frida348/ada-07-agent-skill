# ADA-07: Build an Agent Skill

Frida Pineda Alvarado
Ingeniería de Software asistida por IA, UADY

Skill Draft-Only para revisar si un pull request está listo para revisión humana. Los dos recorridos usan el PR #2 del repositorio ADA-06, desde `8cac69d` hasta `b2169f3`.

- [Skill y sus recursos](.agents/skills/reviewing_pull_requests/SKILL.md)
- [Observación del flujo](docs/skill_workflow_observation.md)
- [Reporte de preparación](results/pr-readiness-review.md) y [evaluación de la skill](results/skill-evaluation-report.md)
- [Auditoría de la dependencia](docs/third_party_skill_audit.md) y [anatomía de la skill profesional](docs/professional_skill_anatomy.md)
- [Reporte profesional](results/professional-skill-review.md) y [comparación con reflexión](results/skill-comparison.md)
- [Registro de uso de IA](AI_USAGE_LOG.md)

Para validar el formato del reporte:

```powershell
python .agents/skills/reviewing_pull_requests/scripts/validate_review_report.py results/pr-readiness-review.md
```

[PR de referencia](https://github.com/frida348/ada-06-github-mcp/pull/2)
