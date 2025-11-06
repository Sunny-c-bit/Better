import React from 'react';
import CommentItem from './CommentItem';
import './CommentList.css';

function CommentList({ comments, onUpdate, onDelete }) {
  return (
    <div className="comment-list">
      {comments.map(comment => (
        <CommentItem
          key={comment.id}
          comment={comment}
          onUpdate={onUpdate}
          onDelete={onDelete}
        />
      ))}
    </div>
  );
}

export default CommentList;
