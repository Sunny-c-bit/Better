import React, { useState } from 'react';
import './CommentForm.css';

function CommentForm({ onSubmit }) {
  const [content, setContent] = useState('');
  const [author, setAuthor] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (content.trim()) {
      onSubmit({
        content,
        author: author || 'Anonymous',
      });
      setContent('');
      setAuthor('');
    }
  };

  return (
    <form className="comment-form" onSubmit={handleSubmit}>
      <div className="comment-form-group">
        <input
          type="text"
          value={author}
          onChange={(e) => setAuthor(e.target.value)}
          placeholder="Your name (optional)"
          className="comment-author-input"
        />
      </div>

      <div className="comment-form-group">
        <textarea
          value={content}
          onChange={(e) => setContent(e.target.value)}
          placeholder="Add a comment..."
          rows="3"
          className="comment-textarea"
        ></textarea>
      </div>

      <button type="submit" className="comment-submit-btn">
        Post Comment
      </button>
    </form>
  );
}

export default CommentForm;
