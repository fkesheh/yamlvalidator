# YAML Validator

A robust YAML validation tool that combines **yamale** schema validation with **Pydantic** model validation for comprehensive YAML file validation.

## Features

- 📋 **Schema Validation**: Uses yamale for structural YAML validation
- 🔍 **Type Validation**: Uses Pydantic for strict type checking and data validation
- ⚡ **Fast & Reliable**: Two-step validation process ensures data integrity
- 🐍 **Modern Python**: Built with Python 3.13+ and latest dependencies

## Installation

This project uses Poetry for dependency management. Make sure you have Poetry installed.

```bash
# Clone or navigate to the project directory
cd yamlvalidator

# Install dependencies
poetry install

# Activate the virtual environment (optional)
poetry shell
```

## Usage

### Basic Usage

```bash
# Run the validator
poetry run python validator.py
```

### Programmatic Usage

```python
from validator import validate_and_load_yaml, Config

# Validate and load your YAML file
config = validate_and_load_yaml(
    yaml_file="config.yaml",
    yamale_schema_file="config_schema.yaml",
    model_class=Config,
)

if config:
    print(f"✅ Validation successful!")
    print(f"App: {config.name} v{config.version}")
    print(f"Features: {config.features}")
else:
    print("❌ Validation failed")
```

## Project Structure

```
yamlvalidator/
├── validator.py          # Main validation logic
├── config.yaml          # Sample YAML configuration file
├── config_schema.yaml   # Yamale schema definition
├── pyproject.toml       # Poetry configuration
└── README.md           # This file
```

## Configuration Files

### Sample YAML (`config.yaml`)
```yaml
name: "MyApp"
version: "1.0.0"
database:
  host: "localhost"
  port: 5432
  name: "mydb"
features:
  - "authentication"
  - "logging"
  - "metrics"
```

### Schema Definition (`config_schema.yaml`)
```yaml
name: str()
version: str()
database:
  host: str()
  port: int(min=1, max=65535)
  name: str()
features: list(str())
```

## Validation Process

The validator performs a two-step validation process:

1. **Yamale Validation**: Validates YAML structure and basic types against the schema
2. **Pydantic Validation**: Performs strict type checking and creates a validated model instance

This dual approach ensures both structural correctness and type safety.

## Dependencies

- **yamale** (^6.0.0): YAML schema validation
- **pydantic** (^2.11.0): Data validation using Python type hints
- **pyyaml** (^6.0.2): YAML parser and emitter

## Development

### Running Tests

```bash
# Test the validator
poetry run python validator.py
```

### Adding New Dependencies

```bash
poetry add <package-name>
```

### Updating Dependencies

```bash
poetry update
```

## Error Handling

The validator provides clear error messages for different types of validation failures:

- **Yamale Errors**: Schema structure violations
- **Pydantic Errors**: Type validation failures
- **General Errors**: File not found, parsing errors, etc.

## License

This project is open source. Feel free to use and modify as needed.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

---

**Built with ❤️ using Python, Poetry, Yamale, and Pydantic**
