import { apiClient } from './client';

export interface WorkPackage {
  id: number;
  name: string;
  service_request_id: number;
  planned_hours: number;
  actual_hours: number;
  progress_percent: number;
  created_at: string;
}

export interface Artifact {
  id: number;
  name: string;
  artifact_type: string;
  version: string;
  service_request_id: number | null;
  file_path: string;
  checksum: string;
  created_at: string;
}

export interface ServiceRequest {
  id: number;
  title: string;
  project_id: number;
  description: string;
  delivery_status: string;
  planned_hours: number;
  actual_hours: number;
  remaining_hours: number;
  labour_cost: number;
  tool_cost: number;
  cloud_cost: number;
  total_cost: number;
  work_packages: WorkPackage[];
  artifacts: Artifact[];
  created_at: string;
}

export const getServiceRequests = () =>
  apiClient.get<ServiceRequest[]>('/service-requests/').then((r) => r.data);
export const getServiceRequest = (id: number) =>
  apiClient.get<ServiceRequest>(`/service-requests/${id}`).then((r) => r.data);
