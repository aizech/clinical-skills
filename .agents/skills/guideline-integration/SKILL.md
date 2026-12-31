---
name: guideline-integration
description: Access and apply professional radiology society guidelines. Use when user mentions "ACR criteria", "appropriateness rating", "guideline for", "society recommendation", "BI-RADS update", "dose reference levels", or "protocol guidelines".
---

# Guideline Integration Skill

## Triggers

- "ACR criteria"
- "appropriateness rating"
- "guideline for"
- "society recommendation"
- "BI-RADS update"
- "dose reference levels"
- "protocol guidelines"

## Parameters

- `guideline_type` (required): Type of guideline needed
  - `appropriateness` - ACR Appropriateness Criteria
  - `reporting` - Structured reporting standards (BI-RADS, LI-RADS)
  - `dose` - Radiation dose guidelines
  - `protocol` - Imaging protocol recommendations
  - `screening` - Screening eligibility guidelines
- `clinical_scenario` (required): Brief description of clinical question
- `modality` (optional): Specific imaging modality
- `age_group` (optional): Adult, pediatric, geriatric
- `region` (optional): US, DE or EU. Default: `guideline_region` from radiology-context

## Currency and Region

1. Look up the publisher's page before stating a version, threshold or interval. Give the source,
   version and date checked. If you cannot check, say so.
2. Use the configured region. If none is set, ask, or give each region a separate, labelled answer.
3. Never mix criteria from different guidelines in one recommendation.

| Topic | US | Germany / Europe |
|-------|----|------------------|
| Appropriateness | ACR Appropriateness Criteria | Germany: SSK Orientierungshilfe; Europe: ESR iGuide |
| Screening | USPSTF | Germany: G-BA; Europe: ECIBC (breast) and national programmes |
| Breast reporting | BI-RADS v2025 | BI-RADS |
| Lung screening CT | Lung-RADS v2026 | Germany: modified Lung-RADS 2022 (2023 position paper) |
| Incidental lung nodule | Fleischner 2017 | Fleischner 2017; BTS at some sites |
| Thyroid nodule | ACR TI-RADS | EU-TIRADS (ETA 2023) |
| Contrast media | ACR Manual on Contrast Media | ESUR guidelines |
| Dose reference levels | ACR | Germany: BfS |

Versions last checked December 2026. For screening criteria see care-gap-closure.

## Major Guideline Sources

### ACR (American College of Radiology)
- Appropriateness Criteria (200+ scenarios)
- BI-RADS v2025 Manual (breast)
- LI-RADS (liver imaging)
- PI-RADS (prostate)
- TI-RADS (thyroid)
- Dose Reference Levels

### Society Guidelines
- RSNA (Radiological Society of North America)
- ESR (European Society of Radiology)
- ASNR (American Society of Neuroradiology)
- SPR (Society for Pediatric Radiology)
- SRU (Society of Radiologists in Ultrasound)

## Appropriateness Rating Scale

| Rating | Meaning |
|--------|---------|
| Usually Appropriate | 7-9 |
| May Be Appropriate | 4-6 |
| Usually Not Appropriate | 1-3 |

## Output Format

Returns structured JSON with:
- Guideline source and version
- Relevant rating or recommendation
- Clinical context
- Alternative considerations
- Evidence level (if available)

## Usage Examples

```
guideline_type: appropriateness
clinical_scenario: acute flank pain suspected kidney stone
modality: CT

guideline_type: reporting
clinical_scenario: liver imaging surveillance
```

## Integration

Links to:
- structured-reporting for template integration
- ai-detection-pipeline for protocol recommendations
- radiology-context for institution-specific protocols
