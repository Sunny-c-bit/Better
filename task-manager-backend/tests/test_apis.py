import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__) + '/..'))

from app import create_app
from models import db, Task, Comment
from config import TestingConfig

@pytest.fixture
def app():
    """Create application for testing"""
    app = create_app('TestingConfig')
    
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    """Create test client"""
    return app.test_client()

@pytest.fixture
def app_context(app):
    """Create app context"""
    with app.app_context():
        yield app

# ============ TASK TESTS ============

class TestTaskAPI:
    """Task CRUD API tests"""
    
    def test_create_task_success(self, client):
        """Test creating a task successfully"""
        payload = {
            'title': 'Test Task',
            'description': 'Test Description',
            'status': 'pending'
        }
        
        response = client.post('/api/tasks', json=payload)
        
        assert response.status_code == 201
        assert response.json['message'] == 'Task created successfully'
        assert response.json['task']['title'] == 'Test Task'
        assert response.json['task']['description'] == 'Test Description'
    
    def test_create_task_missing_title(self, client):
        """Test creating a task without title"""
        payload = {
            'description': 'Test Description'
        }
        
        response = client.post('/api/tasks', json=payload)
        
        assert response.status_code == 400
        assert 'title' in response.json['error'].lower()
    
    def test_create_task_empty_json(self, client):
        """Test creating a task with empty JSON"""
        response = client.post('/api/tasks', json={})
        
        assert response.status_code == 400
    
    def test_get_all_tasks_empty(self, client):
        """Test getting tasks when none exist"""
        response = client.get('/api/tasks')
        
        assert response.status_code == 200
        assert response.json['tasks'] == []
    
    def test_get_all_tasks(self, client, app_context):
        """Test getting all tasks"""
        # Create test tasks
        task1 = Task(title='Task 1', description='Desc 1')
        task2 = Task(title='Task 2', description='Desc 2')
        
        db.session.add_all([task1, task2])
        db.session.commit()
        
        response = client.get('/api/tasks')
        
        assert response.status_code == 200
        assert len(response.json['tasks']) == 2
        assert response.json['tasks'][0]['title'] == 'Task 1'
        assert response.json['tasks'][1]['title'] == 'Task 2'
    
    def test_get_task_success(self, client, app_context):
        """Test getting a specific task"""
        task = Task(title='Test Task', description='Test Desc', status='pending')
        db.session.add(task)
        db.session.commit()
        
        response = client.get(f'/api/tasks/{task.id}')
        
        assert response.status_code == 200
        assert response.json['task']['title'] == 'Test Task'
        assert response.json['task']['id'] == task.id
    
    def test_get_task_not_found(self, client):
        """Test getting a non-existent task"""
        response = client.get('/api/tasks/999')
        
        assert response.status_code == 404
        assert 'not found' in response.json['error'].lower()
    
    def test_update_task_success(self, client, app_context):
        """Test updating a task"""
        task = Task(title='Original Title', description='Original Desc', status='pending')
        db.session.add(task)
        db.session.commit()
        
        payload = {
            'title': 'Updated Title',
            'status': 'in_progress'
        }
        
        response = client.put(f'/api/tasks/{task.id}', json=payload)
        
        assert response.status_code == 200
        assert response.json['task']['title'] == 'Updated Title'
        assert response.json['task']['status'] == 'in_progress'
        # Description should remain unchanged
        assert response.json['task']['description'] == 'Original Desc'
    
    def test_update_task_partial(self, client, app_context):
        """Test updating task with partial data"""
        task = Task(title='Original', description='Desc', status='pending')
        db.session.add(task)
        db.session.commit()
        
        payload = {'status': 'completed'}
        response = client.put(f'/api/tasks/{task.id}', json=payload)
        
        assert response.status_code == 200
        assert response.json['task']['status'] == 'completed'
        assert response.json['task']['title'] == 'Original'
    
    def test_update_task_not_found(self, client):
        """Test updating a non-existent task"""
        payload = {'title': 'Updated'}
        response = client.put('/api/tasks/999', json=payload)
        
        assert response.status_code == 404
    
    def test_delete_task_success(self, client, app_context):
        """Test deleting a task"""
        task = Task(title='Test Task', description='Test Desc')
        db.session.add(task)
        db.session.commit()
        task_id = task.id
        
        response = client.delete(f'/api/tasks/{task_id}')
        
        assert response.status_code == 200
        assert response.json['task_id'] == task_id
        
        # Verify task is deleted
        deleted_task = Task.query.get(task_id)
        assert deleted_task is None
    
    def test_delete_task_not_found(self, client):
        """Test deleting a non-existent task"""
        response = client.delete('/api/tasks/999')
        
        assert response.status_code == 404


