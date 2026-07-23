// @ts-nocheck
import {
  Box,
  Chip,
  Paper,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Typography,
} from '@mui/material';

const mockEvidence = [
  { id: 1, standard: 'AIS-038 Rev 2', test: 'ODB 64 km/h Frontal', program: 'TATA-NEX-EV-G3', status: 'Submitted', date: '2025-05-20' },
  { id: 2, standard: 'AIS-038 Rev 2', test: 'Side Pole 32 km/h', program: 'TATA-NEX-EV-G3', status: 'Pending', date: '' },
  { id: 3, standard: 'AIS-145', test: 'Pedestrian Head Impact', program: 'MHN-BE07-REG', status: 'Approved', date: '2025-04-10' },
  { id: 4, standard: 'CMVR Rule 115', test: 'Road Noise (Interior)', program: 'MHN-BE07-REG', status: 'In Review', date: '2025-06-01' },
];

const statusColor = (s: string) =>
  ({ Approved: 'success', Submitted: 'info', 'In Review': 'warning', Pending: 'default' }[s] ?? 'default');

export default function RegulatoryEvidence() {
  return (
    <Box>
      <Typography variant="h5" mb={3}>
        Regulatory Evidence
      </Typography>
      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow sx={{ bgcolor: 'primary.main' }}>
              {['Standard', 'Test', 'Program', 'Status', 'Date'].map((h) => (
                <TableCell key={h} sx={{ color: 'white', fontWeight: 700 }}>
                  {h}
                </TableCell>
              ))}
            </TableRow>
          </TableHead>
          <TableBody>
            {mockEvidence.map((evidence) => (
              <TableRow key={evidence.id} hover>
                <TableCell>{evidence.standard}</TableCell>
                <TableCell>{evidence.test}</TableCell>
                <TableCell>
                  <Chip label={evidence.program} size="small" variant="outlined" />
                </TableCell>
                <TableCell>
                  <Chip label={evidence.status} size="small" color={statusColor(evidence.status)} />
                </TableCell>
                <TableCell>{evidence.date || '—'}</TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>
    </Box>
  );
}
