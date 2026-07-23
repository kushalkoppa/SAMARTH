import { apiClient } from './client';

export interface Program {
  id: number;
  name: string;
  code: string;
  description: string;
  organization_id: number;
  start_date: string | null;
  end_date: string | null;
  created_at: string;
}

export const getPrograms = () => apiClient.get<Program[]>('/programs/').then((r) => r.data);
export const createProgram = (data: Omit<Program, 'id' | 'created_at'>) =>
  apiClient.post<Program>('/programs/', data).then((r) => r.data);
export const deleteProgram = (id: number) => apiClient.delete(`/programs/${id}`);