# ============ COMMENT TESTS ============

class TestCommentAPI:
    """Comment CRUD API tests"""
    
    def test_create_comment_success(self, client, app_context):
        """Test creating a comment"""
        task = Task(title='Test Task', description='Test Desc')
        db.session.add(task)
        db.session.commit()
        
        payload = {
            'content': 'Test Comment',
            'author': 'John Doe'
        }
        
        response = client.post(f'/api/tasks/{task.id}/comments', json=payload)
        
        assert response.status_code == 201
        assert response.json['comment']['content'] == 'Test Comment'
        assert response.json['comment']['author'] == 'John Doe'
        assert response.json['comment']['task_id'] == task.id
    
    def test_create_comment_default_author(self, client, app_context):
        """Test creating a comment with default author"""
        task = Task(title='Test Task')
        db.session.add(task)
        db.session.commit()
        
        payload = {'content': 'Test Comment'}
        response = client.post(f'/api/tasks/{task.id}/comments', json=payload)
        
        assert response.status_code == 201
        assert response.json['comment']['author'] == 'Anonymous'
    
    def test_create_comment_missing_content(self, client, app_context):
        """Test creating a comment without content"""
        task = Task(title='Test Task')
        db.session.add(task)
        db.session.commit()
        
        payload = {'author': 'John Doe'}
        response = client.post(f'/api/tasks/{task.id}/comments', json=payload)
        
        assert response.status_code == 400
        assert 'content' in response.json['error'].lower()
    
    def test_create_comment_invalid_task(self, client):
        """Test creating a comment for non-existent task"""
        payload = {'content': 'Test Comment'}
        response = client.post('/api/tasks/999/comments', json=payload)
        
        assert response.status_code == 404
    
    def test_get_all_comments(self, client, app_context):
        """Test getting all comments for a task"""
        task = Task(title='Test Task')
        db.session.add(task)
        db.session.commit()
        
        # Create comments
        comment1 = Comment(task_id=task.id, content='Comment 1', author='Author 1')
        comment2 = Comment(task_id=task.id, content='Comment 2', author='Author 2')
        db.session.add_all([comment1, comment2])
        db.session.commit()
        
        response = client.get(f'/api/tasks/{task.id}/comments')
        
        assert response.status_code == 200
        assert len(response.json['comments']) == 2
        assert response.json['comments'][0]['content'] == 'Comment 1'
        assert response.json['comments'][1]['content'] == 'Comment 2'
    
    def test_get_comments_empty(self, client, app_context):
        """Test getting comments when none exist"""
        task = Task(title='Test Task')
        db.session.add(task)
        db.session.commit()
        
        response = client.get(f'/api/tasks/{task.id}/comments')
        
        assert response.status_code == 200
        assert response.json['comments'] == []
    
    def test_get_comments_invalid_task(self, client):
        """Test getting comments for non-existent task"""
        response = client.get('/api/tasks/999/comments')
        
        assert response.status_code == 404
    
    def test_get_comment_success(self, client, app_context):
        """Test getting a specific comment"""
        task = Task(title='Test Task')
        db.session.add(task)
        db.session.commit()
        comment = Comment(task_id=task.id, content='Test Comment', author='Test Author')
        db.session.add(comment)
        db.session.commit()
        
        response = client.get(f'/api/tasks/{task.id}/comments/{comment.id}')
        
        assert response.status_code == 200
        assert response.json['comment']['content'] == 'Test Comment'
        assert response.json['comment']['author'] == 'Test Author'
    
    def test_get_comment_not_found(self, client, app_context):
        """Test getting a non-existent comment"""
        task = Task(title='Test Task')
        db.session.add(task)
        db.session.commit()
        
        response = client.get(f'/api/tasks/{task.id}/comments/999')
        
        assert response.status_code == 404
    
    def test_update_comment_success(self, client, app_context):
        """Test updating a comment"""
        task = Task(title='Test Task')
        db.session.add(task)
        db.session.commit()
        comment = Comment(task_id=task.id, content='Original Content', author='Original Author')
        db.session.add(comment)
        db.session.commit()
        
        payload = {
            'content': 'Updated Content',
            'author': 'Updated Author'
        }
        
        response = client.put(f'/api/tasks/{task.id}/comments/{comment.id}', json=payload)
        
        assert response.status_code == 200
        assert response.json['comment']['content'] == 'Updated Content'
        assert response.json['comment']['author'] == 'Updated Author'
    
    def test_update_comment_partial(self, client, app_context):
        """Test updating comment with partial data"""
        task = Task(title='Test Task')
        db.session.add(task)
        db.session.commit()
        comment = Comment(task_id=task.id, content='Content', author='Author')
        db.session.add(comment)
        db.session.commit()
        
        payload = {'content': 'Updated Content'}
        response = client.put(f'/api/tasks/{task.id}/comments/{comment.id}', json=payload)
        
        assert response.status_code == 200
        assert response.json['comment']['content'] == 'Updated Content'
        assert response.json['comment']['author'] == 'Author'
    
    def test_update_comment_invalid_task(self, client):
        """Test updating a comment for non-existent task"""
        payload = {'content': 'Updated'}
        response = client.put('/api/tasks/999/comments/1', json=payload)
        
        assert response.status_code == 404
    
    def test_update_comment_not_found(self, client, app_context):
        """Test updating a non-existent comment"""
        task = Task(title='Test Task')
        db.session.add(task)
        db.session.commit()
        
        payload = {'content': 'Updated'}
        response = client.put(f'/api/tasks/{task.id}/comments/999', json=payload)
        
        assert response.status_code == 404
    
    def test_delete_comment_success(self, client, app_context):
        """Test deleting a comment"""
        task = Task(title='Test Task')
        db.session.add(task)
        db.session.commit()
        comment = Comment(task_id=task.id, content='Test Comment')
        db.session.add(comment)
        db.session.commit()
        comment_id = comment.id
        
        response = client.delete(f'/api/tasks/{task.id}/comments/{comment_id}')
        
        assert response.status_code == 200
        assert response.json['comment_id'] == comment_id
        
        # Verify comment is deleted
        deleted_comment = Comment.query.get(comment_id)
        assert deleted_comment is None
    
    def test_delete_comment_invalid_task(self, client):
        """Test deleting a comment for non-existent task"""
        response = client.delete('/api/tasks/999/comments/1')
        
        assert response.status_code == 404
    
    def test_delete_comment_not_found(self, client, app_context):
        """Test deleting a non-existent comment"""
        task = Task(title='Test Task')
        db.session.add(task)
        db.session.commit()
        
        response = client.delete(f'/api/tasks/{task.id}/comments/999')
        
        assert response.status_code == 404


