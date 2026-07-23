export interface User {
  id: string;
  name: string;
  email: string;
  role: string;
  organization: string;
}

export const mockCurrentUser: User = {
  id: 'usr-001',
  name: 'Arjun Sharma',
  email: 'arjun.sharma@tatamotors.com',
  role: 'Program Manager',
  organization: 'Tata Motors Ltd',
};
