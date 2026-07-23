// @ts-nocheck
import { useEffect, useState } from 'react';
import {
  Box,
  Card,
  CardContent,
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
import { getOrganizations, type Organization } from '../api/organizations';

export default function Administration() {
  const [orgs, setOrgs] = useState<Organization[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getOrganizations().then(setOrgs).catch(console.error).finally(() => setLoading(false));
  }, []);

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" mt={4}>
        <CircularProgress />
      </Box>
    );
  }

  const typeColor = (t: string) =>
    ({ OEM: 'primary', AGENCY: 'secondary', PROVIDER: 'success', VENDOR: 'warning' }[t] ?? 'default');

  return (
    <Box>
      <Typography variant="h5" mb={3}>
        Administration
      </Typography>
      <Card>
        <CardContent>
          <Typography variant="h6" mb={2}>
            Organizations
          </Typography>
          <TableContainer component={Paper} variant="outlined">
            <Table size="small">
              <TableHead>
                <TableRow>
                  {['ID', 'Name', 'Type', 'Country', 'Created'].map((h) => (
                    <TableCell key={h} sx={{ fontWeight: 700 }}>
                      {h}
                    </TableCell>
                  ))}
                </TableRow>
              </TableHead>
              <TableBody>
                {orgs.map((org) => (
                  <TableRow key={org.id} hover>
                    <TableCell>{org.id}</TableCell>
                    <TableCell>{org.name}</TableCell>
                    <TableCell>
                      <Chip label={org.org_type} size="small" color={typeColor(org.org_type)} />
                    </TableCell>
                    <TableCell>{org.country}</TableCell>
                    <TableCell>{new Date(org.created_at).toLocaleDateString('en-IN')}</TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </TableContainer>
        </CardContent>
      </Card>
    </Box>
  );
}
