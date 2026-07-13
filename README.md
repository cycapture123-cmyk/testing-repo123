# testing-repo123

A new repository created for testing purposes.

## FastAPI Todo Backend

A simple Todo API built with FastAPI for demonstration purposes.

### Features

- Create, read, update, and delete todos
- Filter todos by completion status
- RESTful API endpoints
- Pydantic models for data validation

### Getting Started

#### Prerequisites

- Python 3.11+
- pip

#### Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

#### Running the Server

```bash
python main.py
```

The API will be available at `http://localhost:8000`

#### API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

#### Docker

To run with Docker:

```bash
docker build -t testing-repo123 .
docker run -p 8000:8000 testing-repo123
```

### API Endpoints

- `GET /` - Welcome message
- `GET /todos` - List all todos (optional `?completed=true/false` filter)
- `GET /todos/{todo_id}` - Get a specific todo
- `POST /todos` - Create a new todo
- `PUT /todos/{todo_id}` - Update a todo
- `DELETE /todos/{todo_id}` - Delete a todo
