from pydantic import BaseModel, EmailStr, field_validator
from datetime import datetime, date
from typing import Optional, List
from enum import Enum

class SexEnum(str, Enum):
    MALE = "M"
    FEMALE = "F"
    UNKNOWN = "U"

class PatientBase(BaseModel):
    first_name: str
    last_name: str
    date_of_birth: date
    sex: SexEnum
    race_cd: Optional[str] = None
    ethnicity_cd: Optional[str] = None
    country: str
    state_region: Optional[str] = None
    city: Optional[str] = None
    postal_code: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    
    @field_validator('date_of_birth')
    @classmethod
    def validate_date_of_birth(cls, v: date) -> date:
        if v > date.today():
            raise ValueError('Date of birth cannot be in the future')
        return v

class PatientCreate(PatientBase):
    pass

class PatientUpdate(PatientBase):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    date_of_birth: Optional[date] = None
    sex: Optional[SexEnum] = None
    country: Optional[str] = None

class Patient(PatientBase):
    patient_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class ConsentBase(BaseModel):
    consent_date: date
    consent_version: str
    consent_given: bool

class ConsentCreate(ConsentBase):
    patient_id: int

class Consent(ConsentBase):
    consent_id: int
    patient_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class ClinicBase(BaseModel):
    name: str
    address_line: Optional[str] = None
    city: Optional[str] = None
    region: Optional[str] = None
    country: Optional[str] = None
    postal_code: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None

class ClinicCreate(ClinicBase):
    pass

class Clinic(ClinicBase):
    clinic_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class TrialBase(BaseModel):
    name: str
    condition_code: str
    phase: Optional[str] = None
    status: Optional[str] = None
    eligibility_summary: Optional[str] = None

class TrialCreate(TrialBase):
    pass

class Trial(TrialBase):
    trial_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class ConditionBase(BaseModel):
    condition_code: str
    condition_name: Optional[str] = None
    diagnosis_date: Optional[date] = None
    status: Optional[str] = None
    notes: Optional[str] = None

class ConditionCreate(ConditionBase):
    patient_id: int

class Condition(ConditionBase):
    condition_id: int
    patient_id: int

    class Config:
        from_attributes = True

class MedicationBase(BaseModel):
    drug_name: str
    rxnorm_code: Optional[str] = None
    indication: Optional[str] = None
    start_date: Optional[date] = None
    stop_date: Optional[date] = None
    ongoing: bool = True
    notes: Optional[str] = None

class MedicationCreate(MedicationBase):
    patient_id: int

class Medication(MedicationBase):
    medication_id: int
    patient_id: int

    class Config:
        from_attributes = True

class LabResultBase(BaseModel):
    test_loinc: str
    test_name: str
    result_value: str
    result_unit: Optional[str] = None
    result_date: date
    abnormal_flag: Optional[bool] = None
    notes: Optional[str] = None

class LabResultCreate(LabResultBase):
    patient_id: int

class LabResult(LabResultBase):
    lab_result_id: int
    patient_id: int

    class Config:
        from_attributes = True

class EligibilityAssessmentBase(BaseModel):
    is_eligible: bool
    reasons: Optional[str] = None

class EligibilityAssessmentCreate(EligibilityAssessmentBase):
    patient_id: int
    trial_id: int

class EligibilityAssessment(EligibilityAssessmentBase):
    assessment_id: int
    patient_id: int
    trial_id: int
    assessment_date: datetime

    class Config:
        from_attributes = True
