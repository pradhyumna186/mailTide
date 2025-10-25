import React from 'react';
import {
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  Box,
  Typography,
  CircularProgress,
  Alert,
  Chip,
  Card,
  CardContent
} from '@mui/material';
import { Compare as CompareIcon, Warning as WarningIcon } from '@mui/icons-material';

interface Duplicate {
  email1: {
    id: string;
    subject: string;
    sender: string;
  };
  email2: {
    id: string;
    subject: string;
    sender: string;
  };
  similarity_score: number;
}

interface DuplicateListProps {
  duplicates: Duplicate[];
  loading: boolean;
}

const DuplicateList: React.FC<DuplicateListProps> = ({ duplicates, loading }) => {
  const getSimilarityColor = (score: number) => {
    if (score > 0.8) return 'error';
    if (score > 0.6) return 'warning';
    return 'info';
  };

  const getSimilarityLabel = (score: number) => {
    if (score > 0.9) return 'Very High';
    if (score > 0.8) return 'High';
    if (score > 0.6) return 'Medium';
    return 'Low';
  };

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" p={4}>
        <CircularProgress />
      </Box>
    );
  }

  if (duplicates.length === 0) {
    return (
      <Alert severity="info">
        No duplicates found. Your inbox is clean!
      </Alert>
    );
  }

  return (
    <Box>
      <Typography variant="h6" gutterBottom>
        Duplicate Emails ({duplicates.length} pairs found)
      </Typography>
      
      <Card sx={{ mb: 3 }}>
        <CardContent>
          <Box display="flex" alignItems="center" mb={2}>
            <WarningIcon color="warning" sx={{ mr: 1 }} />
            <Typography variant="h6">Duplicate Analysis</Typography>
          </Box>
          <Typography variant="body2" color="text.secondary">
            Found {duplicates.length} pairs of similar emails. Consider removing duplicates to clean up your inbox.
          </Typography>
        </CardContent>
      </Card>

      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Email 1</TableCell>
              <TableCell>Email 2</TableCell>
              <TableCell>Similarity</TableCell>
              <TableCell>Actions</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {duplicates.map((duplicate, index) => (
              <TableRow key={index}>
                <TableCell>
                  <Box>
                    <Typography variant="subtitle2" fontWeight="bold">
                      {duplicate.email1.subject || '(No Subject)'}
                    </Typography>
                    <Typography variant="caption" color="text.secondary">
                      From: {duplicate.email1.sender}
                    </Typography>
                  </Box>
                </TableCell>
                <TableCell>
                  <Box>
                    <Typography variant="subtitle2" fontWeight="bold">
                      {duplicate.email2.subject || '(No Subject)'}
                    </Typography>
                    <Typography variant="caption" color="text.secondary">
                      From: {duplicate.email2.sender}
                    </Typography>
                  </Box>
                </TableCell>
                <TableCell>
                  <Box display="flex" alignItems="center" gap={1}>
                    <Chip
                      label={`${(duplicate.similarity_score * 100).toFixed(0)}%`}
                      size="small"
                      color={getSimilarityColor(duplicate.similarity_score)}
                    />
                    <Typography variant="caption" color="text.secondary">
                      {getSimilarityLabel(duplicate.similarity_score)}
                    </Typography>
                  </Box>
                </TableCell>
                <TableCell>
                  <Box display="flex" alignItems="center" gap={1}>
                    <CompareIcon color="action" fontSize="small" />
                    <Typography variant="caption" color="text.secondary">
                      Compare
                    </Typography>
                  </Box>
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>
    </Box>
  );
};

export default DuplicateList;
