from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional

# Disease-specific schemas

class DiabetesDataBase(BaseModel):
    hba1c_percent: Optional[float] = None
    hba1c_date: Optional[date] = None
    diabetes_duration_y: Optional[int] = None
    insulin_use: Optional[bool] = None
    bmi: Optional[float] = None
    last_fpg_mg: Optional[float] = None
    last_fpg_date: Optional[date] = None
    has_severe_hypo: Optional[bool] = None

class DiabetesDataCreate(DiabetesDataBase):
    patient_id: int

class DiabetesData(DiabetesDataBase):
    patient_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class HypertensionDataBase(BaseModel):
    sbp_mmHg: Optional[int] = None
    dbp_mmHg: Optional[int] = None
    hypertension_stage: Optional[str] = None
    meds_count: Optional[int] = None
    resistant: Optional[bool] = None

class HypertensionDataCreate(HypertensionDataBase):
    patient_id: int

class HypertensionData(HypertensionDataBase):
    patient_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class COPDDataBase(BaseModel):
    fev1_post_percent: Optional[float] = None
    fev1_fvc_ratio: Optional[float] = None
    gold_stage: Optional[int] = None
    pack_years: Optional[int] = None
    exacerbations_last_year: Optional[int] = None
    on_oxygen: Optional[bool] = None
    asthma_overlap: Optional[bool] = None

class COPDDataCreate(COPDDataBase):
    patient_id: int

class COPDData(COPDDataBase):
    patient_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class AsthmaDataBase(BaseModel):
    reversibility_percent: Optional[float] = None
    reversibility_ml: Optional[int] = None
    fev1_percent_pred: Optional[float] = None
    gina_step: Optional[int] = None
    ics_dose_level: Optional[str] = None
    biologic_therapy: Optional[bool] = None
    exacerbations_last_year: Optional[int] = None
    act_score: Optional[int] = None
    smoker: Optional[bool] = None

class AsthmaDataCreate(AsthmaDataBase):
    patient_id: int

class AsthmaData(AsthmaDataBase):
    patient_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class RADataBase(BaseModel):
    acr_eular_score: Optional[int] = None
    rf_positive: Optional[bool] = None
    acpa_positive: Optional[bool] = None
    swollen_joint_count: Optional[int] = None
    tender_joint_count: Optional[int] = None
    crp_mg_L: Optional[float] = None
    esr_mmHr: Optional[int] = None
    das28_crp: Optional[float] = None
    prior_dmards: Optional[int] = None
    prior_biologics: Optional[int] = None

class RADataCreate(RADataBase):
    patient_id: int

class RAData(RADataBase):
    patient_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class PsoriasisDataBase(BaseModel):
    bsa_percent: Optional[float] = None
    pasi_score: Optional[float] = None
    pga: Optional[int] = None
    prior_systemics: Optional[int] = None
    prior_biologics: Optional[int] = None
    psoriatic_arthritis: Optional[bool] = None

class PsoriasisDataCreate(PsoriasisDataBase):
    patient_id: int

class PsoriasisData(PsoriasisDataBase):
    patient_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class BreastCancerDataBase(BaseModel):
    stage: Optional[str] = None
    er_status: Optional[bool] = None
    pr_status: Optional[bool] = None
    her2_status: Optional[str] = None
    brca_mutation: Optional[bool] = None
    prior_regimens_metastatic: Optional[int] = None
    prior_chemo_adjuvant: Optional[bool] = None
    ecog_ps: Optional[int] = None
    visceral_mets: Optional[bool] = None
    brain_mets: Optional[bool] = None

class BreastCancerDataCreate(BreastCancerDataBase):
    patient_id: int

class BreastCancerData(BreastCancerDataBase):
    patient_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class ProstateCancerDataBase(BaseModel):
    disease_state: Optional[str] = None
    testosterone_ngdL: Optional[float] = None
    psa_ngmL: Optional[float] = None
    psa_doubling_time_months: Optional[float] = None
    prior_novel_antiandrogen: Optional[bool] = None
    prior_chemo: Optional[bool] = None
    ecog_ps: Optional[int] = None
    visceral_mets: Optional[bool] = None

class ProstateCancerDataCreate(ProstateCancerDataBase):
    patient_id: int

class ProstateCancerData(ProstateCancerDataBase):
    patient_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class AlzheimersDataBase(BaseModel):
    mmse_score: Optional[int] = None
    moca_score: Optional[int] = None
    cdr_score: Optional[float] = None
    dementia_duration_years: Optional[float] = None
    amyloid_status: Optional[bool] = None
    tau_status: Optional[bool] = None
    on_cholinesterase: Optional[bool] = None
    on_memantine: Optional[bool] = None
    neuropsychiatric_symptoms: Optional[bool] = None
    has_caregiver: Optional[bool] = None

class AlzheimersDataCreate(AlzheimersDataBase):
    patient_id: int

class AlzheimersData(AlzheimersDataBase):
    patient_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class MDDDataBase(BaseModel):
    current_episode_weeks: Optional[int] = None
    depression_scale: Optional[str] = None
    depression_score: Optional[int] = None
    failed_med_trials: Optional[int] = None
    has_psychotic_features: Optional[bool] = None
    anxiety_disorder: Optional[bool] = None
    substance_abuse: Optional[bool] = None
    suicide_risk: Optional[bool] = None
    therapy_stable: Optional[bool] = None

class MDDDataCreate(MDDDataBase):
    patient_id: int

class MDDData(MDDDataBase):
    patient_id: int
    created_at: datetime

    class Config:
        from_attributes = True
