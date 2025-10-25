import React from 'react';
import {
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  Chip,
  Box,
  Typography,
  CircularProgress,
  Alert
} from '@mui/material';
import { Email as EmailIcon, Link as LinkIcon } from '@mui/icons-material';

interface Email {
  id: string;
  subject: string;
  sender: string;
  date: string;
  category: string;
  confidence: number;
  is_automated: boolean;
  unsubscribe_link?: string;
}

interface EmailListProps {
  emails: Email[];
  loading: boolean;
}

const EmailList: React.FC<EmailListProps> = ({ emails, loading }) => {
  const getCategoryColor = (category: string) => {
    const colors: { [key: string]: string } = {
      'Banking & Finance': '#f44336',
      'Newsletters & Subscriptions': '#2196f3',
      'E-commerce & Shopping': '#ff9800',
      'Social Media & Communication': '#9c27b0',
      'Travel & Transportation': '#00bcd4',
      'Health & Fitness': '#4caf50',
      'Entertainment & Media': '#ff5722',
      'Professional & Career': '#607d8b',
      'Technology & Software': '#795548',
      'Utilities & Services': '#9e9e9e',
      'Personal & Lifestyle': '#e91e63',
      'Unknown': '#757575'
    };
    return colors[category] || '#757575';
  };

  const formatDate = (dateString: string) => {
    try {
      return new Date(dateString).toLocaleDateString();
    } catch {
      return dateString;
    }
  };

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" p={4}>
        <CircularProgress />
      </Box>
    );
  }

  if (emails.length === 0) {
    return (
      <Alert severity="info">
        No emails found. Click "Analyze Emails" to start analyzing your Gmail.
      </Alert>
    );
  }

  return (
    <Box>
      <Typography variant="h6" gutterBottom>
        Categorized Emails ({emails.length})
      </Typography>
      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Subject</TableCell>
              <TableCell>Sender</TableCell>
              <TableCell>Category</TableCell>
              <TableCell>Confidence</TableCell>
              <TableCell>Type</TableCell>
              <TableCell>Date</TableCell>
              <TableCell>Actions</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {emails.map((email) => (
              <TableRow key={email.id}>
                <TableCell>
                  <Box display="flex" alignItems="center">
                    <EmailIcon sx={{ mr: 1, fontSize: 16 }} />
                    {email.subject || '(No Subject)'}
                  </Box>
                </TableCell>
                <TableCell>{email.sender}</TableCell>
                <TableCell>
                  <Chip
                    label={email.category}
                    size="small"
                    sx={{
                      backgroundColor: getCategoryColor(email.category),
                      color: 'white',
                      fontWeight: 'bold'
                    }}
                  />
                </TableCell>
                <TableCell>
                  <Chip
                    label={`${(email.confidence * 100).toFixed(0)}%`}
                    size="small"
                    color={email.confidence > 0.7 ? 'success' : email.confidence > 0.4 ? 'warning' : 'error'}
                  />
                </TableCell>
                <TableCell>
                  <Chip
                    label={email.is_automated ? 'Automated' : 'Personal'}
                    size="small"
                    color={email.is_automated ? 'secondary' : 'primary'}
                  />
                </TableCell>
                <TableCell>{formatDate(email.date)}</TableCell>
                <TableCell>
                  {email.unsubscribe_link && (
                    <Chip
                      icon={<LinkIcon />}
                      label="Unsubscribe"
                      size="small"
                      color="error"
                      clickable
                      onClick={() => window.open(email.unsubscribe_link, '_blank')}
                    />
                  )}
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>
    </Box>
  );
};

export default EmailList;
