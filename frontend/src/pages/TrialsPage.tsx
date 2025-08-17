import React, { useState, useEffect } from 'react';
import {
  Box,
  Typography,
  Button,
  Paper,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Grid,
  Chip,
} from '@mui/material';
import { Add as AddIcon, Science as ScienceIcon } from '@mui/icons-material';
import { trialService } from '../services/api';
import { Trial, TrialCreate } from '../types';

const TrialsPage: React.FC = () => {
  const [trials, setTrials] = useState<Trial[]>([]);
  const [open, setOpen] = useState(false);
  const [loading, setLoading] = useState(true);
  const [formData, setFormData] = useState<TrialCreate>({
    name: '',
    condition_code: '',
    phase: '',
    status: 'Recruiting',
    eligibility_summary: '',
  });

  const conditionOptions = [
    { code: 'E11', name: 'Type 2 Diabetes Mellitus' },
    { code: 'I10', name: 'Essential Hypertension' },
    { code: 'J44.1', name: 'COPD' },
    { code: 'J45.5', name: 'Severe Asthma' },
    { code: 'M06.9', name: 'Rheumatoid Arthritis' },
    { code: 'L40.0', name: 'Psoriasis' },
    { code: 'C50.9', name: 'Breast Cancer' },
    { code: 'C61', name: 'Prostate Cancer' },
    { code: 'G30.1', name: 'Alzheimer\'s Disease' },
    { code: 'F32.2', name: 'Major Depressive Disorder' },
  ];

  useEffect(() => {
    loadTrials();
  }, []);

  const loadTrials = async () => {
    try {
      const data = await trialService.getAll();
      setTrials(data);
    } catch (error) {
      console.error('Error loading trials:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async () => {
    try {
      await trialService.create(formData);
      setOpen(false);
      setFormData({
        name: '',
        condition_code: '',
        phase: '',
        status: 'Recruiting',
        eligibility_summary: '',
      });
      loadTrials();
    } catch (error) {
      console.error('Error creating trial:', error);
    }
  };

  const handleInputChange = (field: keyof TrialCreate) => (
    event: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement> | any
  ) => {
    setFormData({
      ...formData,
      [field]: event.target.value,
    });
  };

  const getConditionName = (code: string) => {
    const condition = conditionOptions.find(c => c.code === code);
    return condition ? condition.name : code;
  };

  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleDateString();
  };

  if (loading) {
    return <Typography>Loading trials...</Typography>;
  }

  return (
    <Box>
      <Box display="flex" justifyContent="space-between" alignItems="center" mb={3}>
        <Typography variant="h4" component="h1">
          <ScienceIcon sx={{ mr: 1, verticalAlign: 'middle' }} />
          Clinical Trials
        </Typography>
        <Button
          variant="contained"
          startIcon={<AddIcon />}
          onClick={() => setOpen(true)}
        >
          Add Trial
        </Button>
      </Box>

      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>ID</TableCell>
              <TableCell>Trial Name</TableCell>
              <TableCell>Condition</TableCell>
              <TableCell>Phase</TableCell>
              <TableCell>Status</TableCell>
              <TableCell>Created</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {trials.map((trial) => (
              <TableRow key={trial.trial_id}>
                <TableCell>{trial.trial_id}</TableCell>
                <TableCell>{trial.name}</TableCell>
                <TableCell>{getConditionName(trial.condition_code)}</TableCell>
                <TableCell>
                  <Chip label={trial.phase || 'Not specified'} size="small" />
                </TableCell>
                <TableCell>
                  <Chip 
                    label={trial.status || 'Unknown'} 
                    size="small"
                    color={trial.status === 'Recruiting' ? 'success' : 'default'}
                  />
                </TableCell>
                <TableCell>{formatDate(trial.created_at)}</TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>

      <Dialog open={open} onClose={() => setOpen(false)} maxWidth="md" fullWidth>
        <DialogTitle>Add New Clinical Trial</DialogTitle>
        <DialogContent>
          <Grid container spacing={2} sx={{ mt: 1 }}>
            <Grid item xs={12}>
              <TextField
                fullWidth
                label="Trial Name"
                value={formData.name}
                onChange={handleInputChange('name')}
                required
              />
            </Grid>
            <Grid item xs={6}>
              <FormControl fullWidth>
                <InputLabel>Condition</InputLabel>
                <Select
                  value={formData.condition_code}
                  onChange={handleInputChange('condition_code')}
                  label="Condition"
                  required
                >
                  {conditionOptions.map((condition) => (
                    <MenuItem key={condition.code} value={condition.code}>
                      {condition.name}
                    </MenuItem>
                  ))}
                </Select>
              </FormControl>
            </Grid>
            <Grid item xs={6}>
              <FormControl fullWidth>
                <InputLabel>Phase</InputLabel>
                <Select
                  value={formData.phase}
                  onChange={handleInputChange('phase')}
                  label="Phase"
                >
                  <MenuItem value="Phase 1">Phase 1</MenuItem>
                  <MenuItem value="Phase 2">Phase 2</MenuItem>
                  <MenuItem value="Phase 3">Phase 3</MenuItem>
                  <MenuItem value="Phase 4">Phase 4</MenuItem>
                </Select>
              </FormControl>
            </Grid>
            <Grid item xs={6}>
              <FormControl fullWidth>
                <InputLabel>Status</InputLabel>
                <Select
                  value={formData.status}
                  onChange={handleInputChange('status')}
                  label="Status"
                >
                  <MenuItem value="Recruiting">Recruiting</MenuItem>
                  <MenuItem value="Active">Active</MenuItem>
                  <MenuItem value="Completed">Completed</MenuItem>
                  <MenuItem value="Suspended">Suspended</MenuItem>
                </Select>
              </FormControl>
            </Grid>
            <Grid item xs={12}>
              <TextField
                fullWidth
                multiline
                rows={4}
                label="Eligibility Summary"
                value={formData.eligibility_summary}
                onChange={handleInputChange('eligibility_summary')}
              />
            </Grid>
          </Grid>
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setOpen(false)}>Cancel</Button>
          <Button onClick={handleSubmit} variant="contained">
            Create Trial
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default TrialsPage;
