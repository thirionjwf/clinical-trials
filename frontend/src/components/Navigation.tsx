import React from 'react';
import { Tabs, Tab, Box } from '@mui/material';
import { useNavigate, useLocation } from 'react-router-dom';

const Navigation: React.FC = () => {
  const navigate = useNavigate();
  const location = useLocation();

  const getCurrentTab = () => {
    switch (location.pathname) {
      case '/':
        return 0;
      case '/patients':
        return 1;
      case '/trials':
        return 2;
      default:
        return 0;
    }
  };

  const handleTabChange = (event: React.SyntheticEvent, newValue: number) => {
    switch (newValue) {
      case 0:
        navigate('/');
        break;
      case 1:
        navigate('/patients');
        break;
      case 2:
        navigate('/trials');
        break;
    }
  };

  return (
    <Box sx={{ borderBottom: 1, borderColor: 'divider' }}>
      <Tabs value={getCurrentTab()} onChange={handleTabChange} aria-label="navigation tabs">
        <Tab label="Dashboard" />
        <Tab label="Patients" />
        <Tab label="Trials" />
      </Tabs>
    </Box>
  );
};

export default Navigation;
