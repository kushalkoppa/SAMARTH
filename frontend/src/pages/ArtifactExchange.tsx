// @ts-nocheck
import { useEffect, useState } from 'react';
import {
  Box,
  Chip,
  CircularProgress,
  Paper,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Typography,
} from '@mui/material';
import { apiClient } from '../api/client';
import type { Artifact } from '../api/serviceRequests';

export default function ArtifactExchange() {
  const [artifacts, setArtifacts] = useState<Artifact[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    apiClient
      .get<Artifact[]>('/artifacts/')
      .then((r) => setArtifacts(r.data))
      .catch(console.error)
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" mt={4}>
        <CircularProgress />
      </Box>
    );
  }

  const typeColor = (t: string) =>
    ({ MODEL: 'primary', REPORT: 'success', DATA: 'warning', CONFIG: 'info' }[t] ?? 'default');

  return (
    <Box>
      <Typography variant="h5" mb={3}>
        Artifact Exchange
      </Typography>
      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow sx={{ bgcolor: 'primary.main' }}>
              {['Name', 'Type', 'Version', 'Service Request', 'Checksum'].map((h) => (
                <TableCell key={h} sx={{ color: 'white', fontWeight: 700 }}>
                  {h}
                </TableCell>
              ))}
            </TableRow>
          </TableHead>
          <TableBody>
            {artifacts.map((artifact) => (
              <TableRow key={artifact.id} hover>
                <TableCell>{artifact.name}</TableCell>
                <TableCell>
                  <Chip label={artifact.artifact_type} size="small" color={typeColor(artifact.artifact_type)} />
                </TableCell>
                <TableCell>v{artifact.version}</TableCell>
                <TableCell>{artifact.service_request_id ?? '—'}</TableCell>
                <TableCell>
                  <Typography variant="caption" sx={{ fontFamily: 'monospace' }}>
                    {artifact.checksum.slice(0, 20)}…
                  </Typography>
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>
    </Box>
  );
}
