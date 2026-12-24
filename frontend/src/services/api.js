import axios from 'axios';

export const apiClient = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '',
  timeout: 15000,
  headers: { 'Content-Type': 'application/json' },
});

async function request(method, endpoint, data) {
  if (!endpoint) throw new Error('Provide the API endpoint from the backend contract before calling this service.');
  const response = await apiClient.request({ method, url: endpoint, data });
  return response.data;
}

// Endpoint paths intentionally come from the backend contract; none are assumed here.
export const profileApi = {
  get: (endpoint, config) => {
    if (!endpoint) throw new Error('Provide the profile endpoint from the backend contract.');
    return apiClient.get(endpoint, config).then(({ data }) => data);
  },
  update: (endpoint, profile) => request('put', endpoint, profile),
};

export const skillGapApi = {
  analyze: (endpoint, payload) => request('post', endpoint, payload),
};

export const recommendationsApi = {
  list: (endpoint, config) => {
    if (!endpoint) throw new Error('Provide the recommendations endpoint from the backend contract.');
    return apiClient.get(endpoint, config).then(({ data }) => data);
  },
};

export const progressApi = {
  get: (endpoint, config) => {
    if (!endpoint) throw new Error('Provide the progress endpoint from the backend contract.');
    return apiClient.get(endpoint, config).then(({ data }) => data);
  },
  update: (endpoint, progress) => request('put', endpoint, progress),
};

export const reportsApi = {
  get: (endpoint, config) => {
    if (!endpoint) throw new Error('Provide the report endpoint from the backend contract.');
    return apiClient.get(endpoint, config).then(({ data }) => data);
  },
};
