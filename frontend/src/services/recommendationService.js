import client from './api/client';

export async function generateRecommendation(analysisId) {
  return (await client.post(`/recommendations/generate/${analysisId}`)).data;
}

export async function getRecommendationForAnalysis(analysisId) {
  return (await client.get(`/recommendations/analysis/${analysisId}`)).data;
}

export async function listMyRecommendations() {
  return (await client.get('/recommendations/mine')).data;
}
