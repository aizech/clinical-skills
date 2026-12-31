# Aidoc Integration

Clinical AI platform (aiOS) for triage of acute findings. It also hosts third-party algorithms.

## How It Connects

Aidoc does not publish a developer REST API. It is set up together with the vendor and connects to
PACS, worklist and EHR through DICOM, HL7 and FHIR.

## What to Prepare

- PACS and router: AE title, host, port, TLS
- Study selection: modality, body part, series rules per algorithm
- Result destination: PACS, worklist or the Aidoc application
- Data protection: contract, hosting region, approval
- Contacts for PACS, network and radiology

## Ask the Vendor For

- DICOM conformance statement and HL7 specification
- Clearance (FDA, CE) and indication for use of each algorithm
- Acceptance criteria for series, slice thickness and contrast
- Behavior on downtime

## References

- [Aidoc integrations](https://www.aidoc.com/platform/systems-integrations/)

Last checked: December 2026
