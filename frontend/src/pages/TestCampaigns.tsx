// @ts-nocheck
import { Box, Card, CardContent, Chip, LinearProgress, Typography } from '@mui/material';
import Grid from '@mui/material/Grid';

const mockCampaigns = [
  { id: 1, name: 'AIS-038 Rev 2 Full Virtual Suite', program: 'TATA-NEX-EV-G3', tests: 12, passed: 8, failed: 1, running: 3, progress: 75 },
  { id: 2, name: 'BE.07 NVH Homologation Pack', program: 'MHN-BE07-REG', tests: 8, passed: 3, failed: 0, running: 2, progress: 38 },
];

export default function TestCampaigns() {
  return (
    <Box>
      <Typography variant="h5" mb={3}>
        Test Campaigns
      </Typography>
      <Grid container spacing={2}>
        {mockCampaigns.map((campaign) => (
          <Grid key={campaign.id} size={{ xs: 12, md: 6 }}>
            <Card>
              <CardContent>
                <Typography variant="h6" mb={0.5}>
                  {campaign.name}
                </Typography>
                <Chip label={campaign.program} size="small" color="primary" variant="outlined" sx={{ mb: 2 }} />
                <Box display="flex" gap={1} mb={2} flexWrap="wrap">
                  <Chip label={`${campaign.tests} Total`} size="small" />
                  <Chip label={`${campaign.passed} Passed`} size="small" color="success" />
                  <Chip label={`${campaign.failed} Failed`} size="small" color="error" />
                  <Chip label={`${campaign.running} Running`} size="small" color="warning" />
                </Box>
                <LinearProgress variant="determinate" value={campaign.progress} sx={{ height: 8, borderRadius: 4 }} />
                <Typography variant="caption">{campaign.progress}% complete</Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Box>
  );
}
