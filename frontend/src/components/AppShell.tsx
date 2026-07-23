import React, { useState } from 'react';
import {
  AppBar,
  Avatar,
  Box,
  CssBaseline,
  Divider,
  Drawer,
  IconButton,
  List,
  ListItem,
  ListItemButton,
  ListItemIcon,
  ListItemText,
  Toolbar,
  Tooltip,
  Typography,
  useMediaQuery,
} from '@mui/material';
import { useTheme } from '@mui/material/styles';
import {
  AdminPanelSettings,
  Build,
  ChevronLeft,
  Dashboard,
  FolderSpecial,
  Gavel,
  Memory,
  Menu as MenuIcon,
  Science,
  SwapHoriz,
} from '@mui/icons-material';
import { useLocation, useNavigate } from 'react-router-dom';
import { mockCurrentUser } from '../mock/auth';

const DRAWER_WIDTH = 240;

const navItems = [
  { label: 'Dashboard', icon: <Dashboard />, path: '/' },
  { label: 'Programs', icon: <FolderSpecial />, path: '/programs' },
  { label: 'Virtual Assets', icon: <Memory />, path: '/virtual-assets' },
  { label: 'Engineering Services', icon: <Build />, path: '/engineering-services' },
  { label: 'Artifact Exchange', icon: <SwapHoriz />, path: '/artifact-exchange' },
  { label: 'Test Campaigns', icon: <Science />, path: '/test-campaigns' },
  { label: 'Regulatory Evidence', icon: <Gavel />, path: '/regulatory-evidence' },
  { label: 'Administration', icon: <AdminPanelSettings />, path: '/administration' },
];

interface Props {
  children: React.ReactNode;
}

export default function AppShell({ children }: Props) {
  const theme = useTheme();
  const isMobile = useMediaQuery(theme.breakpoints.down('md'));
  const [open, setOpen] = useState(!isMobile);
  const navigate = useNavigate();
  const location = useLocation();

  const drawerContent = (
    <Box sx={{ display: 'flex', flexDirection: 'column', height: '100%' }}>
      <Toolbar sx={{ justifyContent: 'space-between' }}>
        <Typography variant="h6" sx={{ color: 'primary.main', fontWeight: 700 }}>
          SAMARTH
        </Typography>
        {isMobile && (
          <IconButton onClick={() => setOpen(false)}>
            <ChevronLeft />
          </IconButton>
        )}
      </Toolbar>
      <Divider />
      <List sx={{ flex: 1 }}>
        {navItems.map((item) => (
          <ListItem key={item.path} disablePadding>
            <ListItemButton
              selected={location.pathname === item.path}
              onClick={() => {
                navigate(item.path);
                if (isMobile) setOpen(false);
              }}
              sx={{ borderRadius: 1, mx: 1, my: 0.25 }}
            >
              <ListItemIcon sx={{ minWidth: 36 }}>{item.icon}</ListItemIcon>
              <ListItemText
                primary={item.label}
                slotProps={{ primary: { style: { fontSize: 14 } } }}
              />
            </ListItemButton>
          </ListItem>
        ))}
      </List>
      <Divider />
      <Box sx={{ p: 2, display: 'flex', alignItems: 'center', gap: 1 }}>
        <Avatar sx={{ width: 32, height: 32, bgcolor: 'primary.main', fontSize: 14 }}>
          {mockCurrentUser.name[0]}
        </Avatar>
        <Box>
          <Typography variant="body2" sx={{ fontWeight: 600 }}>
            {mockCurrentUser.name}
          </Typography>
          <Typography variant="caption" color="text.secondary">
            {mockCurrentUser.role}
          </Typography>
        </Box>
      </Box>
    </Box>
  );

  return (
    <Box sx={{ display: 'flex' }}>
      <CssBaseline />
      <AppBar position="fixed" sx={{ zIndex: theme.zIndex.drawer + 1, bgcolor: 'primary.main' }}>
        <Toolbar>
          <IconButton color="inherit" edge="start" onClick={() => setOpen(!open)} sx={{ mr: 2 }}>
            <MenuIcon />
          </IconButton>
          <Typography variant="h6" sx={{ flexGrow: 1 }}>
            Simulation-Assisted Mobility Assessment and Regulatory Testing Hub
          </Typography>
          <Tooltip title={`${mockCurrentUser.name} — ${mockCurrentUser.organization}`}>
            <Avatar sx={{ bgcolor: 'secondary.main', cursor: 'pointer', width: 36, height: 36 }}>
              {mockCurrentUser.name[0]}
            </Avatar>
          </Tooltip>
        </Toolbar>
      </AppBar>

      <Drawer
        variant={isMobile ? 'temporary' : 'persistent'}
        open={open}
        onClose={() => setOpen(false)}
        sx={{
          width: DRAWER_WIDTH,
          flexShrink: 0,
          '& .MuiDrawer-paper': { width: DRAWER_WIDTH, boxSizing: 'border-box' },
        }}
      >
        {drawerContent}
      </Drawer>

      <Box
        component="main"
        sx={{
          flexGrow: 1,
          p: 3,
          mt: 8,
          minHeight: '100vh',
          bgcolor: 'background.default',
          transition: theme.transitions.create('margin', {
            easing: theme.transitions.easing.sharp,
            duration: theme.transitions.duration.leavingScreen,
          }),
          ...(open && !isMobile && { ml: `${DRAWER_WIDTH}px` }),
        }}
      >
        {children}
      </Box>
    </Box>
  );
}
