import React, { useState, useEffect } from 'react';
import { commentAPI } from '../api';
import CommentForm from './CommentForm';
import CommentList from './CommentList';
import './CommentSection.css';

function CommentSection({ taskId }) {
  const [comments, setComments] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Fetch comments
  const fetchComments = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await commentAPI.getAll(taskId);
      setComments(response.data.comments);
    } catch (err) {
      setError('Failed to load comments.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchComments();
  }, [taskId]);

  const handleAddComment = async (commentData) => {
    try {
      const response = await commentAPI.create(taskId, commentData);
      setComments([...comments, response.data.comment]);
      setError(null);
    } catch (err) {
      setError('Failed to add comment.');
      console.error(err);
    }
  };

  const handleUpdateComment = async (commentId, updateData) => {
    try {
      const response = await commentAPI.update(taskId, commentId, updateData);
      setComments(comments.map(c => c.id === commentId ? response.data.comment : c));
      setError(null);
    } catch (err) {
      setError('Failed to update comment.');
      console.error(err);
    }
  };

  const handleDeleteComment = async (commentId) => {
    try {
      await commentAPI.delete(taskId, commentId);
      setComments(comments.filter(c => c.id !== commentId));
      setError(null);
    } catch (err) {
      setError('Failed to delete comment.');
      console.error(err);
    }
  };

  return (
    <div className="comment-section">
      {error && <div className="comment-error">{error}</div>}
      
      <CommentForm onSubmit={handleAddComment} />

      <div className="comments-container">
        {loading ? (
          <div className="comment-loading">Loading comments...</div>
        ) : comments.length === 0 ? (
          <div className="no-comments">No comments yet. Be the first to comment!</div>
        ) : (
          <CommentList 
            comments={comments}
            onUpdate={handleUpdateComment}
            onDelete={handleDeleteComment}
          />
        )}
      </div>
    </div>
  );
}

export default CommentSection;
