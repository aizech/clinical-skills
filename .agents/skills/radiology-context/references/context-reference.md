# Radiology Context Reference

## Radiology Context in Practice

### Common Configuration Scenarios

#### Academic Medical Center
```json
{
  "pacs": {
    "type": "dcm4chee",
    "url": "https://pacs.university-hospital.edu/dcm4chee-arc",
    "ae_title": "UNIVHOSP_PACS",
    "auth": { "type": "basic" }
  },
  "ehr": {
    "type": "epic",
    "url": "https://fhir.epic.com/interconnect-fhir-oauth"
  },
  "modalities": ["CT", "MRI", "X-ray", "US", "NM", "MG", "XA", "RF"],
  "ai_tools": {
    "enabled": ["aidoc"],
    "config": {}
  },
  "workflow": {
    "default_search_days": 90,
    "report_template": "structured"
  }
}
```

#### Community Hospital
```json
{
  "pacs": {
    "type": "orthanc",
    "url": "http://pacs.hospital.local:8042",
    "auth": { "type": "basic", "username": "admin" }
  },
  "ehr": {
    "type": "allscripts",
    "url": "https://allscripts.hospital.local"
  },
  "modalities": ["CT", "MRI", "X-ray", "US", "Mammography"],
  "ai_tools": { "enabled": [] },
  "workflow": {
    "default_search_days": 30,
    "report_template": "hybrid"
  }
}
```

#### Private Radiology Practice
```json
{
  "pacs": {
    "type": "orthanc",
    "url": "https://pacs.radpractice.com",
    "auth": { "type": "api_key", "api_key": "env:PACS_API_KEY" }
  },
  "modalities": ["CT", "MRI", "X-ray", "US", "Mammography", "DEXA"],
  "ai_tools": {
    "enabled": ["rad-ai", "qure"],
    "config": {}
  },
  "workflow": {
    "default_search_days": 60,
    "report_template": "structured"
  }
}
```

#### Research Institution
```json
{
  "pacs": {
    "type": "orthanc",
    "url": "http://research-pacs.lab.edu:8042",
    "auth": { "type": "basic" }
  },
  "modalities": ["CT", "MRI", "X-ray", "US", "PET"],
  "ai_tools": {
    "enabled": ["monai", "medgemma"],
    "config": {}
  },
  "workflow": {
    "default_search_days": 365,
    "report_template": "research"
  },
  "preferences": {
    "data_format": "dicom_anon",
    "storage_path": "/data/research_imaging"
  }
}
```

## PACS Configuration Details

### Orthanc
```json
{
  "type": "orthanc",
  "url": "http://localhost:8042",
  "endpoints": {
    "dicom": "/dicom-web",
    "patients": "/patients",
    "studies": "/studies",
    "series": "/series"
  }
}
```

### DCM4CHEE
```json
{
  "type": "dcm4chee",
  "url": "http://localhost:8080/dcm4chee-arc/aets/YOUR_AET",
  "ae_title": "YOUR_AET",
  "endpoints": {
    "qido": "/rs",
    "wado": "/wado",
    "stow": "/rs"
  }
}
```

### OHIF Viewer
```json
{
  "type": "ohif",
  "url": "https://viewer.ohif.org",
  "dataSource": "dicomweb",
  "config": {
    "servers": {
      "dicomWeb": ["https://pacs.example.com/dicomweb"]
    }
  }
}
```

## AI Tools

Aidoc, Qure.ai and Rad AI are connected with the vendor through DICOM, HL7 or a desktop client. Record
the DICOM node and the contact person, not an API key.

| Tool | Reference |
|------|-----------|
| Aidoc | https://www.aidoc.com/platform/systems-integrations/ |
| Qure.ai | https://documentation.qure.ai/ |
| Rad AI | https://www.radai.com/reporting |
| MedGemma | https://developers.google.com/health-ai-developer-foundations/medgemma |

## Troubleshooting

### Common Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| PACS unreachable | Wrong URL, firewall | Verify URL, check network |
| Auth failed | Wrong credentials | Re-enter, check env vars |
| No results | Wrong AE title | Check AE title config |
| Slow queries | Large dataset | Add date filters |

### Validation Commands

```bash
# Test Orthanc connection
curl http://localhost:8042/system

# Test DICOMweb
curl "http://localhost:8042/dicom-web/servers"

# Test authentication
curl -u user:pass http://localhost:8042/patients
```

## Environment Variables Template

Create `.env.example`:

```bash
# PACS
ORTHANC_PASSWORD=your_password
PACS_API_KEY=your_api_key

# EHR
EPIC_CLIENT_ID=your_client_id
EPIC_CLIENT_SECRET=your_secret

# Health AI services
HF_TOKEN=your_token
AZURE_LANGUAGE_ENDPOINT=your_endpoint
AZURE_LANGUAGE_KEY=your_key
AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret

# Webhooks
WEBHOOK_URL=https://hooks.example.com/radiology
```
