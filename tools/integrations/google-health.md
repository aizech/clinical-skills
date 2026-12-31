# Google Cloud Healthcare API Integration

Managed storage for DICOM, FHIR and HL7 v2 data. It stores and serves data; it does not interpret images.

## Connection

```yaml
project_id: ${GCP_PROJECT_ID}
location: us-central1
dataset_id: ${GCP_DATASET_ID}
credentials: ${GCP_SERVICE_ACCOUNT_KEY}
```

## Authentication

```bash
# Via gcloud
gcloud auth activate-service-account --key-file=key.json

# Or set environment
export GOOGLE_APPLICATION_CREDENTIALS=/path/to/key.json
```

## Healthcare API Endpoints

### DICOMweb Operations
```bash
# Store instance
POST https://healthcare.googleapis.com/v1/projects/{project}/locations/{location}/datasets/{dataset}/dicomStores/{store}/dicomWeb/studies

# QIDO-RS search
GET https://healthcare.googleapis.com/v1/.../dicomWeb/studies?PatientName=SMITH

# WADO-RS retrieve
GET https://healthcare.googleapis.com/v1/.../dicomWeb/studies/{uid}/metadata
```

### FHIR Resources
```bash
# Patient lookup
GET https://healthcare.googleapis.com/v1/.../fhirStores/{store}/fhir/Patient?identifier={mrn}

# ImagingStudy
GET https://healthcare.googleapis.com/v1/.../fhirStores/{store}/fhir/ImagingStudy?patient={patient_id}
```

## AI Models

For medical text and images, see [medgemma.md](medgemma.md).

## BigQuery Analytics
```bash
# Query imaging metrics
bq query --use_legacy_sql=false \
  "SELECT modality, COUNT(*) as count 
   FROM `{project}.radiology.studies` 
   GROUP BY modality"
```

## Rate Limits

Quotas depend on project and region; see the Google Cloud console.

## Tool Registration

```json
{
  "name": "google_health",
  "description": "Google Cloud Healthcare API for DICOM and FHIR data",
  "category": "health_data",
  "endpoints": ["dicomweb", "fhir", "bigquery"]
}
```
