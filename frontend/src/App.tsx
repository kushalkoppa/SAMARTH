import { ThemeProvider } from '@mui/material/styles';
import { BrowserRouter, Route, Routes } from 'react-router-dom';
import theme from './theme';
import AppShell from './components/AppShell';
import Dashboard from './pages/Dashboard';
import Programs from './pages/Programs';
import VirtualAssets from './pages/VirtualAssets';
import EngineeringServices from './pages/EngineeringServices';
import ArtifactExchange from './pages/ArtifactExchange';
import TestCampaigns from './pages/TestCampaigns';
import RegulatoryEvidence from './pages/RegulatoryEvidence';
import Administration from './pages/Administration';

export default function App() {
  return (
    <ThemeProvider theme={theme}>
      <BrowserRouter>
        <AppShell>
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/programs" element={<Programs />} />
            <Route path="/virtual-assets" element={<VirtualAssets />} />
            <Route path="/engineering-services" element={<EngineeringServices />} />
            <Route path="/artifact-exchange" element={<ArtifactExchange />} />
            <Route path="/test-campaigns" element={<TestCampaigns />} />
            <Route path="/regulatory-evidence" element={<RegulatoryEvidence />} />
            <Route path="/administration" element={<Administration />} />
          </Routes>
        </AppShell>
      </BrowserRouter>
    </ThemeProvider>
  );
}
