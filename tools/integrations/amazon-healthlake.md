# Amazon HealthLake Integration

AWS HIPAA-eligible healthcare data analytics.

## Connection

```yaml
region: us-east-1
datastore_id: ${HEALTHLAKE_DATASTORE_ID}
role_arn: arn:aws:iam::123456789:role/HealthLakeRole
```

## Authentication

```bash
# AWS credentials
export AWS_ACCESS_KEY_ID=...
export AWS_SECRET_ACCESS_KEY=...
export AWS_DEFAULT_REGION=us-east-1
```

## Key Operations

The AWS CLI and SDKs manage data stores only. FHIR resources use the REST endpoint, signed with SigV4.

```bash
BASE="https://healthlake.$AWS_DEFAULT_REGION.amazonaws.com/datastore/$HEALTHLAKE_DATASTORE_ID/r4"

# Data store status
aws healthlake describe-fhir-datastore --datastore-id "$HEALTHLAKE_DATASTORE_ID"

# Create an ImagingStudy
curl -X POST "$BASE/ImagingStudy" \
  --aws-sigv4 "aws:amz:$AWS_DEFAULT_REGION:healthlake" \
  --user "$AWS_ACCESS_KEY_ID:$AWS_SECRET_ACCESS_KEY" \
  --header "x-amz-security-token: $AWS_SESSION_TOKEN" \
  --header "Content-Type: application/json" \
  --data @imaging-study.json

# Search with POST, so patient identifiers stay out of the URL
curl -X POST "$BASE/ImagingStudy/_search" \
  --aws-sigv4 "aws:amz:$AWS_DEFAULT_REGION:healthlake" \
  --user "$AWS_ACCESS_KEY_ID:$AWS_SECRET_ACCESS_KEY" \
  --header "x-amz-security-token: $AWS_SESSION_TOKEN" \
  --header "Content-Type: application/x-www-form-urlencoded" \
  --data "subject=Patient/$PATIENT_ID"
```

### Analytics with Athena
```bash
# Query imaging data
aws athena start-query-execution \
  --query-string "SELECT * FROM healthlake_imaging WHERE modality = 'CT'" \
  --result-configuration "{\"outputLocation\": \"s3://bucket/results/\"}"
```

## S3 for DICOM Storage
```bash
# List DICOM files
aws s3 ls s3://radiology-dicom-bucket/studies/

# Upload DICOM
aws s3 cp image.dcm s3://radiology-dicom-bucket/incoming/
```

## SageMaker for ML
```bash
# Deploy inference endpoint
aws sagemaker create-endpoint \
  --endpoint-name radiology-ai \
  --production-variants file://variants.json
```

## Compliance

HIPAA eligible, which still requires a business associate agreement with AWS. Check current attestations
in AWS Artifact. For Germany and the EU, see Privacy in the llm-radiology-use skill.

## Rate Limits

Varies by AWS service. Standard AWS limits apply.

## Tool Registration

```json
{
  "name": "amazon_healthlake",
  "description": "AWS FHIR data store for healthcare data",
  "category": "ai_platform",
  "endpoints": ["fhir", "s3_storage", "athena", "sagemaker"]
}
```
