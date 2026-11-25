# ops/ — operación

```
ops/
├── deploy/    → deploy.py (ftplib + BWS; SOLO complementa, nunca borra)
├── tests/     → smoke/e2e (lint PHP, curl, paridad)
├── tools/     → importador Markdown→SQLite + verificador de paridad + registros Variorum
├── records/   → registros Variorum de los artefactos publicados (uno por artefacto)
└── reports/   → reportes generados (paridad, QA)
```

## Recetas actuales

```bash
# Regenerar la base de datos desde las fichas
python3 ops/tools/import_catalog.py

# Verificar paridad fuente ↔ BD (exit 0 = OK; reporte en ops/reports/)
python3 ops/tools/verify_parity.py

# e2e local (con el server de AGENTS.md arriba; borra el ops.sqlite local)
rm -f app/data/ops.sqlite && bash ops/tests/e2e.sh        # 0 fallos

# Deploy (credenciales BWS en runtime)
python3 ops/deploy/deploy.py --root                       # producción; catálogo: patrón .uploading + RENAME

# Registro Variorum de un artefacto publicado (el digest se calcula del archivo)
python3 ops/tools/variorum_record.py stamp <archivo> --scheme-name custom --version <etiqueta> --conformance core
python3 ops/tools/variorum_record.py check ops/records/<prefijo>.variorum.json --artifact <archivo>
```

Ver también [AGENTS.md](../AGENTS.md) (flujo de contenido completo), [SPEC v3 §8](../docs/SPEC.md) (operación) y [Variorum](../docs/variorum.md) (registros de los artefactos publicados).
