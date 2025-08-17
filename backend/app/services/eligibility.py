from typing import Dict, Any, Optional
from datetime import datetime
from ..models import Patient, DiabetesData, HypertensionData, COPDData, AsthmaData, RAData, PsoriasisData, BreastCancerData, ProstateCancerData, AlzheimersData, MDDData
from ..schemas import Patient as PatientSchema

class EligibilityService:
    """Service for evaluating patient eligibility for clinical trials"""
    
    @staticmethod
    def evaluate_diabetes_eligibility(patient: PatientSchema, diabetes_data: Any) -> Dict[str, Any]:
        """Evaluate Type 2 Diabetes eligibility criteria"""
        eligible = True
        reasons = []
        
        # Check HbA1c criteria (7.0% to 10.0%)
        if diabetes_data.hba1c_percent is not None:
            if diabetes_data.hba1c_percent < 7.0:
                eligible = False
                reasons.append("HbA1c below threshold (too well-controlled)")
            elif diabetes_data.hba1c_percent > 10.0:
                eligible = False
                reasons.append("HbA1c above safe limit")
        else:
            eligible = False
            reasons.append("HbA1c data required")
        
        # Check BMI limit (< 45 kg/m²)
        if diabetes_data.bmi is not None and diabetes_data.bmi >= 45:
            eligible = False
            reasons.append("BMI above allowed maximum")
        
        # Check severe hypoglycemia history
        if diabetes_data.has_severe_hypo:
            eligible = False
            reasons.append("History of severe hypoglycemia")
        
        # Check diabetes duration (>= 6 months)
        if diabetes_data.diabetes_duration_y is not None and diabetes_data.diabetes_duration_y < 0.5:
            eligible = False
            reasons.append("Diabetes duration too short")
        
        return {
            "eligible": eligible,
            "reasons": "; ".join(reasons) if reasons else "Meets all T2DM criteria",
            "disease": "Type 2 Diabetes"
        }
    
    @staticmethod
    def evaluate_hypertension_eligibility(patient: PatientSchema, htn_data: Any) -> Dict[str, Any]:
        """Evaluate Hypertension eligibility criteria"""
        eligible = True
        reasons = []
        
        # Check BP range (SBP 140-180, DBP 90-110)
        if htn_data.sbp_mmHg is not None:
            if htn_data.sbp_mmHg < 140:
                eligible = False
                reasons.append("Blood pressure below inclusion threshold")
            elif htn_data.sbp_mmHg > 180:
                eligible = False
                reasons.append("Blood pressure above safe limits")
        
        if htn_data.dbp_mmHg is not None:
            if htn_data.dbp_mmHg < 90:
                eligible = False
                reasons.append("Diastolic BP below threshold")
            elif htn_data.dbp_mmHg > 110:
                eligible = False
                reasons.append("Diastolic BP above safe limits")
        
        # Check medication count (1-3 for non-resistant HTN trials)
        if htn_data.meds_count is not None and htn_data.meds_count > 3:
            eligible = False
            reasons.append("Requires >3 BP meds (resistant HTN)")
        
        return {
            "eligible": eligible,
            "reasons": "; ".join(reasons) if reasons else "Meets hypertension criteria",
            "disease": "Hypertension"
        }
    
    @staticmethod
    def evaluate_copd_eligibility(patient: PatientSchema, copd_data: Any) -> Dict[str, Any]:
        """Evaluate COPD eligibility criteria"""
        eligible = True
        reasons = []
        
        # Check FEV1/FVC ratio (< 0.70)
        if copd_data.fev1_fvc_ratio is not None:
            if copd_data.fev1_fvc_ratio >= 0.70:
                eligible = False
                reasons.append("Does not meet COPD diagnostic ratio (FEV1/FVC >= 0.7)")
        
        # Check FEV1 % predicted (30-80%)
        if copd_data.fev1_post_percent is not None:
            if copd_data.fev1_post_percent < 30 or copd_data.fev1_post_percent > 80:
                eligible = False
                reasons.append("FEV1% outside allowed severity range")
        
        # Check smoking history (>= 10 pack-years)
        if copd_data.pack_years is not None and copd_data.pack_years < 10:
            eligible = False
            reasons.append("Insufficient smoking history")
        
        # Check oxygen therapy (exclude if on LTOT)
        if copd_data.on_oxygen:
            eligible = False
            reasons.append("On long-term oxygen therapy (too severe)")
        
        # Check asthma overlap
        if copd_data.asthma_overlap:
            eligible = False
            reasons.append("Asthma-COPD overlap present")
        
        return {
            "eligible": eligible,
            "reasons": "; ".join(reasons) if reasons else "Meets COPD criteria",
            "disease": "COPD"
        }
    
    @staticmethod
    def evaluate_asthma_eligibility(patient: PatientSchema, asthma_data: Any) -> Dict[str, Any]:
        """Evaluate Asthma eligibility criteria"""
        eligible = True
        reasons = []
        
        # Check reversibility (>= 12%)
        if asthma_data.reversibility_percent is not None:
            if asthma_data.reversibility_percent < 12:
                eligible = False
                reasons.append("Asthma reversibility not demonstrated")
        
        # Check FEV1 % predicted (50-85%)
        if asthma_data.fev1_percent_pred is not None:
            if asthma_data.fev1_percent_pred < 50:
                eligible = False
                reasons.append("Baseline FEV1 too low (safety risk)")
            elif asthma_data.fev1_percent_pred > 85:
                eligible = False
                reasons.append("Baseline FEV1 too high (near normal)")
        
        # Check GINA step (>= 3 for moderate-severe)
        if asthma_data.gina_step is not None and asthma_data.gina_step < 3:
            eligible = False
            reasons.append("Not on sufficient controller therapy")
        
        # Check ACT score (< 20 for uncontrolled)
        if asthma_data.act_score is not None and asthma_data.act_score >= 20:
            eligible = False
            reasons.append("Asthma is well-controlled (does not qualify)")
        
        # Check smoking status
        if asthma_data.smoker:
            eligible = False
            reasons.append("Current smoker (excluded)")
        
        return {
            "eligible": eligible,
            "reasons": "; ".join(reasons) if reasons else "Meets asthma criteria",
            "disease": "Asthma"
        }
    
    @staticmethod
    def evaluate_ra_eligibility(patient: PatientSchema, ra_data: Any) -> Dict[str, Any]:
        """Evaluate Rheumatoid Arthritis eligibility criteria"""
        eligible = True
        reasons = []
        
        # Check ACR/EULAR score (>= 6)
        if ra_data.acr_eular_score is not None and ra_data.acr_eular_score < 6:
            eligible = False
            reasons.append("Does not meet RA classification criteria")
        
        # Check active joints (>= 4 swollen and tender)
        if ra_data.swollen_joint_count is not None and ra_data.swollen_joint_count < 4:
            eligible = False
            reasons.append("Insufficient active joints (disease not active enough)")
        
        if ra_data.tender_joint_count is not None and ra_data.tender_joint_count < 4:
            eligible = False
            reasons.append("Insufficient tender joints (disease not active enough)")
        
        # Check CRP elevation (> 10 mg/L as example ULN)
        if ra_data.crp_mg_L is not None and ra_data.crp_mg_L <= 10:
            eligible = False
            reasons.append("CRP not elevated (low disease activity)")
        
        # Check DAS28 score (>= 3.2 for moderate activity)
        if ra_data.das28_crp is not None and ra_data.das28_crp < 3.2:
            eligible = False
            reasons.append("DAS28 indicates low disease activity")
        
        return {
            "eligible": eligible,
            "reasons": "; ".join(reasons) if reasons else "Meets RA eligibility criteria",
            "disease": "Rheumatoid Arthritis"
        }
    
    @classmethod
    def evaluate_patient_eligibility(cls, patient: PatientSchema, disease_data: Dict[str, Any]) -> Dict[str, Any]:
        """Main method to evaluate patient eligibility based on disease"""
        
        # General exclusions (pregnancy for females of childbearing potential)
        if patient.sex == "F":
            # Calculate age
            age = (datetime.now().date() - patient.date_of_birth).days // 365
            if 18 <= age <= 50:  # Childbearing potential
                # Would need pregnancy test data - simplified for demo
                pass
        
        # Route to disease-specific evaluation
        results = []
        
        if "diabetes" in disease_data:
            results.append(cls.evaluate_diabetes_eligibility(patient, disease_data["diabetes"]))
        
        if "hypertension" in disease_data:
            results.append(cls.evaluate_hypertension_eligibility(patient, disease_data["hypertension"]))
        
        if "copd" in disease_data:
            results.append(cls.evaluate_copd_eligibility(patient, disease_data["copd"]))
        
        if "asthma" in disease_data:
            results.append(cls.evaluate_asthma_eligibility(patient, disease_data["asthma"]))
        
        if "ra" in disease_data:
            results.append(cls.evaluate_ra_eligibility(patient, disease_data["ra"]))
        
        return results
