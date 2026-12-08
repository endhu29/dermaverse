import client from './api/client';

export async function getAdminStats() {
  return (await client.get('/admin/stats')).data;
}

export async function getAdminUsers(params = {}) {
  return (await client.get('/admin/users', { params })).data;
}

export async function getAdminAnalyses(params = {}) {
  return (await client.get('/admin/analyses', { params })).data;
}

export async function getAdminRecommendations(params = {}) {
  return (await client.get('/admin/recommendations', { params })).data;
}
