# Simple FastAPI Server

A lightweight and modern FastAPI web server built with Python.

## Features

- **FastAPI Framework**: High-performance web framework for building APIs with Python 3.6+
- **Automatic Documentation**: Interactive API documentation at `/docs` and `/redoc`
- **Type Hints**: Full support for Python type hints
- **Async Ready**: Built-in support for async/await
- **Simple Configuration**: Easy to set up and extend

## Getting Started

### Prerequisites

- Python 3.9 or higher
- UV package manager (recommended) or pip

### Installation

1. **Clone or download this project**
   ```bash
   git clone <your-repo-url>
   cd simple-server
   ```

2. **Install dependencies using UV (recommended)**
   ```bash
   uv sync
   ```

3. **Or install with pip**
   ```bash
   pip install -e .
   ```

### Running the Server

**Using UV:**
```bash
uv run uvicorn main:app --reload
```

**Using Python directly:**
```bash
python -m uvicorn main:app --reload
```

The server will start on `http://localhost:8000`

## API Endpoints

### Root Endpoint
- **GET** `/` - Returns a simple greeting message
- **Response**: `{"Hello": "World from UV!"}`

### Items Endpoint
- **GET** `/items/{item_id}` - Returns item information with optional query parameter
- **Path Parameter**: `item_id` (integer)
- **Query Parameter**: `query_param` (optional string)
- **Example**: `GET /items/42?query_param=test`

### Health Check
- **GET** `/health` - Health check endpoint
- **Response**: `{"status": "OK"}`

## API Documentation

FastAPI automatically generates interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Project Structure

```
simple-server/
├── main.py          # Main application file with FastAPI routes
├── pyproject.toml   # Project configuration and dependencies
├── uv.lock          # Lock file for dependency versions
├── .python-version  # Python version specification
└── README.md        # This file
```

## Development

### Adding New Endpoints

1. Open `main.py`
2. Add new route functions using the `@app` decorators
3. The server will automatically reload with changes (when using `--reload`)

Example:
```python
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id, "name": "John Doe"}
```

### Dependencies Management

This project uses **UV** for fast dependency management. To add new packages:

```bash
uv add package-name
```

Or with pip:
```bash
pip install package-name
```

## Deployment

For production deployment, consider:

1. **Remove `--reload` flag** for production use
2. **Use a process manager** like systemd, supervisord, or Docker
3. **Set up a reverse proxy** with nginx or Apache
4. **Configure environment variables** for production settings

Example production command:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

If you encounter any issues or have questions:

1. Check the FastAPI documentation: https://fastapi.tiangolo.com
2. Review the automatic API documentation at `/docs`
3. Create an issue in the project repository

---

Built with ❤️ using FastAPI and Python