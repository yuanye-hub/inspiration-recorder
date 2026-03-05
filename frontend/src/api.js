import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const inspirationAPI = {
  getAll: (params) => api.get('/inspirations/', { params }),
  getOne: (id) => api.get(`/inspirations/${id}`),
  create: (data) => api.post('/inspirations/', data),
  update: (id, data) => api.put(`/inspirations/${id}`, data),
  delete: (id) => api.delete(`/inspirations/${id}`),
  getTypes: () => api.get('/types/'),
  suggestType: (data) => api.post('/ai/suggest-type/', data),
  generateTags: (data) => api.post('/ai/generate-tags/', data),
  expandContent: (data) => api.post('/ai/expand-content/', data),
};

export default api;
