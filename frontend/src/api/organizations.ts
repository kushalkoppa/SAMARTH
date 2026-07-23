import { apiClient } from './client';

export interface Organization {
  id: number;
  name: string;
  org_type: string;
  country: string;
  created_at: string;
}

export const getOrganizations = () =>
  apiClient.get<Organization[]>('/organizations/').then((r) => r.data);
