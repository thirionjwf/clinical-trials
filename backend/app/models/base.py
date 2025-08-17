from sqlalchemy import Column, Integer, String, Boolean, DateTime, Float, Text, Date, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base

class Patient(Base):
    __tablename__ = "patient"
    
    patient_id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    date_of_birth = Column(Date, nullable=False)
    sex = Column(String(1), nullable=False)
    race_cd = Column(String(50))
    ethnicity_cd = Column(String(50))
    country = Column(String(3), nullable=False)
    state_region = Column(String(100))
    city = Column(String(100))
    postal_code = Column(String(20))
    phone = Column(String(20))
    email = Column(String(255))
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # Relationships
    conditions = relationship("Condition", back_populates="patient")
    medications = relationship("Medication", back_populates="patient")
    lab_results = relationship("LabResult", back_populates="patient")
    adverse_events = relationship("AdverseEvent", back_populates="patient")
    procedures = relationship("Procedure", back_populates="patient")
    consents = relationship("Consent", back_populates="patient")
    eligibility_assessments = relationship("EligibilityAssessment", back_populates="patient")
    
    # Disease-specific data relationships
    diabetes_data = relationship("DiabetesData", back_populates="patient", uselist=False)
    hypertension_data = relationship("HypertensionData", back_populates="patient", uselist=False)
    copd_data = relationship("COPDData", back_populates="patient", uselist=False)
    asthma_data = relationship("AsthmaData", back_populates="patient", uselist=False)
    ra_data = relationship("RAData", back_populates="patient", uselist=False)
    psoriasis_data = relationship("PsoriasisData", back_populates="patient", uselist=False)
    breast_cancer_data = relationship("BreastCancerData", back_populates="patient", uselist=False)
    prostate_cancer_data = relationship("ProstateCancerData", back_populates="patient", uselist=False)
    alzheimers_data = relationship("AlzheimersData", back_populates="patient", uselist=False)
    mdd_data = relationship("MDDData", back_populates="patient", uselist=False)
    
    __table_args__ = (
        CheckConstraint("sex IN ('M', 'F', 'U')", name="chk_sex_valid"),
        CheckConstraint("date_of_birth <= date('now')", name="chk_dob_past"),
    )

class Consent(Base):
    __tablename__ = "consent"
    
    consent_id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patient.patient_id", ondelete="CASCADE"), nullable=False)
    consent_date = Column(Date, nullable=False)
    consent_version = Column(String(20), nullable=False)
    consent_given = Column(Boolean, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
    
    # Relationships
    patient = relationship("Patient", back_populates="consents")

class Clinic(Base):
    __tablename__ = "clinic"
    
    clinic_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    address_line = Column(String(255))
    city = Column(String(100))
    region = Column(String(100))
    country = Column(String(3))
    postal_code = Column(String(20))
    latitude = Column(Float)
    longitude = Column(Float)
    created_at = Column(DateTime, server_default=func.now())
    
    # Relationships
    site_assignments = relationship("SiteAssignment", back_populates="clinic")

class Trial(Base):
    __tablename__ = "trial"
    
    trial_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    condition_code = Column(String(50), nullable=False, index=True)
    phase = Column(String(10))
    status = Column(String(50))
    eligibility_summary = Column(Text)
    created_at = Column(DateTime, server_default=func.now())
    
    # Relationships
    site_assignments = relationship("SiteAssignment", back_populates="trial")
    eligibility_assessments = relationship("EligibilityAssessment", back_populates="trial")

class SiteAssignment(Base):
    __tablename__ = "site_assignment"
    
    trial_id = Column(Integer, ForeignKey("trial.trial_id", ondelete="CASCADE"), primary_key=True)
    clinic_id = Column(Integer, ForeignKey("clinic.clinic_id", ondelete="CASCADE"), primary_key=True)
    site_id = Column(String(50))
    
    # Relationships
    trial = relationship("Trial", back_populates="site_assignments")
    clinic = relationship("Clinic", back_populates="site_assignments")

class Condition(Base):
    __tablename__ = "condition"
    
    condition_id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patient.patient_id", ondelete="CASCADE"), nullable=False, index=True)
    condition_code = Column(String(50), nullable=False)
    condition_name = Column(String(255))
    diagnosis_date = Column(Date)
    status = Column(String(20))
    notes = Column(Text)
    
    # Relationships
    patient = relationship("Patient", back_populates="conditions")

class Medication(Base):
    __tablename__ = "medication"
    
    medication_id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patient.patient_id", ondelete="CASCADE"), nullable=False, index=True)
    drug_name = Column(String(255), nullable=False)
    rxnorm_code = Column(String(50))
    indication = Column(String(255))
    start_date = Column(Date)
    stop_date = Column(Date)
    ongoing = Column(Boolean, default=True)
    notes = Column(Text)
    
    # Relationships
    patient = relationship("Patient", back_populates="medications")
    
    __table_args__ = (
        CheckConstraint("start_date IS NULL OR stop_date IS NULL OR stop_date >= start_date", name="chk_med_dates"),
    )

class LabResult(Base):
    __tablename__ = "lab_result"
    
    lab_result_id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patient.patient_id", ondelete="CASCADE"), nullable=False, index=True)
    test_loinc = Column(String(20), nullable=False, index=True)
    test_name = Column(String(255), nullable=False)
    result_value = Column(String(50), nullable=False)
    result_unit = Column(String(50))
    result_date = Column(Date, nullable=False)
    abnormal_flag = Column(Boolean)
    notes = Column(Text)
    
    # Relationships
    patient = relationship("Patient", back_populates="lab_results")

class AdverseEvent(Base):
    __tablename__ = "adverse_event"
    
    ae_id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patient.patient_id", ondelete="CASCADE"), nullable=False, index=True)
    event_term = Column(String(255), nullable=False)
    event_code = Column(String(50))
    event_date = Column(Date)
    severity = Column(String(50))
    outcome = Column(String(50))
    notes = Column(Text)
    
    # Relationships
    patient = relationship("Patient", back_populates="adverse_events")

class Procedure(Base):
    __tablename__ = "procedure"
    
    procedure_id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patient.patient_id", ondelete="CASCADE"), nullable=False, index=True)
    procedure_code = Column(String(50))
    procedure_name = Column(String(255), nullable=False)
    procedure_date = Column(Date)
    notes = Column(Text)
    
    # Relationships
    patient = relationship("Patient", back_populates="procedures")

class EligibilityAssessment(Base):
    __tablename__ = "eligibility_assessment"
    
    assessment_id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patient.patient_id", ondelete="CASCADE"), nullable=False, index=True)
    trial_id = Column(Integer, ForeignKey("trial.trial_id", ondelete="CASCADE"), nullable=False, index=True)
    assessment_date = Column(DateTime, server_default=func.now())
    is_eligible = Column(Boolean, nullable=False)
    reasons = Column(Text)
    
    # Relationships
    patient = relationship("Patient", back_populates="eligibility_assessments")
    trial = relationship("Trial", back_populates="eligibility_assessments")

class AuditEvent(Base):
    __tablename__ = "audit_event"
    
    audit_id = Column(Integer, primary_key=True, index=True)
    event_ts = Column(DateTime, server_default=func.now())
    user_id = Column(String(100), nullable=False)
    table_name = Column(String(50), nullable=False, index=True)
    record_pk = Column(String(50), nullable=False)
    action = Column(String(10), nullable=False)
    changed_data = Column(Text)  # JSON string for SQLite compatibility
    reason = Column(String(255))
