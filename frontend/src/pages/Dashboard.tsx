import { useEffect, useState } from 'react';
import {
  Box,
  Card,
  CardContent,
  Chip,
  CircularProgress,
  LinearProgress,
  Typography,
} from '@mui/material';
import Grid from '@mui/material/Grid2';
import { getPrograms, type Program } from '../api/programs';
import { getServiceRequests, type ServiceRequest } from '../api/serviceRequests';
import { getOrganizations, type Organization } from '../api/organizations';

function StatCard({
  title,
  value,
  color = 'text.primary',
}: {
  title: string;
  value: string | number;
  color?: string;
}) {
  return (
    <Card>
      <CardContent>
        <Typography variant="body2" color="text.secondary">
          {title}
        </Typography>
        <Typography variant="h4" sx={{ fontWeight: 700, color }}>
          {value}
        </Typography>
      </CardContent>
    </Card>
  );
}

export default function Dashboard() {
  const [programs, setPrograms] = useState<Program[]>([]);
  const [srs, setSrs] = useState<ServiceRequest[]>([]);
  const [orgs, setOrgs] = useState<Organization[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    Promise.all([getPrograms(), getServiceRequests(), getOrganizations()])
      .then(([p, s, o]) => {
        setPrograms(p);
        setSrs(s);
        setOrgs(o);
      })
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

  const totalCost = srs.reduce((sum, s) => sum + s.total_cost, 0);

  return (
    <Box>
      <Typography variant="h5" mb={3}>
        Dashboard
      </Typography>
      <Grid container spacing={2} mb={3}>
        <Grid size={{ xs: 12, sm: 6, md: 3 }}>
          <StatCard title="Organizations" value={orgs.length} />
        </Grid>
        <Grid size={{ xs: 12, sm: 6, md: 3 }}>
          <StatCard title="Programs" value={programs.length} />
        </Grid>
        <Grid size={{ xs: 12, sm: 6, md: 3 }}>
          <StatCard title="Service Requests" value={srs.length} />
        </Grid>
        <Grid size={{ xs: 12, sm: 6, md: 3 }}>
          <StatCard
            title="Total Cost (INR)"
            value={`₹${(totalCost / 100000).toFixed(1)}L`}
            color="secondary.main"
          />
        </Grid>
      </Grid>

      <Grid container spacing={2}>
        <Grid size={{ xs: 12, md: 6 }}>
          <Card>
            <CardContent>
              <Typography variant="h6" mb={2}>
                Programs Overview
              </Typography>
              {programs.map((p) => (
                <Box key={p.id} mb={1}>
                  <Typography variant="body2" sx={{ fontWeight: 600 }}>
                    {p.name}
                  </Typography>
                  <Typography variant="caption" color="text.secondary">
                    {p.code}
                  </Typography>
                </Box>
              ))}
            </CardContent>
          </Card>
        </Grid>
        <Grid size={{ xs: 12, md: 6 }}>
          <Card>
            <CardContent>
              <Typography variant="h6" mb={2}>
                Engineering Services
              </Typography>
              {srs.map((sr) => (
                <Box key={sr.id} mb={2}>
                  <Box display="flex" justifyContent="space-between" alignItems="center">
                    <Typography variant="body2" noWrap sx={{ maxWidth: '60%' }}>
                      {sr.title}
                    </Typography>
                    <Chip
                      label={sr.delivery_status}
                      size="small"
                      color={
                        sr.delivery_status === 'IN_PROGRESS'
                          ? 'warning'
                          : sr.delivery_status === 'DELIVERED'
                            ? 'success'
                            : 'default'
                      }
                    />
                  </Box>
                  <LinearProgress
                    variant="determinate"
                    value={sr.planned_hours > 0 ? (sr.actual_hours / sr.planned_hours) * 100 : 0}
                    sx={{ mt: 0.5 }}
                  />
                  <Typography variant="caption" color="text.secondary">
                    {sr.actual_hours}h / {sr.planned_hours}h planned
                  </Typography>
                </Box>
              ))}
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Box>
  );
}
