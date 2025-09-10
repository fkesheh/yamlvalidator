from pathlib import Path
from typing import Optional

import yamale
import yaml
from pydantic import BaseModel, ValidationError


class Config(BaseModel):
    name: str
    version: str
    database: dict
    features: list[str]


def validate_and_load_yaml(
    yaml_file: str, yamale_schema_file: str, model_class: type[BaseModel]
) -> Optional[BaseModel]:
    """
    Validate YAML file with yamale, then load as Pydantic model.

    Args:
        yaml_file: Path to YAML file to validate
        yamale_schema_file: Path to yamale schema file
        model_class: Pydantic model class to instantiate

    Returns:
        Validated Pydantic model instance or None if validation fails
    """

    try:
        # Step 1: Validate with yamale
        schema = yamale.make_schema(yamale_schema_file)
        data = yamale.make_data(yaml_file)
        yamale.validate(schema, data)
        print("✓ YAML structure validation passed")

        # Step 2: Load YAML data
        with open(yaml_file, "r") as f:
            yaml_data = yaml.safe_load(f)

        # Step 3: Create Pydantic model
        model_instance = model_class(**yaml_data)
        print("✓ Pydantic model validation passed")

        return model_instance

    except yamale.YamaleError as e:
        print(f"❌ Yamale validation failed: {e}")
        return None

    except ValidationError as e:
        print(f"❌ Pydantic validation failed: {e}")
        return None

    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return None


# Usage example
if __name__ == "__main__":
    config = validate_and_load_yaml(
        yaml_file="config.yaml",
        yamale_schema_file="config_schema.yaml",
        model_class=Config,
    )

    if config:
        print(f"Config loaded: {config.name} v{config.version}")
        print(f"Features: {config.features}")
