import React, { useState } from 'react';
import './CommentItem.css';

function CommentItem({ comment, onUpdate, onDelete }) {
  const [isEditing, setIsEditing] = useState(false);
  const [editContent, setEditContent] = useState(comment.content);
  const [editAuthor, setEditAuthor] = useState(comment.author);

  const handleSave = () => {
    onUpdate(comment.id, {
      content: editContent,
      author: editAuthor,
    });
    setIsEditing(false);
  };

  const handleCancel = () => {
    setIsEditing(false);
    setEditContent(comment.content);
    setEditAuthor(comment.author);
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  return (
    <div className="comment-item">
      <div className="comment-header">
        <div className="comment-author">
          {isEditing ? (
            <input
              type="text"
              value={editAuthor}
              onChange={(e) => setEditAuthor(e.target.value)}
              className="edit-author-input"
            />
          ) : (
            <strong>{comment.author}</strong>
          )}
        </div>
        <div className="comment-meta">
          <small>{formatDate(comment.created_at)}</small>
          {comment.created_at !== comment.updated_at && (
            <small className="edited">(edited)</small>
          )}
        </div>
      </div>

      <div className="comment-content">
        {isEditing ? (
          <textarea
            value={editContent}
            onChange={(e) => setEditContent(e.target.value)}
            className="edit-comment-textarea"
          />
        ) : (
          <p>{comment.content}</p>
        )}
      </div>

      <div className="comment-actions">
        {isEditing ? (
          <>
            <button className="btn-small-comment save-btn" onClick={handleSave}>
              Save
            </button>
            <button className="btn-small-comment cancel-btn" onClick={handleCancel}>
              Cancel
            </button>
          </>
        ) : (
          <>
            <button
              className="btn-small-comment edit-btn"
              onClick={() => setIsEditing(true)}
            >
              Edit
            </button>
            <button
              className="btn-small-comment delete-btn"
              onClick={() => onDelete(comment.id)}
            >
              Delete
            </button>
          </>
        )}
      </div>
    </div>
  );
}

export default CommentItem;
