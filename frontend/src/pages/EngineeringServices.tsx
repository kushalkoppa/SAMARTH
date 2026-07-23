// @ts-nocheck
import { useEffect, useState } from 'react';
import {
  Accordion,
  AccordionDetails,
  AccordionSummary,
  Avatar,
  Box,
  Card,
  CardContent,
  Chip,
  CircularProgress,
  Divider,
  LinearProgress,
  List,
  ListItem,
  ListItemAvatar,
  ListItemText,
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableRow,
  Typography,
} from '@mui/material';
import Grid from '@mui/material/Grid';
import { AttachFile, Commit, ExpandMore } from '@mui/icons-material';
import { getServiceRequests, type ServiceRequest } from '../api/serviceRequests';
import { mockCommits } from '../mock/commits';

function formatINR(v: number) {
  if (v >= 100000) return `₹${(v / 100000).toFixed(2)}L`;
  return `₹${v.toLocaleString('en-IN')}`;
}

const statusColor = (s: string) => {
  const map: Record<string, 'default' | 'warning' | 'success' | 'error' | 'info'> = {
    PLANNED: 'default',
    IN_PROGRESS: 'warning',
    DELIVERED: 'success',
    ON_HOLD: 'info',
    CANCELLED: 'error',
  };
  return map[s] ?? 'default';
};

function CostRow({ label, value }: { label: string; value: string }) {
  return (
    <Box display="flex" justifyContent="space-between" py={0.5}>
      <Typography variant="body2" color="text.secondary">
        {label}
      </Typography>
      <Typography variant="body2" fontWeight={600}>
        {value}
      </Typography>
    </Box>
  );
}

function ServiceRequestCard({ sr }: { sr: ServiceRequest }) {
  const progress = sr.planned_hours > 0 ? (sr.actual_hours / sr.planned_hours) * 100 : 0;

  return (
    <Card sx={{ mb: 2 }}>
      <CardContent>
        <Box display="flex" justifyContent="space-between" alignItems="flex-start" mb={1}>
          <Typography variant="h6">{sr.title}</Typography>
          <Chip label={sr.delivery_status.replace('_', ' ')} color={statusColor(sr.delivery_status)} />
        </Box>
        <Typography variant="body2" color="text.secondary" mb={2}>
          {sr.description}
        </Typography>

        <Grid container spacing={2} mb={2}>
          {[
            { label: 'Planned Hours', value: `${sr.planned_hours}h` },
            { label: 'Actual Hours', value: `${sr.actual_hours}h` },
            { label: 'Remaining Hours', value: `${sr.remaining_hours}h` },
          ].map((metric) => (
            <Grid key={metric.label} size={4}>
              <Box textAlign="center" bgcolor="background.default" p={1} borderRadius={1}>
                <Typography variant="caption" color="text.secondary">
                  {metric.label}
                </Typography>
                <Typography variant="h6" fontWeight={700}>
                  {metric.value}
                </Typography>
              </Box>
            </Grid>
          ))}
        </Grid>

        <LinearProgress
          variant="determinate"
          value={Math.min(100, progress)}
          sx={{ mb: 0.5, height: 8, borderRadius: 4 }}
        />
        <Typography variant="caption" color="text.secondary">
          {progress.toFixed(1)}% complete
        </Typography>

        <Divider sx={{ my: 2 }} />
        <Typography variant="subtitle2" mb={1}>
          Cost Breakdown
        </Typography>
        <CostRow label="Labour" value={formatINR(sr.labour_cost)} />
        <CostRow label="Tool Licensing" value={formatINR(sr.tool_cost)} />
        <CostRow label="Cloud / HPC" value={formatINR(sr.cloud_cost)} />
        <Divider sx={{ my: 1 }} />
        <CostRow label="Total Cost" value={formatINR(sr.total_cost)} />

        {sr.work_packages.length > 0 && (
          <Accordion disableGutters elevation={0} sx={{ mt: 2, border: '1px solid', borderColor: 'divider' }}>
            <AccordionSummary expandIcon={<ExpandMore />}>
              <Typography variant="subtitle2">Work Packages ({sr.work_packages.length})</Typography>
            </AccordionSummary>
            <AccordionDetails>
              <Table size="small">
                <TableHead>
                  <TableRow>
                    <TableCell>Name</TableCell>
                    <TableCell>Planned</TableCell>
                    <TableCell>Actual</TableCell>
                    <TableCell>Progress</TableCell>
                  </TableRow>
                </TableHead>
                <TableBody>
                  {sr.work_packages.map((wp) => (
                    <TableRow key={wp.id}>
                      <TableCell>{wp.name}</TableCell>
                      <TableCell>{wp.planned_hours}h</TableCell>
                      <TableCell>{wp.actual_hours}h</TableCell>
                      <TableCell>
                        <Box display="flex" alignItems="center" gap={1}>
                          <LinearProgress
                            variant="determinate"
                            value={wp.progress_percent}
                            sx={{ flex: 1, height: 6, borderRadius: 3 }}
                          />
                          <Typography variant="caption">{wp.progress_percent}%</Typography>
                        </Box>
                      </TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            </AccordionDetails>
          </Accordion>
        )}

        {sr.artifacts.length > 0 && (
          <Accordion disableGutters elevation={0} sx={{ mt: 1, border: '1px solid', borderColor: 'divider' }}>
            <AccordionSummary expandIcon={<ExpandMore />}>
              <Typography variant="subtitle2">Linked Artifacts ({sr.artifacts.length})</Typography>
            </AccordionSummary>
            <AccordionDetails>
              {sr.artifacts.map((artifact) => (
                <Box key={artifact.id} display="flex" alignItems="center" gap={1} py={0.5}>
                  <AttachFile fontSize="small" color="action" />
                  <Box flex={1}>
                    <Typography variant="body2">{artifact.name}</Typography>
                    <Typography variant="caption" color="text.secondary">
                      {artifact.artifact_type} · v{artifact.version}
                    </Typography>
                  </Box>
                </Box>
              ))}
            </AccordionDetails>
          </Accordion>
        )}

        <Accordion disableGutters elevation={0} sx={{ mt: 1, border: '1px solid', borderColor: 'divider' }}>
          <AccordionSummary expandIcon={<ExpandMore />}>
            <Typography variant="subtitle2">Latest Commits (mock)</Typography>
          </AccordionSummary>
          <AccordionDetails>
            <List dense disablePadding>
              {mockCommits.slice(0, 3).map((commit) => (
                <ListItem key={commit.sha} disablePadding sx={{ py: 0.5 }}>
                  <ListItemAvatar>
                    <Avatar sx={{ width: 28, height: 28, bgcolor: 'primary.light', fontSize: 12 }}>
                      <Commit fontSize="small" />
                    </Avatar>
                  </ListItemAvatar>
                  <ListItemText
                    primary={<Typography variant="body2">{commit.message}</Typography>}
                    secondary={`${commit.author} · ${new Date(commit.timestamp).toLocaleDateString('en-IN')}`}
                  />
                </ListItem>
              ))}
            </List>
          </AccordionDetails>
        </Accordion>
      </CardContent>
    </Card>
  );
}

export default function EngineeringServices() {
  const [srs, setSrs] = useState<ServiceRequest[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getServiceRequests().then(setSrs).catch(console.error).finally(() => setLoading(false));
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
        Engineering Services
      </Typography>
      {srs.map((sr) => (
        <ServiceRequestCard key={sr.id} sr={sr} />
      ))}
    </Box>
  );
}
