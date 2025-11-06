# Backend Setup & Installation Guide

## Prerequisites
- Python 3.7+
- pip (Python package manager)

## Installation Steps

### 1. Navigate to Backend Directory
```bash
cd task-manager-backend
```

### 2. Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
python app.py
```

The API will be available at:
- **Base URL**: `http://localhost:5000`
- **API Endpoint**: `http://localhost:5000/api`
- **Health Check**: `http://localhost:5000/api/health`

### 5. Running Tests

#### All Tests
```bash
pytest tests/test_apis.py -v
```

#### With Coverage Report
```bash
pytest tests/test_apis.py --cov=. --cov-report=html
```

#### Specific Test Class
```bash
# Task tests only
pytest tests/test_apis.py::TestTaskAPI -v

# Comment tests only
pytest tests/test_apis.py::TestCommentAPI -v

# Integration tests only
pytest tests/test_apis.py::TestTaskCommentIntegration -v
```

#### Specific Test Case
```bash
pytest tests/test_apis.py::TestTaskAPI::test_create_task_success -v
```

## Database

- **Default**: SQLite (`task_manager.db`)
- **Location**: Project root directory
- **Auto-creation**: Database tables are created automatically on first run

### Reset Database
```bash
# Remove the database file
rm task_manager.db

# Restart the application - new database will be created
python app.py
```

## Project Structure

```
task-manager-backend/
├── app.py                  # Flask application factory
├── config.py              # Configuration settings
├── models.py              # Database models
├── requirements.txt       # Python dependencies
├── task_manager.db        # SQLite database (auto-created)
├── routes/
│   ├── __init__.py
│   ├── task_routes.py     # Task CRUD endpoints
│   └── comment_routes.py  # Comment CRUD endpoints
└── tests/
    ├── __init__.py
    └── test_apis.py       # Comprehensive API tests
```

## API Endpoints Summary

### Tasks
- `POST /api/tasks` - Create a new task
- `GET /api/tasks` - Get all tasks
- `GET /api/tasks/<id>` - Get a specific task with comments
- `PUT /api/tasks/<id>` - Update a task
- `DELETE /api/tasks/<id>` - Delete a task

### Comments
- `POST /api/tasks/<task_id>/comments` - Add a comment
- `GET /api/tasks/<task_id>/comments` - Get all comments
- `GET /api/tasks/<task_id>/comments/<comment_id>` - Get a specific comment
- `PUT /api/tasks/<task_id>/comments/<comment_id>` - Update a comment
- `DELETE /api/tasks/<task_id>/comments/<comment_id>` - Delete a comment

## Testing Examples

### Using cURL

#### Create a Task
```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "My First Task",
    "description": "This is a test task",
    "status": "pending"
  }'
```

#### Get All Tasks
```bash
curl http://localhost:5000/api/tasks
```

#### Add a Comment
```bash
curl -X POST http://localhost:5000/api/tasks/1/comments \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Great task!",
    "author": "John Doe"
  }'
```

## Troubleshooting

### Issue: ModuleNotFoundError
**Solution**: Ensure virtual environment is activated and all dependencies are installed
```bash
pip install -r requirements.txt
```

### Issue: Port 5000 already in use
**Solution**: Change the port in `app.py` or stop the process using port 5000

### Issue: Database locked error
**Solution**: Ensure only one instance of the application is running

## Next Steps

1. Start the React frontend in another terminal
2. Navigate to `http://localhost:3000`
3. Begin creating tasks and adding comments!

## Support

For issues or questions, refer to the main README.md file.
