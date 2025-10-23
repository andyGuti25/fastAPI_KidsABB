# Order API

FastAPI application for managing orders.

## Project Structure

```
order_api/
├── src/
│   └── order_api/
│       ├── __init__.py
│       ├── main.py              # FastAPI application entry point
│       ├── controller/          # Request handlers
│       ├── model/               # Database models
│       ├── service/             # Business logic
│       ├── config/              # Configuration management
│       ├── api/                 # API routes
│       │   └── v1/
│       │       └── endpoints/   # API endpoints
│       └── schemas/             # Pydantic schemas
├── tests/                       # Test files
├── README.md
├── pyproject.toml              # Project metadata and dependencies
├── requirements.txt            # Python dependencies
└── .pre-commit-config.yaml     # Pre-commit hooks configuration
```

## Requirements

- Python 3.8 or higher
- pip

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. (Optional) Install development dependencies:
```bash
pip install -e ".[dev]"
```

5. (Optional) Set up pre-commit hooks:
```bash
pip install pre-commit
pre-commit install
```

## Configuration

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit `.env` with your configuration values.

## Running the Application

### Development Mode

Run the application with auto-reload:

```bash
uvicorn order_api.main:app --reload --app-dir src
```

Or with custom host and port:

```bash
uvicorn order_api.main:app --reload --host 0.0.0.0 --port 8000 --app-dir src
```

### Production Mode

```bash
uvicorn order_api.main:app --host 0.0.0.0 --port 8000 --app-dir src
```

## API Documentation

Once the application is running, you can access:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## Available Endpoints

### General Endpoints
- `GET /` - Root endpoint
- `GET /hello` - Hello world endpoint
- `GET /health` - Health check endpoint

### ABB (Árbol Binario de Búsqueda) Endpoints
- `POST /api/v1/ninos/` - Crear un niño
- `GET /api/v1/ninos/{id}` - Obtener un niño por ID
- `PUT /api/v1/ninos/{id}` - Actualizar un niño
- `DELETE /api/v1/ninos/{id}` - Eliminar un niño
- `GET /api/v1/ninos/?recorrido=inorden` - Listar niños (inorden/preorden/postorden)
- `POST /api/v1/ninos/reiniciar` - Reiniciar árbol con datos de ejemplo

**Ver documentación completa del ABB**: [README_ABB.md](README_ABB.md)

## Testing

Run tests with pytest:

```bash
pytest
```

Run tests with coverage:

```bash
pytest --cov=order_api --cov-report=html
```

## Code Quality

### Format code with Black:
```bash
black src/
```

### Lint with Ruff:
```bash
ruff check src/
```

### Type check with MyPy:
```bash
mypy src/
```

## Development Workflow

1. Create a new branch for your feature
2. Make your changes
3. Run tests and code quality checks
4. Commit your changes (pre-commit hooks will run automatically)
5. Push and create a pull request

## License

[Add your license here]

## Contributing

[Add contributing guidelines here]
