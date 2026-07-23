export interface Commit {
  sha: string;
  message: string;
  author: string;
  timestamp: string;
}

export const mockCommits: Commit[] = [
  { sha: 'a1b2c3d', message: 'Update ODB mesh — refined B-pillar nodes', author: 'Priya Nair', timestamp: '2025-06-10T14:32:00Z' },
  { sha: 'e4f5g6h', message: 'Add contact definitions for barrier', author: 'Rohan Mehta', timestamp: '2025-06-09T11:15:00Z' },
  { sha: 'i7j8k9l', message: 'Refactor load curve parameters', author: 'Priya Nair', timestamp: '2025-06-08T16:45:00Z' },
  { sha: 'm0n1o2p', message: 'Initial HPC job script setup', author: 'Vijay Kumar', timestamp: '2025-06-07T09:00:00Z' },
];
