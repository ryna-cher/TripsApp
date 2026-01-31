'use client';

import { useState, useEffect } from 'react';

interface Project {
  id: number;
  name: string;
  completed: boolean;
  description?: string;
}

export default function Home() {
  const [projects, setProjects] = useState<Project[]>([]);
  const [name, setName] = useState('');
  const [description, setDescription] = useState('');
  const [error, setError] = useState('');

  const API = 'http://127.0.0.1:8000/api/projects/';

  const fetchProjects = () => {
    fetch(API)
      .then(res => res.json())
      .then(data => setProjects(data))
      .catch(() => setError('Failed to load projects'));
  };

  useEffect(() => {
    fetchProjects();
  }, []);

  const createProject = async () => {
    setError('');
    if (!name) {
      setError('Name is required');
      return;
    }

    const res = await fetch(`${API}create/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name, description }),
    });

    if (!res.ok) {
      const text = await res.text();
      console.error(text);
      setError('Project creation failed');
      return;
    }

    const newProject = await res.json();
    setProjects([...projects, newProject]);
    setName('');
    setDescription('');
  };

  const deleteProject = async (id: number) => {
    const res = await fetch(`${API}${id}/delete/`, { method: 'DELETE' });
    if (!res.ok) {
      setError('Cannot delete project');
      return;
    }
    setProjects(projects.filter(p => p.id !== id));
  };

  return (
    <div style={{ padding: 20 }}>
      <h1>Travel Projects</h1>

      {error && <p style={{ color: 'red' }}>{error}</p>}

      <div style={{ marginBottom: 20 }}>
        <input
          value={name}
          onChange={e => setName(e.target.value)}
          placeholder="Project name"
          style={{ marginRight: 10 }}
        />
        <input
          value={description}
          onChange={e => setDescription(e.target.value)}
          placeholder="Description (optional)"
          style={{ marginRight: 10 }}
        />
        <button onClick={createProject}>Add project</button>
      </div>

      <ul>
        {projects.map(p => (
          <li key={p.id} style={{ marginBottom: 5 }}>
            {p.name} {p.completed && '✅'}
            {p.description && ` - ${p.description}`}
            <button
              onClick={() => deleteProject(p.id)}
              style={{ marginLeft: 10, color: 'red' }}
            >
              Delete
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
}
