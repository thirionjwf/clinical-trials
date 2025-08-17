from sqlalchemy import Column, Integer, String, Boolean, DateTime, Float, Text, Date, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base

class DiabetesData(Base):
    __tablename__ = "diabetes_data"
    
    patient_id = Column(Integer, ForeignKey("patient.patient_id", ondelete="CASCADE"), primary_key=True)
    hba1c_percent = Column(Float)
    hba1c_date = Column(Date)
    diabetes_duration_y = Column(Integer)
    insulin_use = Column(Boolean)
    bmi = Column(Float)
    last_fpg_mg = Column(Float)
    last_fpg_date = Column(Date)
    has_severe_hypo = Column(Boolean)
    created_at = Column(DateTime, server_default=func.now())
    
    # Relationships
    patient = relationship("Patient", back_populates="diabetes_data")

class HypertensionData(Base):
    __tablename__ = "hypertension_data"
    
    patient_id = Column(Integer, ForeignKey("patient.patient_id", ondelete="CASCADE"), primary_key=True)
    sbp_mmHg = Column(Integer)
    dbp_mmHg = Column(Integer)
    hypertension_stage = Column(String(10))
    meds_count = Column(Integer)
    resistant = Column(Boolean)
    created_at = Column(DateTime, server_default=func.now())
    
    # Relationships
    patient = relationship("Patient", back_populates="hypertension_data")

class COPDData(Base):
    __tablename__ = "copd_data"
    
    patient_id = Column(Integer, ForeignKey("patient.patient_id", ondelete="CASCADE"), primary_key=True)
    fev1_post_percent = Column(Float)
    fev1_fvc_ratio = Column(Float)
    gold_stage = Column(Integer)
    pack_years = Column(Integer)
    exacerbations_last_year = Column(Integer)
    on_oxygen = Column(Boolean)
    asthma_overlap = Column(Boolean)
    created_at = Column(DateTime, server_default=func.now())
    
    # Relationships
    patient = relationship("Patient", back_populates="copd_data")

class AsthmaData(Base):
    __tablename__ = "asthma_data"
    
    patient_id = Column(Integer, ForeignKey("patient.patient_id", ondelete="CASCADE"), primary_key=True)
    reversibility_percent = Column(Float)
    reversibility_ml = Column(Integer)
    fev1_percent_pred = Column(Float)
    gina_step = Column(Integer)
    ics_dose_level = Column(String(20))
    biologic_therapy = Column(Boolean)
    exacerbations_last_year = Column(Integer)
    act_score = Column(Integer)
    smoker = Column(Boolean)
    created_at = Column(DateTime, server_default=func.now())
    
    # Relationships
    patient = relationship("Patient", back_populates="asthma_data")

class RAData(Base):
    __tablename__ = "ra_data"
    
    patient_id = Column(Integer, ForeignKey("patient.patient_id", ondelete="CASCADE"), primary_key=True)
    acr_eular_score = Column(Integer)
    rf_positive = Column(Boolean)
    acpa_positive = Column(Boolean)
    swollen_joint_count = Column(Integer)
    tender_joint_count = Column(Integer)
    crp_mg_L = Column(Float)
    esr_mmHr = Column(Integer)
    das28_crp = Column(Float)
    prior_dmards = Column(Integer)
    prior_biologics = Column(Integer)
    created_at = Column(DateTime, server_default=func.now())
    
    # Relationships
    patient = relationship("Patient", back_populates="ra_data")

class PsoriasisData(Base):
    __tablename__ = "psoriasis_data"
    
    patient_id = Column(Integer, ForeignKey("patient.patient_id", ondelete="CASCADE"), primary_key=True)
    bsa_percent = Column(Float)
    pasi_score = Column(Float)
    pga = Column(Integer)
    prior_systemics = Column(Integer)
    prior_biologics = Column(Integer)
    psoriatic_arthritis = Column(Boolean)
    created_at = Column(DateTime, server_default=func.now())
    
    # Relationships
    patient = relationship("Patient", back_populates="psoriasis_data")

class BreastCancerData(Base):
    __tablename__ = "breast_cancer_data"
    
    patient_id = Column(Integer, ForeignKey("patient.patient_id", ondelete="CASCADE"), primary_key=True)
    stage = Column(String(10))
    er_status = Column(Boolean)
    pr_status = Column(Boolean)
    her2_status = Column(String(20))
    brca_mutation = Column(Boolean)
    prior_regimens_metastatic = Column(Integer)
    prior_chemo_adjuvant = Column(Boolean)
    ecog_ps = Column(Integer)
    visceral_mets = Column(Boolean)
    brain_mets = Column(Boolean)
    created_at = Column(DateTime, server_default=func.now())
    
    # Relationships
    patient = relationship("Patient", back_populates="breast_cancer_data")

class ProstateCancerData(Base):
    __tablename__ = "prostate_cancer_data"
    
    patient_id = Column(Integer, ForeignKey("patient.patient_id", ondelete="CASCADE"), primary_key=True)
    disease_state = Column(String(20))
    testosterone_ngdL = Column(Float)
    psa_ngmL = Column(Float)
    psa_doubling_time_months = Column(Float)
    prior_novel_antiandrogen = Column(Boolean)
    prior_chemo = Column(Boolean)
    ecog_ps = Column(Integer)
    visceral_mets = Column(Boolean)
    created_at = Column(DateTime, server_default=func.now())
    
    # Relationships
    patient = relationship("Patient", back_populates="prostate_cancer_data")

class AlzheimersData(Base):
    __tablename__ = "alzheimers_data"
    
    patient_id = Column(Integer, ForeignKey("patient.patient_id", ondelete="CASCADE"), primary_key=True)
    mmse_score = Column(Integer)
    moca_score = Column(Integer)
    cdr_score = Column(Float)
    dementia_duration_years = Column(Float)
    amyloid_status = Column(Boolean)
    tau_status = Column(Boolean)
    on_cholinesterase = Column(Boolean)
    on_memantine = Column(Boolean)
    neuropsychiatric_symptoms = Column(Boolean)
    has_caregiver = Column(Boolean)
    created_at = Column(DateTime, server_default=func.now())
    
    # Relationships
    patient = relationship("Patient", back_populates="alzheimers_data")

class MDDData(Base):
    __tablename__ = "mdd_data"
    
    patient_id = Column(Integer, ForeignKey("patient.patient_id", ondelete="CASCADE"), primary_key=True)
    current_episode_weeks = Column(Integer)
    depression_scale = Column(String(20))
    depression_score = Column(Integer)
    failed_med_trials = Column(Integer)
    has_psychotic_features = Column(Boolean)
    anxiety_disorder = Column(Boolean)
    substance_abuse = Column(Boolean)
    suicide_risk = Column(Boolean)
    therapy_stable = Column(Boolean)
    created_at = Column(DateTime, server_default=func.now())
    
    # Relationships
    patient = relationship("Patient", back_populates="mdd_data")
