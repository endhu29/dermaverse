import client, { TOKEN_KEY } from './api/client';

export function getToken() {
  return localStorage.getItem(TOKEN_KEY);
}

export function saveToken(token) {
  localStorage.setItem(TOKEN_KEY, token);
}

export function clearToken() {
  localStorage.removeItem(TOKEN_KEY);
}

export async function register(payload) {
  return (await client.post('/auth/register', payload)).data;
}

export async function login(payload) {
  const response = await client.post('/auth/login', payload);
  saveToken(response.data.access_token);
  return response.data;
}

export async function logout() {
  try {
    await client.post('/auth/logout');
  } finally {
    clearToken();
  }
}

export async function fetchMe() {
  return (await client.get('/auth/me')).data;
}
