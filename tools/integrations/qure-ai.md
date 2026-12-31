# Qure.ai Integration

AI analysis of chest X-rays (qXR), head CT (qER) and lung CT (qCT).

## How It Connects

PACS or modality sends studies through DICOM to the Qure Gateway. The gateway sends them to the Qure
cloud over HTTPS (port 443). Results return to the PACS as secondary captures, or appear in the Qure app.

Because studies leave the site, confirm contract, hosting region and approval first.

## What to Prepare

- A machine for the gateway, with DICOM access to the PACS
- AE titles, host and port on both sides
- Router rules for the studies each product accepts
- Outbound HTTPS to the Qure cloud

## Clearance

Clearance differs by product, version and country. Check the vendor's current list and the indication
for use before relying on a finding.

## References

- [Gateway manual](https://documentation.qure.ai/users-manual/gateway-user-manual)
- [Regulatory and privacy](https://www.qure.ai/us/regulatory-and-privacy)

Last checked: December 2026
