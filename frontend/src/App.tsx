import React, { useState, useEffect } from 'react';
import {
  AppBar,
  Toolbar,
  Typography,
  Container,
  Button,
  Box,
  Alert,
  Tabs,
  Tab,
  Paper
} from '@mui/material';
import {
  Email as EmailIcon,
  Category as CategoryIcon,
  Analytics as AnalyticsIcon,
  Refresh as RefreshIcon
} from '@mui/icons-material';
import EmailList from './components/EmailList';
import CategoryStats from './components/CategoryStats';
import EmailStats from './components/EmailStats';
import DuplicateList from './components/DuplicateList';
import { analyzeEmails, getCategorizedEmails, getCategoryStats, getEmailStats, getDuplicates } from './services/api';

interface TabPanelProps {
  children?: React.ReactNode;
  index: number;
  value: number;
}

function TabPanel(props: TabPanelProps) {
  const { children, value, index, ...other } = props;
  return (
    <div
      role="tabpanel"
      hidden={value !== index}
      id={`simple-tabpanel-${index}`}
      aria-labelledby={`simple-tab-${index}`}
      {...other}
    >
      {value === index && <Box sx={{ p: 3 }}>{children}</Box>}
    </div>
  );
}

function App() {
  const [tabValue, setTabValue] = useState(0);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [emails, setEmails] = useState<any[]>([]);
  const [categories, setCategories] = useState<any[]>([]);
  const [stats, setStats] = useState<any>(null);
  const [duplicates, setDuplicates] = useState<any[]>([]);

  const handleTabChange = (event: React.SyntheticEvent, newValue: number) => {
    setTabValue(newValue);
  };

  const handleAnalyzeEmails = async () => {
    setLoading(true);
    setError(null);
    try {
      await analyzeEmails('', 100, true);
      await loadData();
    } catch (err) {
      setError('Failed to analyze emails. Make sure you have set up Gmail credentials.');
    } finally {
      setLoading(false);
    }
  };

  const loadData = async () => {
    try {
      console.log('Loading data...');
      const [categorizedEmails, categoryStats, emailStats, duplicateData] = await Promise.all([
        getCategorizedEmails(),
        getCategoryStats(),
        getEmailStats(),
        getDuplicates()
      ]);
      
      console.log('Data loaded:', {
        emails: categorizedEmails.length,
        categories: categoryStats.length,
        stats: emailStats,
        duplicates: duplicateData.length
      });
      
      setEmails(categorizedEmails);
      setCategories(categoryStats);
      setStats(emailStats);
      setDuplicates(duplicateData);
    } catch (err) {
      console.error('Error loading data:', err);
    }
  };

  useEffect(() => {
    loadData();
  }, []);

  return (
    <div className="App">
      <AppBar position="static">
        <Toolbar>
          <EmailIcon sx={{ mr: 2 }} />
          <Typography variant="h6" component="div" sx={{ flexGrow: 1 }}>
            mailTide
          </Typography>
          <Button
            color="inherit"
            startIcon={<RefreshIcon />}
            onClick={handleAnalyzeEmails}
            disabled={loading}
          >
            {loading ? 'Analyzing...' : 'Analyze Emails'}
          </Button>
        </Toolbar>
      </AppBar>

      <Container maxWidth="xl" sx={{ mt: 4 }}>
        {error && (
          <Alert severity="error" sx={{ mb: 2 }}>
            {error}
          </Alert>
        )}

        <Paper sx={{ width: '100%' }}>
          <Box sx={{ borderBottom: 1, borderColor: 'divider' }}>
            <Tabs value={tabValue} onChange={handleTabChange} aria-label="mailTide tabs">
              <Tab icon={<EmailIcon />} label="Emails" />
              <Tab icon={<CategoryIcon />} label="Categories" />
              <Tab icon={<AnalyticsIcon />} label="Analytics" />
              <Tab icon={<RefreshIcon />} label="Duplicates" />
            </Tabs>
          </Box>

          <TabPanel value={tabValue} index={0}>
            <EmailList emails={emails} loading={loading} />
          </TabPanel>

          <TabPanel value={tabValue} index={1}>
            <CategoryStats categories={categories} loading={loading} />
          </TabPanel>

          <TabPanel value={tabValue} index={2}>
            <EmailStats stats={stats} loading={loading} />
          </TabPanel>

          <TabPanel value={tabValue} index={3}>
            <DuplicateList duplicates={duplicates} loading={loading} />
          </TabPanel>
        </Paper>
      </Container>
    </div>
  );
}

export default App;