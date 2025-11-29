# AGENTS.md

## Build/Lint/Test Commands
- **Build**: `docker-compose build` (builds Docker image for API)
- **Run**: `docker-compose up` (starts API on port 5000, Postgres DB, Adminer on 8080)
- **Lint**: `black src/` and `flake8 src/`
- **Type Check**: `mypy src/`
- **Test**: `pytest` (run all tests)
- **Single Test**: `pytest tests/test_file.py::test_function_name`

## Code Style Guidelines
- Follow PEP8 with Black formatting (line length 88).
- Use type hints for all functions and variables.
- Naming: snake_case for variables/functions, PascalCase for classes.
- Imports: Standard library first, then third-party, then local; use absolute imports.
- Error handling: Use try/except with specific exceptions; log errors with logging module.
- Docstrings: Use Google style for functions/classes.
- No unused imports; sort with isort if needed.
- Prefer f-strings over % or .format().
- Use uv for dependency management.