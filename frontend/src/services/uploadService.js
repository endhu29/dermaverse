import client from './api/client';

export async function uploadImage(file) {
  const form = new FormData();
  form.append('file', file);
  return (await client.post('/uploads', form, { headers: { 'Content-Type': 'multipart/form-data' } })).data;
}
