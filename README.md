# gator-lib-i18

Runtime translation bundles used by Gator Java applications.

The artifact provides `gator.lib.i18.Messages_es` and
`gator.lib.i18.Messages_en`. Translation sources live under `po/`; regenerate
the Java bundles with `./creaTraducciones.sh` when GNU gettext is installed.

Requires Java 21. Build and verify with:

```bash
./gradlew clean check jar
```

To check visible list columns in the five local master databases against both
PO files, run `python3 test/pool_translations.py` with the local PostgreSQL
connection environment (PGHOST and PGUSER). This read-only test needs
Python 3, psql and GNU gettext.

Licensed under GPL-3.0-or-later; see [LICENSE](LICENSE) and [NOTICE](NOTICE).
