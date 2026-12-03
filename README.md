<img src="./static/img/htr-united-schema.png" width=150 align=right>

# HTR-United Schema

For more information about the HTR-United project, see : https://htr-united.github.io



## Development

`pip install -r requirements-dev.txt && pytest` validates every `202*/*.json` schema; `python scripts/diff_schemas.py` writes diffs between consecutive versions to `build/diffs/`.
