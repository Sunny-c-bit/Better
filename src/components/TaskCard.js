import React, { useState } from 'react';
import CommentSection from './CommentSection';
import './TaskCard.css';

function TaskCard({ task, onUpdate, onDelete }) {
  const [isEditing, setIsEditing] = useState(false);
  const [editData, setEditData] = useState({
    title: task.title,
    description: task.description,
    status: task.status,
  });
  const [showComments, setShowComments] = useState(false);

  const handleEdit = () => {
    setIsEditing(true);
  };

  const handleCancel = () => {
    setIsEditing(false);
    setEditData({
      title: task.title,
      description: task.description,
      status: task.status,
    });
  };

  const handleSave = () => {
    onUpdate(task.id, editData);
    setIsEditing(false);
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setEditData(prev => ({
      ...prev,
      [name]: value,
    }));
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'pending':
        return '#ff9800';
      case 'in_progress':
        return '#2196f3';
      case 'completed':
        return '#4caf50';
      default:
        return '#999';
    }
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  return (
    <div className="task-card">
      <div className="task-card-header">
        <div className="task-title-section">
          {isEditing ? (
            <input
              type="text"
              name="title"
              value={editData.title}
              onChange={handleChange}
              className="edit-input-title"
            />
          ) : (
            <h3>{task.title}</h3>
          )}
          <span
            className="status-badge"
            style={{ backgroundColor: getStatusColor(task.status) }}
          >
            {task.status.replace('_', ' ').toUpperCase()}
          </span>
        </div>
        <div className="task-actions">
          {!isEditing && (
            <>
              <button
                className="btn-icon edit-btn"
                onClick={handleEdit}
                title="Edit task"
              >
                ✏️
              </button>
              <button
                className="btn-icon delete-btn"
                onClick={() => onDelete(task.id)}
                title="Delete task"
              >
                🗑️
              </button>
            </>
          )}
          {isEditing && (
            <>
              <button
                className="btn-small save-btn"
                onClick={handleSave}
              >
                Save
              </button>
              <button
                className="btn-small cancel-btn"
                onClick={handleCancel}
              >
                Cancel
              </button>
            </>
          )}
        </div>
      </div>

      <div className="task-card-body">
        {isEditing ? (
          <textarea
            name="description"
            value={editData.description}
            onChange={handleChange}
            className="edit-textarea"
          />
        ) : (
          <p className="task-description">{task.description || 'No description'}</p>
        )}

        {isEditing && (
          <div className="form-group">
            <label htmlFor="status">Status</label>
            <select
              id="status"
              name="status"
              value={editData.status}
              onChange={handleChange}
              className="edit-select"
            >
              <option value="pending">Pending</option>
              <option value="in_progress">In Progress</option>
              <option value="completed">Completed</option>
            </select>
          </div>
        )}

        <div className="task-meta">
          <small>Created: {formatDate(task.created_at)}</small>
          {task.created_at !== task.updated_at && (
            <small>Updated: {formatDate(task.updated_at)}</small>
          )}
        </div>
      </div>

      <div className="task-card-footer">
        <button
          className="comments-btn"
          onClick={() => setShowComments(!showComments)}
        >
          💬 Comments ({task.comments_count})
        </button>
      </div>

      {showComments && (
        <CommentSection taskId={task.id} />
      )}
    </div>
  );
}

export default TaskCard;
