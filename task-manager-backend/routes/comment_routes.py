from flask import Blueprint, request, jsonify
from models import db, Task, Comment
from sqlalchemy.exc import IntegrityError

bp = Blueprint('comments', __name__, url_prefix='/api/tasks')

# CREATE - Add a comment to a task
@bp.route('/<int:task_id>/comments', methods=['POST'])
def create_comment(task_id):
    """Create a new comment for a task"""
    try:
        task = Task.query.get(task_id)
        
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        
        data = request.get_json()
        
        if not data or not data.get('content'):
            return jsonify({'error': 'Comment content is required'}), 400
        
        comment = Comment(
            task_id=task_id,
            content=data.get('content'),
            author=data.get('author', 'Anonymous')
        )
        db.session.add(comment)
        db.session.commit()
        
        return jsonify({
            'message': 'Comment created successfully',
            'comment': comment.to_dict()
        }), 201
    except IntegrityError:
        db.session.rollback()
        return jsonify({'error': 'Failed to create comment'}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# READ - Get all comments for a task
@bp.route('/<int:task_id>/comments', methods=['GET'])
def get_comments(task_id):
    """Get all comments for a task"""
    try:
        task = Task.query.get(task_id)
        
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        
        comments = Comment.query.filter_by(task_id=task_id).all()
        
        return jsonify({
            'message': 'Comments retrieved successfully',
            'task_id': task_id,
            'comments': [comment.to_dict() for comment in comments]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# READ - Get a specific comment
@bp.route('/<int:task_id>/comments/<int:comment_id>', methods=['GET'])
def get_comment(task_id, comment_id):
    """Get a specific comment"""
    try:
        task = Task.query.get(task_id)
        
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        
        comment = Comment.query.filter_by(id=comment_id, task_id=task_id).first()
        
        if not comment:
            return jsonify({'error': 'Comment not found'}), 404
        
        return jsonify({
            'message': 'Comment retrieved successfully',
            'comment': comment.to_dict()
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# UPDATE - Edit a comment
@bp.route('/<int:task_id>/comments/<int:comment_id>', methods=['PUT'])
def update_comment(task_id, comment_id):
    """Update a comment"""
    try:
        task = Task.query.get(task_id)
        
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        
        comment = Comment.query.filter_by(id=comment_id, task_id=task_id).first()
        
        if not comment:
            return jsonify({'error': 'Comment not found'}), 404
        
        data = request.get_json()
        
        if 'content' in data:
            comment.content = data['content']
        if 'author' in data:
            comment.author = data['author']
        
        db.session.commit()
        
        return jsonify({
            'message': 'Comment updated successfully',
            'comment': comment.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# DELETE - Delete a comment
@bp.route('/<int:task_id>/comments/<int:comment_id>', methods=['DELETE'])
def delete_comment(task_id, comment_id):
    """Delete a comment"""
    try:
        task = Task.query.get(task_id)
        
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        
        comment = Comment.query.filter_by(id=comment_id, task_id=task_id).first()
        
        if not comment:
            return jsonify({'error': 'Comment not found'}), 404
        
        db.session.delete(comment)
        db.session.commit()
        
        return jsonify({
            'message': 'Comment deleted successfully',
            'comment_id': comment_id
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
