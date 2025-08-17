export interface Patient {
  patient_id: number;
  first_name: string;
  last_name: string;
  date_of_birth: string;
  sex: 'M' | 'F' | 'U';
  race_cd?: string;
  ethnicity_cd?: string;
  country: string;
  state_region?: string;
  city?: string;
  postal_code?: string;
  phone?: string;
  email?: string;
  created_at: string;
  updated_at: string;
}

export interface PatientCreate {
  first_name: string;
  last_name: string;
  date_of_birth: string;
  sex: 'M' | 'F' | 'U';
  race_cd?: string;
  ethnicity_cd?: string;
  country: string;
  state_region?: string;
  city?: string;
  postal_code?: string;
  phone?: string;
  email?: string;
}

export interface Trial {
  trial_id: number;
  name: string;
  condition_code: string;
  phase?: string;
  status?: string;
  eligibility_summary?: string;
  created_at: string;
}

export interface TrialCreate {
  name: string;
  condition_code: string;
  phase?: string;
  status?: string;
  eligibility_summary?: string;
}

export interface EligibilityAssessment {
  assessment_id: number;
  patient_id: number;
  trial_id: number;
  assessment_date: string;
  is_eligible: boolean;
  reasons?: string;
}

export interface DiabetesData {
  patient_id: number;
  hba1c_percent?: number;
  hba1c_date?: string;
  diabetes_duration_y?: number;
  insulin_use?: boolean;
  bmi?: number;
  last_fpg_mg?: number;
  last_fpg_date?: string;
  has_severe_hypo?: boolean;
  created_at: string;
}

export interface HypertensionData {
  patient_id: number;
  sbp_mmHg?: number;
  dbp_mmHg?: number;
  hypertension_stage?: string;
  meds_count?: number;
  resistant?: boolean;
  created_at: string;
}

export interface COPDData {
  patient_id: number;
  fev1_post_percent?: number;
  fev1_fvc_ratio?: number;
  gold_stage?: number;
  pack_years?: number;
  exacerbations_last_year?: number;
  on_oxygen?: boolean;
  asthma_overlap?: boolean;
  created_at: string;
}

export interface AsthmaData {
  patient_id: number;
  reversibility_percent?: number;
  reversibility_ml?: number;
  fev1_percent_pred?: number;
  gina_step?: number;
  ics_dose_level?: string;
  biologic_therapy?: boolean;
  exacerbations_last_year?: number;
  act_score?: number;
  smoker?: boolean;
  created_at: string;
}

export interface RAData {
  patient_id: number;
  acr_eular_score?: number;
  rf_positive?: boolean;
  acpa_positive?: boolean;
  swollen_joint_count?: number;
  tender_joint_count?: number;
  crp_mg_L?: number;
  esr_mmHr?: number;
  das28_crp?: number;
  prior_dmards?: number;
  prior_biologics?: number;
  created_at: string;
}
