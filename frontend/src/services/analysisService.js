import client from './api/client';

export async function createAnalysis(payload) {
  return (await client.post('/analyses', payload)).data;
}

export async function listAnalyses(params = {}) {
  return (await client.get('/analyses', { params })).data;
}

export async function getAnalysis(id) {
  return (await client.get(`/analyses/${id}`)).data;
}

export async function rerunAnalysis(id) {
  return (await client.post(`/analyses/${id}/analyze`)).data;
}
