import axios from 'axios';
import { Patient, PatientCreate, Trial, TrialCreate, EligibilityAssessment } from '../types';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const patientService = {
  getAll: async (): Promise<Patient[]> => {
    const response = await api.get('/patients/');
    return response.data;
  },

  getById: async (id: number): Promise<Patient> => {
    const response = await api.get(`/patients/${id}`);
    return response.data;
  },

  create: async (patient: PatientCreate): Promise<Patient> => {
    const response = await api.post('/patients/', patient);
    return response.data;
  },

  update: async (id: number, patient: Partial<PatientCreate>): Promise<Patient> => {
    const response = await api.put(`/patients/${id}`, patient);
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await api.delete(`/patients/${id}`);
  },
};

export const trialService = {
  getAll: async (): Promise<Trial[]> => {
    const response = await api.get('/trials/');
    return response.data;
  },

  getById: async (id: number): Promise<Trial> => {
    const response = await api.get(`/trials/${id}`);
    return response.data;
  },

  create: async (trial: TrialCreate): Promise<Trial> => {
    const response = await api.post('/trials/', trial);
    return response.data;
  },

  evaluatePatient: async (trialId: number, patientId: number): Promise<any> => {
    const response = await api.post(`/trials/${trialId}/evaluate/${patientId}`);
    return response.data;
  },

  getEligiblePatients: async (trialId: number): Promise<any> => {
    const response = await api.get(`/trials/${trialId}/eligible-patients`);
    return response.data;
  },
};

export const diseaseDataService = {
  createDiabetesData: async (data: any): Promise<any> => {
    const response = await api.post('/disease-data/diabetes/', data);
    return response.data;
  },

  getDiabetesData: async (patientId: number): Promise<any> => {
    const response = await api.get(`/disease-data/diabetes/${patientId}`);
    return response.data;
  },

  createHypertensionData: async (data: any): Promise<any> => {
    const response = await api.post('/disease-data/hypertension/', data);
    return response.data;
  },

  getHypertensionData: async (patientId: number): Promise<any> => {
    const response = await api.get(`/disease-data/hypertension/${patientId}`);
    return response.data;
  },

  createCOPDData: async (data: any): Promise<any> => {
    const response = await api.post('/disease-data/copd/', data);
    return response.data;
  },

  getCOPDData: async (patientId: number): Promise<any> => {
    const response = await api.get(`/disease-data/copd/${patientId}`);
    return response.data;
  },

  createAsthmaData: async (data: any): Promise<any> => {
    const response = await api.post('/disease-data/asthma/', data);
    return response.data;
  },

  getAsthmaData: async (patientId: number): Promise<any> => {
    const response = await api.get(`/disease-data/asthma/${patientId}`);
    return response.data;
  },

  createRAData: async (data: any): Promise<any> => {
    const response = await api.post('/disease-data/ra/', data);
    return response.data;
  },

  getRAData: async (patientId: number): Promise<any> => {
    const response = await api.get(`/disease-data/ra/${patientId}`);
    return response.data;
  },
};
