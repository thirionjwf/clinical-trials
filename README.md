# Clinical Trials Matching System

A comprehensive clinical trials patient-trial matching application built with React (TypeScript) frontend and FastAPI backend with SQLite database.

## Overview

This application implements a clinical trials matching system based on the detailed specification for South Africa. It includes:

- **Patient Registration & Management**: Complete patient demographics and medical history
- **Disease-Specific Data Collection**: Specialized forms for 10 major conditions
- **Eligibility Assessment**: Automated eligibility evaluation based on clinical criteria
- **Trial Matching**: Geographic and criteria-based trial matching
- **Data Compliance**: CDISC, HIPAA, and GCP compliant data handling

## Supported Conditions

1. Type 2 Diabetes Mellitus (T2DM)
2. Hypertension (Primary)
3. Chronic Obstructive Pulmonary Disease (COPD)
4. Asthma (Moderate-to-Severe)
5. Rheumatoid Arthritis (RA)
6. Psoriasis (Moderate-to-Severe Plaque)
7. Breast Cancer (Advanced/Specific Subtype)
8. Prostate Cancer (Advanced/Castration-Resistant)
9. Alzheimer's Disease (Mild-to-Moderate)
10. Major Depressive Disorder (Moderate-to-Severe)

## Architecture

### Backend (FastAPI)
- **Database**: SQLite with SQLAlchemy ORM
- **API**: RESTful endpoints with Pydantic validation
- **Services**: Eligibility evaluation algorithms
- **Models**: Patient, Trial, Disease-specific data models
- **Compliance**: Audit trails, data validation, controlled terminology

### Frontend (React + TypeScript)
- **UI Framework**: Material-UI (MUI)
- **Routing**: React Router
- **State Management**: React hooks
- **API Client**: Axios
- **Forms**: Dynamic forms for disease-specific data

## Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
```

3. Activate virtual environment:
```bash
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run the application:
```bash
python run.py
```

The API will be available at `http://localhost:8000`
API documentation at `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start development server:
```bash
npm start
```

The application will be available at `http://localhost:3000`

## Usage

### Patient Management
1. **Registration**: Add new patients with demographics and contact information
2. **Medical History**: Record conditions, medications, lab results
3. **Disease Data**: Complete disease-specific assessments
4. **Consent Management**: Track informed consent versions and status

### Trial Matching
1. **Eligibility Assessment**: Automated evaluation against trial criteria
2. **Geographic Matching**: Find nearest trial sites
3. **Results Review**: View eligibility reasons and trial recommendations

### Data Features
- **Audit Trail**: Complete change tracking per 21 CFR Part 11
- **Data Validation**: Real-time validation against clinical ranges
- **Export Compliance**: CDISC SDTM-ready data export

## API Endpoints

### Patients
- `POST /api/patients/` - Create patient
- `GET /api/patients/` - List patients
- `GET /api/patients/{id}` - Get patient details
- `PUT /api/patients/{id}` - Update patient
- `DELETE /api/patients/{id}` - Delete patient

### Trials
- `GET /api/trials/` - List trials
- `GET /api/trials/{id}` - Get trial details
- `GET /api/trials/condition/{code}` - Trials by condition

### Disease Data
- `POST /api/disease-data/diabetes/{patient_id}` - Add diabetes data
- `GET /api/disease-data/diabetes/{patient_id}` - Get diabetes data
- Similar endpoints for all 10 conditions

### Eligibility
- `POST /api/disease-data/eligibility/{patient_id}` - Evaluate eligibility

## Database Schema

The database implements the full specification schema including:

### Core Tables
- `patient` - Patient demographics and contact
- `consent` - Informed consent tracking
- `condition` - Medical diagnoses
- `medication` - Current and past medications
- `lab_result` - Laboratory test results
- `trial` - Clinical trial information
- `clinic` - Trial site locations
- `eligibility_assessment` - Matching results

### Disease-Specific Tables
- `diabetes_data` - T2DM specific fields
- `hypertension_data` - HTN specific fields
- `copd_data` - COPD specific fields
- (Similar tables for all 10 conditions)

### Audit & Compliance
- `audit_event` - Complete change tracking
- `site_assignment` - Trial-clinic relationships

## Compliance Features

### Data Standards
- **CDISC CDASH**: Collection forms alignment
- **CDISC SDTM**: Submission data model mapping
- **LOINC**: Laboratory test coding
- **SNOMED CT**: Diagnosis and condition coding
- **RxNorm**: Medication coding

### Regulatory Compliance
- **21 CFR Part 11**: Electronic signatures and audit trails
- **ICH GCP**: Good Clinical Practice data integrity
- **HIPAA**: PHI protection and access controls
- **GDPR**: Data minimization and privacy rights

### Quality Controls
- Field validation and range checking
- Controlled terminology enforcement
- Audit trail completeness
- Data traceability matrix

## Development

### Adding New Conditions
1. Create model in `backend/app/models/disease_specific.py`
2. Add schema in `backend/app/schemas/disease_specific.py`
3. Implement eligibility logic in `backend/app/services/eligibility.py`
4. Add API endpoints in `backend/app/api/disease_data.py`
5. Create React components in `frontend/src/components/`

### Testing
```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## Deployment

### Production Setup
1. Update database to PostgreSQL for production
2. Set environment variables for security
3. Enable HTTPS and proper CORS settings
4. Configure backup and monitoring

### Environment Variables
```bash
DATABASE_URL=sqlite:///./clinical_trials.db
SECRET_KEY=your-secret-key
CORS_ORIGINS=http://localhost:3000
```

## Support

For questions or issues:
1. Check the API documentation at `/docs`
2. Review the specification document
3. Contact the development team

## License

This project implements a clinical trials matching system based on international standards and regulatory requirements.
