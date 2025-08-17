from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..core.database import get_db
from ..models import DiabetesData as DiabetesDataModel, HypertensionData as HypertensionDataModel, COPDData as COPDDataModel, AsthmaData as AsthmaDataModel, RAData as RADataModel
from ..schemas import DiabetesData, DiabetesDataCreate, HypertensionData, HypertensionDataCreate, COPDData, COPDDataCreate, AsthmaData, AsthmaDataCreate, RAData, RADataCreate

router = APIRouter()

# Diabetes endpoints
@router.post("/diabetes/", response_model=DiabetesData)
def create_diabetes_data(diabetes_data: DiabetesDataCreate, db: Session = Depends(get_db)):
    """Create diabetes-specific data for a patient"""
    db_data = DiabetesDataModel(**diabetes_data.dict())
    db.add(db_data)
    db.commit()
    db.refresh(db_data)
    return db_data

@router.get("/diabetes/{patient_id}", response_model=DiabetesData)
def get_diabetes_data(patient_id: int, db: Session = Depends(get_db)):
    """Get diabetes data for a patient"""
    data = db.query(DiabetesDataModel).filter(DiabetesDataModel.patient_id == patient_id).first()
    if data is None:
        raise HTTPException(status_code=404, detail="Diabetes data not found")
    return data

# Hypertension endpoints
@router.post("/hypertension/", response_model=HypertensionData)
def create_hypertension_data(htn_data: HypertensionDataCreate, db: Session = Depends(get_db)):
    """Create hypertension-specific data for a patient"""
    db_data = HypertensionDataModel(**htn_data.dict())
    db.add(db_data)
    db.commit()
    db.refresh(db_data)
    return db_data

@router.get("/hypertension/{patient_id}", response_model=HypertensionData)
def get_hypertension_data(patient_id: int, db: Session = Depends(get_db)):
    """Get hypertension data for a patient"""
    data = db.query(HypertensionDataModel).filter(HypertensionDataModel.patient_id == patient_id).first()
    if data is None:
        raise HTTPException(status_code=404, detail="Hypertension data not found")
    return data

# COPD endpoints
@router.post("/copd/", response_model=COPDData)
def create_copd_data(copd_data: COPDDataCreate, db: Session = Depends(get_db)):
    """Create COPD-specific data for a patient"""
    db_data = COPDDataModel(**copd_data.dict())
    db.add(db_data)
    db.commit()
    db.refresh(db_data)
    return db_data

@router.get("/copd/{patient_id}", response_model=COPDData)
def get_copd_data(patient_id: int, db: Session = Depends(get_db)):
    """Get COPD data for a patient"""
    data = db.query(COPDDataModel).filter(COPDDataModel.patient_id == patient_id).first()
    if data is None:
        raise HTTPException(status_code=404, detail="COPD data not found")
    return data

# Asthma endpoints
@router.post("/asthma/", response_model=AsthmaData)
def create_asthma_data(asthma_data: AsthmaDataCreate, db: Session = Depends(get_db)):
    """Create asthma-specific data for a patient"""
    db_data = AsthmaDataModel(**asthma_data.dict())
    db.add(db_data)
    db.commit()
    db.refresh(db_data)
    return db_data

@router.get("/asthma/{patient_id}", response_model=AsthmaData)
def get_asthma_data(patient_id: int, db: Session = Depends(get_db)):
    """Get asthma data for a patient"""
    data = db.query(AsthmaDataModel).filter(AsthmaDataModel.patient_id == patient_id).first()
    if data is None:
        raise HTTPException(status_code=404, detail="Asthma data not found")
    return data

# RA endpoints
@router.post("/ra/", response_model=RAData)
def create_ra_data(ra_data: RADataCreate, db: Session = Depends(get_db)):
    """Create RA-specific data for a patient"""
    db_data = RADataModel(**ra_data.dict())
    db.add(db_data)
    db.commit()
    db.refresh(db_data)
    return db_data

@router.get("/ra/{patient_id}", response_model=RAData)
def get_ra_data(patient_id: int, db: Session = Depends(get_db)):
    """Get RA data for a patient"""
    data = db.query(RADataModel).filter(RADataModel.patient_id == patient_id).first()
    if data is None:
        raise HTTPException(status_code=404, detail="RA data not found")
    return data
