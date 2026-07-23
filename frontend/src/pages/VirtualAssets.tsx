// @ts-nocheck
import { Box, Card, CardContent, Chip, Typography } from '@mui/material';
import Grid from '@mui/material/Grid';
import { Memory } from '@mui/icons-material';

const mockAssets = [
  { id: 1, name: 'Nexon EV Gen-3 Full Vehicle Model', type: 'FE Model', solver: 'LS-DYNA', version: '2.3', size: '2.1 GB', status: 'Validated' },
  { id: 2, name: 'BE.07 Body-in-White FE Model', type: 'FE Model', solver: 'Abaqus', version: '1.1', size: '1.4 GB', status: 'Under Review' },
  { id: 3, name: 'AIS-038 Barrier Geometry', type: 'CAD/Mesh', solver: 'LS-DYNA', version: '1.0', size: '340 MB', status: 'Validated' },
  { id: 4, name: 'Tyre Lagrangian Contact Model', type: 'Sub-model', solver: 'LS-DYNA', version: '3.0', size: '85 MB', status: 'Validated' },
];

const statusColor = (status: string) =>
  status === 'Validated' ? 'success' : status === 'Under Review' ? 'warning' : 'default';

export default function VirtualAssets() {
  return (
    <Box>
      <Typography variant="h5" mb={3}>
        Virtual Assets
      </Typography>
      <Grid container spacing={2}>
        {mockAssets.map((asset) => (
          <Grid key={asset.id} size={{ xs: 12, sm: 6, md: 4 }}>
            <Card>
              <CardContent>
                <Box display="flex" alignItems="center" gap={1} mb={1}>
                  <Memory color="primary" />
                  <Typography variant="body1" fontWeight={600}>
                    {asset.name}
                  </Typography>
                </Box>
                <Box display="flex" gap={1} flexWrap="wrap" mb={1}>
                  <Chip label={asset.type} size="small" />
                  <Chip label={asset.solver} size="small" variant="outlined" />
                  <Chip label={`v${asset.version}`} size="small" variant="outlined" />
                </Box>
                <Box display="flex" justifyContent="space-between">
                  <Typography variant="caption" color="text.secondary">
                    {asset.size}
                  </Typography>
                  <Chip label={asset.status} size="small" color={statusColor(asset.status)} />
                </Box>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Box>
  );
}
