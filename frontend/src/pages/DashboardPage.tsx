import React, { useState, useEffect } from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  CardActions,
  Button,
  Chip,
  Paper,
} from '@mui/material';
import {
  Person as PersonIcon,
  Science as ScienceIcon,
  Assessment as AssessmentIcon,
  CheckCircle as CheckCircleIcon,
} from '@mui/icons-material';
import { patientService, trialService } from '../services/api';
import { Patient, Trial } from '../types';

interface DashboardStats {
  totalPatients: number;
  totalTrials: number;
  activeTrials: number;
  recentAssessments: number;
}

const DashboardPage: React.FC = () => {
  const [stats, setStats] = useState<DashboardStats>({
    totalPatients: 0,
    totalTrials: 0,
    activeTrials: 0,
    recentAssessments: 0,
  });
  const [recentPatients, setRecentPatients] = useState<Patient[]>([]);
  const [recentTrials, setRecentTrials] = useState<Trial[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDashboardData();
  }, []);

  const loadDashboardData = async () => {
    try {
      const [patients, trials] = await Promise.all([
        patientService.getAll(),
        trialService.getAll(),
      ]);

      setStats({
        totalPatients: patients.length,
        totalTrials: trials.length,
        activeTrials: trials.filter(t => t.status === 'Recruiting').length,
        recentAssessments: 0, // This would come from eligibility assessments
      });

      // Get 5 most recent patients and trials
      setRecentPatients(patients.slice(0, 5));
      setRecentTrials(trials.slice(0, 5));
    } catch (error) {
      console.error('Error loading dashboard data:', error);
    } finally {
      setLoading(false);
    }
  };

  const StatCard: React.FC<{ title: string; value: number; icon: React.ReactNode; color: string }> = ({
    title,
    value,
    icon,
    color,
  }) => (
    <Card>
      <CardContent>
        <Box display="flex" alignItems="center" justifyContent="space-between">
          <Box>
            <Typography color="textSecondary" gutterBottom>
              {title}
            </Typography>
            <Typography variant="h4" component="div">
              {value}
            </Typography>
          </Box>
          <Box sx={{ color }}>{icon}</Box>
        </Box>
      </CardContent>
    </Card>
  );

  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleDateString();
  };

  if (loading) {
    return <Typography>Loading dashboard...</Typography>;
  }

  return (
    <Box>
      <Typography variant="h4" component="h1" gutterBottom>
        Dashboard
      </Typography>

      {/* Stats Cards */}
      <Grid container spacing={3} mb={4}>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Total Patients"
            value={stats.totalPatients}
            icon={<PersonIcon fontSize="large" />}
            color="#1976d2"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Total Trials"
            value={stats.totalTrials}
            icon={<ScienceIcon fontSize="large" />}
            color="#2e7d32"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Active Trials"
            value={stats.activeTrials}
            icon={<CheckCircleIcon fontSize="large" />}
            color="#ed6c02"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Recent Assessments"
            value={stats.recentAssessments}
            icon={<AssessmentIcon fontSize="large" />}
            color="#9c27b0"
          />
        </Grid>
      </Grid>

      <Grid container spacing={3}>
        {/* Recent Patients */}
        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 2 }}>
            <Typography variant="h6" gutterBottom>
              Recent Patients
            </Typography>
            {recentPatients.length > 0 ? (
              recentPatients.map((patient) => (
                <Card key={patient.patient_id} sx={{ mb: 2 }}>
                  <CardContent>
                    <Typography variant="h6">
                      {patient.first_name} {patient.last_name}
                    </Typography>
                    <Typography color="textSecondary" gutterBottom>
                      DOB: {formatDate(patient.date_of_birth)}
                    </Typography>
                    <Typography variant="body2">
                      Phone: {patient.phone}
                    </Typography>
                  </CardContent>
                  <CardActions>
                    <Button size="small" color="primary">
                      View Details
                    </Button>
                  </CardActions>
                </Card>
              ))
            ) : (
              <Typography color="textSecondary">No patients yet</Typography>
            )}
          </Paper>
        </Grid>

        {/* Recent Trials */}
        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 2 }}>
            <Typography variant="h6" gutterBottom>
              Recent Trials
            </Typography>
            {recentTrials.length > 0 ? (
              recentTrials.map((trial) => (
                <Card key={trial.trial_id} sx={{ mb: 2 }}>
                  <CardContent>
                    <Typography variant="h6">{trial.name}</Typography>
                    <Typography color="textSecondary" gutterBottom>
                      {trial.condition_code}
                    </Typography>
                    <Box display="flex" gap={1} mt={1}>
                      {trial.phase && (
                        <Chip label={trial.phase} size="small" />
                      )}
                      <Chip 
                        label={trial.status || 'Unknown'} 
                        size="small"
                        color={trial.status === 'Recruiting' ? 'success' : 'default'}
                      />
                    </Box>
                  </CardContent>
                  <CardActions>
                    <Button size="small" color="primary">
                      View Details
                    </Button>
                  </CardActions>
                </Card>
              ))
            ) : (
              <Typography color="textSecondary">No trials yet</Typography>
            )}
          </Paper>
        </Grid>
      </Grid>
    </Box>
  );
};

export default DashboardPage;
