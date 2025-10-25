import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const analyzeEmails = async (query: string = '', maxResults: number = 100, clearExisting: boolean = false) => {
  const response = await api.post('/analyze-emails', {
    query,
    max_results: maxResults,
    clear_existing: clearExisting
  });
  return response.data;
};

export const getCategorizedEmails = async (limit: number = 100) => {
  const response = await api.get(`/categorized-emails?limit=${limit}`);
  return response.data;
};

export const getCategoryStats = async () => {
  const response = await api.get('/category-stats');
  return response.data;
};

export const getEmailStats = async () => {
  const response = await api.get('/email-stats');
  return response.data;
};

export const getDuplicates = async () => {
  const response = await api.get('/duplicates');
  return response.data;
};

export const clearData = async () => {
  const response = await api.delete('/clear-data');
  return response.data;
};
