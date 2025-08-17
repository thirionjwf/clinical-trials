from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Dict, Any
from ..core.database import get_db
from ..models import Trial as TrialModel, Patient as PatientModel, EligibilityAssessment as EligibilityAssessmentModel
from ..schemas import Trial, TrialCreate, EligibilityAssessment, EligibilityAssessmentCreate
from ..services import EligibilityService

router = APIRouter()

@router.post("/", response_model=Trial)
def create_trial(trial: TrialCreate, db: Session = Depends(get_db)):
    """Create a new clinical trial"""
    db_trial = TrialModel(**trial.dict())
    db.add(db_trial)
    db.commit()
    db.refresh(db_trial)
    return db_trial

@router.get("/", response_model=List[Trial])
def read_trials(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all trials with pagination"""
    trials = db.query(TrialModel).offset(skip).limit(limit).all()
    return trials

@router.get("/{trial_id}", response_model=Trial)
def read_trial(trial_id: int, db: Session = Depends(get_db)):
    """Get a specific trial by ID"""
    trial = db.query(TrialModel).filter(TrialModel.trial_id == trial_id).first()
    if trial is None:
        raise HTTPException(status_code=404, detail="Trial not found")
    return trial

@router.post("/{trial_id}/evaluate/{patient_id}")
def evaluate_patient_for_trial(trial_id: int, patient_id: int, db: Session = Depends(get_db)):
    """Evaluate if a patient is eligible for a specific trial"""
    
    # Get trial and patient
    trial = db.query(TrialModel).filter(TrialModel.trial_id == trial_id).first()
    if trial is None:
        raise HTTPException(status_code=404, detail="Trial not found")
    
    patient = db.query(PatientModel).filter(PatientModel.patient_id == patient_id).first()
    if patient is None:
        raise HTTPException(status_code=404, detail="Patient not found")
    
    # Get disease-specific data
    disease_data = {}
    
    # Map condition codes to disease data
    condition_mapping = {
        "E11": "diabetes",
        "I10": "hypertension", 
        "J44.1": "copd",
        "J45.5": "asthma",
        "M06.9": "ra"
    }
    
    if trial.condition_code in condition_mapping:
        disease_type = condition_mapping[trial.condition_code]
        
        # Get the appropriate disease data
        if disease_type == "diabetes" and patient.diabetes_data:
            disease_data["diabetes"] = patient.diabetes_data
        elif disease_type == "hypertension" and patient.hypertension_data:
            disease_data["hypertension"] = patient.hypertension_data
        elif disease_type == "copd" and patient.copd_data:
            disease_data["copd"] = patient.copd_data
        elif disease_type == "asthma" and patient.asthma_data:
            disease_data["asthma"] = patient.asthma_data
        elif disease_type == "ra" and patient.ra_data:
            disease_data["ra"] = patient.ra_data
    
    # Evaluate eligibility
    if disease_data:
        evaluation_results = EligibilityService.evaluate_patient_eligibility(patient, disease_data)
        if evaluation_results:
            result = evaluation_results[0]  # Take first result
            is_eligible = result["eligible"]
            reasons = result["reasons"]
        else:
            is_eligible = False
            reasons = "No disease data available for evaluation"
    else:
        is_eligible = False
        reasons = f"No {condition_mapping.get(trial.condition_code, 'disease')} data available"
    
    # Save assessment
    assessment = EligibilityAssessmentModel(
        patient_id=patient_id,
        trial_id=trial_id,
        is_eligible=is_eligible,
        reasons=reasons
    )
    db.add(assessment)
    db.commit()
    db.refresh(assessment)
    
    return {
        "assessment_id": assessment.assessment_id,
        "patient_id": patient_id,
        "trial_id": trial_id,
        "trial_name": trial.name,
        "is_eligible": is_eligible,
        "reasons": reasons,
        "assessment_date": assessment.assessment_date
    }

@router.get("/{trial_id}/eligible-patients")
def get_eligible_patients_for_trial(trial_id: int, db: Session = Depends(get_db)):
    """Get all patients eligible for a specific trial"""
    
    trial = db.query(TrialModel).filter(TrialModel.trial_id == trial_id).first()
    if trial is None:
        raise HTTPException(status_code=404, detail="Trial not found")
    
    eligible_assessments = db.query(EligibilityAssessmentModel).filter(
        EligibilityAssessmentModel.trial_id == trial_id,
        EligibilityAssessmentModel.is_eligible == True
    ).all()
    
    return {
        "trial_id": trial_id,
        "trial_name": trial.name,
        "eligible_patients": [
            {
                "patient_id": assessment.patient_id,
                "assessment_date": assessment.assessment_date,
                "reasons": assessment.reasons
            }
            for assessment in eligible_assessments
        ]
    }
