"""Check the visible column keys used by the five local master databases."""
import gettext
import io
import json
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[1]
catalogs = {}
for language in ("es", "en"):
    po = root / "po" / language / (language + ".po")
    mo = subprocess.check_output(["msgfmt", "-o", "-", po])
    catalogs[language] = gettext.GNUTranslations(io.BytesIO(mo))

sql = """
begin read only;
select distinct to_json(regexp_replace(c.columna_nombre, ':(right|center|left)$', ''))::text
from app_pools p
join app_reporte_query r on r.reporte_id = p.pool_contenido->>'reporte'
join app_queries q using (query_id)
join app_vw_pool_columnas c using (query_id)
where q.query_formato = 'generic' and c.columna_visible = 1 and c.columna_nombre !~ ':none$';
rollback;
"""
missing = []
for module in ("wms", "erm", "store", "rh", "helpdesk"):
    rows = subprocess.check_output(["psql", "-XwqAt", "-v", "ON_ERROR_STOP=1",
                                    "-d", "db_" + module + "master", "-c", sql], text=True)
    keys = set(map(json.loads, rows.splitlines()))
    if not keys:
        raise SystemExit(f"{module}: no visible columns found")
    for language, catalog in catalogs.items():
        # An intentional acronym may have identical source and translated text.
        missing.extend(f"{module} {language} {key}" for key in sorted(keys)
                       if key not in catalog._catalog and (key, 0) not in catalog._catalog)
    print(f"{module}: {len(keys)} distinct column keys")
if missing:
    raise SystemExit("Missing column translations\n" + "\n".join(missing))