# ============ INTEGRATION TESTS ============

class TestTaskCommentIntegration:
    """Integration tests for tasks and comments"""
    
    def test_task_with_comments_cascade_delete(self, client, app_context):
        """Test that deleting a task also deletes its comments"""
        task = Task(title='Test Task')
        db.session.add(task)
        db.session.commit()
        comment1 = Comment(task_id=task.id, content='Comment 1')
        comment2 = Comment(task_id=task.id, content='Comment 2')
        db.session.add_all([comment1, comment2])
        db.session.commit()
        
        task_id = task.id
        comment1_id = comment1.id
        comment2_id = comment2.id
        
        # Delete task
        response = client.delete(f'/api/tasks/{task_id}')
        assert response.status_code == 200
        
        # Verify comments are also deleted
        assert Comment.query.get(comment1_id) is None
        assert Comment.query.get(comment2_id) is None
    
    def test_get_task_with_comments(self, client, app_context):
        """Test getting a task with all its comments"""
        task = Task(title='Test Task', description='Test Desc')
        db.session.add(task)
        db.session.commit()
        comment1 = Comment(task_id=task.id, content='Comment 1', author='Author 1')
        comment2 = Comment(task_id=task.id, content='Comment 2', author='Author 2')
        db.session.add_all([comment1, comment2])
        db.session.commit()
        
        response = client.get(f'/api/tasks/{task.id}')
        
        assert response.status_code == 200
        assert response.json['task']['title'] == 'Test Task'
        assert len(response.json['task']['comments']) == 2
        assert response.json['task']['comments'][0]['content'] == 'Comment 1'
        assert response.json['task']['comments'][1]['content'] == 'Comment 2'


# ============ HEALTH CHECK ============

class TestHealthCheck:
    """Health check endpoint tests"""
    
    def test_health_endpoint(self, client):
        """Test health check endpoint"""
        response = client.get('/api/health')
        
        assert response.status_code == 200
        assert response.json['status'] == 'ok'
