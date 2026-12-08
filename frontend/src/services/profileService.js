import client from './api/client';

export async function getProfile() {
  return (await client.get('/users/me/profile')).data;
}

export async function updateProfile(payload) {
  return (await client.put('/users/me/profile', payload)).data;
}

export async function getReferenceData() {
  return (await client.get('/concerns')).data;
}
