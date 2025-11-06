import React, { useState, useEffect } from 'react';
import './TaskManager.css';
import TaskForm from './TaskForm';
import TaskList from './TaskList';
import { taskAPI } from '../api';

function TaskManager() {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [filter, setFilter] = useState('all');

  // Fetch all tasks
  const fetchTasks = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await taskAPI.getAll();
      setTasks(response.data.tasks);
    } catch (err) {
      setError('Failed to load tasks. Please try again.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  // Initial load
  useEffect(() => {
    fetchTasks();
  }, []);

  // Handle add task
  const handleAddTask = async (taskData) => {
    try {
      const response = await taskAPI.create(taskData);
      setTasks([...tasks, response.data.task]);
      setError(null);
    } catch (err) {
      setError('Failed to create task. Please try again.');
      console.error(err);
    }
  };

  // Handle update task
  const handleUpdateTask = async (taskId, updateData) => {
    try {
      const response = await taskAPI.update(taskId, updateData);
      setTasks(tasks.map(t => t.id === taskId ? response.data.task : t));
      setError(null);
    } catch (err) {
      setError('Failed to update task. Please try again.');
      console.error(err);
    }
  };

  // Handle delete task
  const handleDeleteTask = async (taskId) => {
    try {
      await taskAPI.delete(taskId);
      setTasks(tasks.filter(t => t.id !== taskId));
      setError(null);
    } catch (err) {
      setError('Failed to delete task. Please try again.');
      console.error(err);
    }
  };

  // Filter tasks
  const filteredTasks = tasks.filter(task => {
    if (filter === 'all') return true;
    return task.status === filter;
  });

  return (
    <div className="task-manager">
      {error && <div className="error-message">{error}</div>}
      
      <div className="task-manager-container">
        <div className="task-form-section">
          <h2>Create New Task</h2>
          <TaskForm onSubmit={handleAddTask} />
        </div>

        <div className="task-list-section">
          <div className="task-header">
            <h2>Your Tasks ({filteredTasks.length})</h2>
            <div className="filter-buttons">
              <button 
                className={`filter-btn ${filter === 'all' ? 'active' : ''}`}
                onClick={() => setFilter('all')}
              >
                All
              </button>
              <button 
                className={`filter-btn ${filter === 'pending' ? 'active' : ''}`}
                onClick={() => setFilter('pending')}
              >
                Pending
              </button>
              <button 
                className={`filter-btn ${filter === 'in_progress' ? 'active' : ''}`}
                onClick={() => setFilter('in_progress')}
              >
                In Progress
              </button>
              <button 
                className={`filter-btn ${filter === 'completed' ? 'active' : ''}`}
                onClick={() => setFilter('completed')}
              >
                Completed
              </button>
            </div>
          </div>

          {loading ? (
            <div className="loading">Loading tasks...</div>
          ) : filteredTasks.length === 0 ? (
            <div className="no-tasks">
              <p>No tasks found. Create one to get started!</p>
            </div>
          ) : (
            <TaskList 
              tasks={filteredTasks}
              onUpdate={handleUpdateTask}
              onDelete={handleDeleteTask}
            />
          )}
        </div>
      </div>
    </div>
  );
}

export default TaskManager;
