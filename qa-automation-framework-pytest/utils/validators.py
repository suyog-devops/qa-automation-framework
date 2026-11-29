import json
from pathlib import Path

from jsonschema import validate


SCHEMA_DIR = Path(__file__).parent.parent / "schemas"


def load_schema(schema_name):
    """Load a JSON Schema file from the schemas/ directory."""
    schema_path = SCHEMA_DIR / schema_name
    if not schema_path.exists():
        raise FileNotFoundError(f"Schema not found: {schema_path}")
    with open(schema_path, "r") as file:
        return json.load(file)


def assert_matches_schema(instance, schema_name):
    """Validate a response body against a named JSON Schema.

    Raises jsonschema.ValidationError (with the offending field) on mismatch,
    so the structural/type contract lives in one place per resource.
    """
    schema = load_schema(schema_name)
    validate(instance=instance, schema=schema)
