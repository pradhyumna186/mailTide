import React from 'react';
import {
  Card,
  CardContent,
  Typography,
  Box,
  CircularProgress,
  Alert,
  LinearProgress
} from '@mui/material';
import {
  Email as EmailIcon,
  CheckCircle as CheckCircleIcon,
  Warning as WarningIcon,
  TrendingUp as TrendingUpIcon
} from '@mui/icons-material';

interface EmailStatsProps {
  stats: {
    total_emails: number;
    unique_emails: number;
    duplicate_count: number;
    duplicate_percentage: number;
  } | null;
  loading: boolean;
}

const EmailStats: React.FC<EmailStatsProps> = ({ stats, loading }) => {
  if (loading) {
    return (
      <Box display="flex" justifyContent="center" p={4}>
        <CircularProgress />
      </Box>
    );
  }

  if (!stats) {
    return (
      <Alert severity="info">
        No statistics available. Click "Analyze Emails" to start analyzing your Gmail.
      </Alert>
    );
  }

  const duplicatePercentage = stats.duplicate_percentage || 0;
  const uniquePercentage = 100 - duplicatePercentage;

  const getDuplicateColor = (percentage: number) => {
    if (percentage < 10) return 'success';
    if (percentage < 25) return 'warning';
    return 'error';
  };

  const getDuplicateIcon = (percentage: number) => {
    if (percentage < 10) return <CheckCircleIcon color="success" />;
    if (percentage < 25) return <WarningIcon color="warning" />;
    return <WarningIcon color="error" />;
  };

  return (
    <Box>
      <Typography variant="h6" gutterBottom>
        Email Analytics
      </Typography>
      
      <Box sx={{ display: 'flex', flexDirection: 'column', gap: 3 }}>
        <Box sx={{ display: 'flex', flexDirection: { xs: 'column', sm: 'row' }, gap: 3, flexWrap: 'wrap' }}>
          <Box sx={{ flex: '1 1 200px', minWidth: '200px' }}>
            <Card>
              <CardContent>
                <Box display="flex" alignItems="center" mb={2}>
                  <EmailIcon color="primary" sx={{ mr: 1 }} />
                  <Typography variant="h6">Total Emails</Typography>
                </Box>
                <Typography variant="h3" color="primary">
                  {stats.total_emails.toLocaleString()}
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  Analyzed emails
                </Typography>
              </CardContent>
            </Card>
          </Box>

          <Box sx={{ flex: '1 1 200px', minWidth: '200px' }}>
            <Card>
              <CardContent>
                <Box display="flex" alignItems="center" mb={2}>
                  <CheckCircleIcon color="success" sx={{ mr: 1 }} />
                  <Typography variant="h6">Unique Emails</Typography>
                </Box>
                <Typography variant="h3" color="success.main">
                  {stats.unique_emails.toLocaleString()}
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  {uniquePercentage.toFixed(1)}% of total
                </Typography>
              </CardContent>
            </Card>
          </Box>

          <Box sx={{ flex: '1 1 200px', minWidth: '200px' }}>
            <Card>
              <CardContent>
                <Box display="flex" alignItems="center" mb={2}>
                  {getDuplicateIcon(duplicatePercentage)}
                  <Typography variant="h6" sx={{ ml: 1 }}>Duplicates</Typography>
                </Box>
                <Typography variant="h3" color={getDuplicateColor(duplicatePercentage) + '.main'}>
                  {stats.duplicate_count.toLocaleString()}
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  {duplicatePercentage.toFixed(1)}% of total
                </Typography>
              </CardContent>
            </Card>
          </Box>

          <Box sx={{ flex: '1 1 200px', minWidth: '200px' }}>
            <Card>
              <CardContent>
                <Box display="flex" alignItems="center" mb={2}>
                  <TrendingUpIcon color="info" sx={{ mr: 1 }} />
                  <Typography variant="h6">Efficiency</Typography>
                </Box>
                <Typography variant="h3" color="info.main">
                  {uniquePercentage.toFixed(0)}%
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  Unique content ratio
                </Typography>
              </CardContent>
            </Card>
          </Box>
        </Box>

        <Box>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Duplicate Analysis
              </Typography>
              <Box mb={2}>
                <Box display="flex" justifyContent="space-between" mb={1}>
                  <Typography variant="body2">Unique Emails</Typography>
                  <Typography variant="body2">{uniquePercentage.toFixed(1)}%</Typography>
                </Box>
                <LinearProgress
                  variant="determinate"
                  value={uniquePercentage}
                  color="success"
                  sx={{ height: 8, borderRadius: 4 }}
                />
              </Box>
              <Box>
                <Box display="flex" justifyContent="space-between" mb={1}>
                  <Typography variant="body2">Duplicate Emails</Typography>
                  <Typography variant="body2">{duplicatePercentage.toFixed(1)}%</Typography>
                </Box>
                <LinearProgress
                  variant="determinate"
                  value={duplicatePercentage}
                  color={getDuplicateColor(duplicatePercentage)}
                  sx={{ height: 8, borderRadius: 4 }}
                />
              </Box>
              <Box mt={2}>
                <Typography variant="body2" color="text.secondary">
                  {duplicatePercentage > 25 
                    ? "High duplicate rate detected. Consider cleaning up your inbox."
                    : duplicatePercentage > 10
                    ? "Moderate duplicate rate. Some cleanup recommended."
                    : "Low duplicate rate. Your inbox is well organized!"
                  }
                </Typography>
              </Box>
            </CardContent>
          </Card>
        </Box>
      </Box>
    </Box>
  );
};

export default EmailStats;
