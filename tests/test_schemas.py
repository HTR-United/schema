import json
from pathlib import Path

import pytest
from jsonschema.validators import validator_for

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS = sorted(ROOT.glob("202*/*.json"))


def test_schemas_found():
    assert SCHEMAS, "No schemas found with 202*/*.json"


@pytest.mark.parametrize("path", SCHEMAS, ids=lambda p: str(p.relative_to(ROOT)))
def test_schema_is_valid(path):
    schema = json.loads(path.read_text(encoding="utf-8"))
    cls = validator_for(schema)
    cls.check_schema(schema)
    assert "$id" in schema
