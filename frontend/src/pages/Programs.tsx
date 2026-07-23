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
import { getPrograms, type Program } from '../api/programs';

export default function Programs() {
  const [programs, setPrograms] = useState<Program[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getPrograms().then(setPrograms).catch(console.error).finally(() => setLoading(false));
  }, []);

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" mt={4}>
        <CircularProgress />
      </Box>
    );
  }

  return (
    <Box>
      <Typography variant="h5" mb={3}>
        Programs
      </Typography>
      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow sx={{ bgcolor: 'primary.main' }}>
              {['Code', 'Name', 'Description', 'Start', 'End'].map((h) => (
                <TableCell key={h} sx={{ color: 'white', fontWeight: 700 }}>
                  {h}
                </TableCell>
              ))}
            </TableRow>
          </TableHead>
          <TableBody>
            {programs.map((p) => (
              <TableRow key={p.id} hover>
                <TableCell>
                  <Chip label={p.code} size="small" color="primary" variant="outlined" />
                </TableCell>
                <TableCell>
                  <Typography variant="body2" fontWeight={600}>
                    {p.name}
                  </Typography>
                </TableCell>
                <TableCell>
                  <Typography variant="body2">{p.description}</Typography>
                </TableCell>
                <TableCell>
                  {p.start_date ? new Date(p.start_date).toLocaleDateString('en-IN') : '—'}
                </TableCell>
                <TableCell>
                  {p.end_date ? new Date(p.end_date).toLocaleDateString('en-IN') : '—'}
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>
    </Box>
  );
}
