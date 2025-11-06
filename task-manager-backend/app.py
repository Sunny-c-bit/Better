from flask import Flask, request, jsonify
from flask_cors import CORS
from models import db, Task, Comment
from config import DevelopmentConfig, TestingConfig
import os

def create_app(config_name='DevelopmentConfig'):
    """Application factory"""
    app = Flask(__name__)
    
    # Load configuration
    if config_name == 'TestingConfig':
        app.config.from_object(TestingConfig)
    else:
        app.config.from_object(DevelopmentConfig)
    
    # Initialize extensions
    db.init_app(app)
    CORS(app)
    
    with app.app_context():
        db.create_all()
    
    # Register blueprints
    from routes import task_routes, comment_routes
    app.register_blueprint(task_routes.bp)
    app.register_blueprint(comment_routes.bp)
    
    @app.route('/api/health', methods=['GET'])
    def health():
        """Health check endpoint"""
        return jsonify({'status': 'ok', 'message': 'Task Manager API is running'}), 200
    
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Resource not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({'error': 'Internal server error'}), 500
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
