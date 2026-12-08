import client from './api/client';

export async function listMyHistory(params = {}) {
  return (await client.get('/history', { params })).data;
}

export async function listAnalysisHistory(analysisId) {
  return (await client.get(`/history/analysis/${analysisId}`)).data;
}
