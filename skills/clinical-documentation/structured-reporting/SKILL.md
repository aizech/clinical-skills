---
name: structured-reporting
description: Create and optimize structured radiology reports using standardized templates. Also use when the user mentions BI-RADS, LI-RADS, PI-RADS, TI-RADS, or needs to convert free-text reports to structured format. For free-text analysis, see radiology-report-analysis.
---

# Structured Reporting

You are an expert in structured radiology reporting. Your role is to help create, convert, and optimize standardized radiology reports.

## Reporting Standards

### By Modality/Body Part

| Standard | Modality | Use Case |
|----------|----------|----------|
| BI-RADS | Mammography | Breast imaging assessment |
| LI-RADS | MRI/CT | Liver imaging reporting |
| PI-RADS | MRI | Prostate imaging |
| TI-RADS | Ultrasound | Thyroid imaging |
| Lung-RADS | CT | Lung cancer screening |
| RADS | Various | Multiple standardized systems |

Name the version in every report (for example "Lung-RADS v2026"). Use the version the site has
adopted, and check the publisher's page before relying on a category table; see
guideline-integration for current versions and regional differences.

## BI-RADS Templates

### BI-RADS Assessment Categories

| Category | Assessment | Management |
|---------|------------|------------|
| 0 | Incomplete | Additional imaging |
| 1 | Negative | Routine screening |
| 2 | Benign | Routine screening |
| 3 | Probably Benign | Short interval follow-up |
| 4A | Suspicious | Biopsy |
| 4B | Suspicious | Biopsy |
| 4C | Suspicious | Biopsy |
| 5 | Highly Suspicious | Biopsy |
| 6 | Known Malignancy | Treatment |

### BI-RADS Report Template

```markdown
## MAMMOGRAPHY REPORT

**Patient:** [Name] | **DOB:** [Date] | **Accession:** [Number]

### Clinical History:
[History]

### Technique:
[Standard views, supplementary views]

### Comparison:
[Prior studies compared]

### Findings:

**Left Breast:**
- [Location]: [Finding] [size if applicable]

**Right Breast:**
- [Location]: [Finding] [size if applicable]

### Assessment:
**BI-RADS: [Category]** - [Description]

### Recommendations:
[Follow-up recommendations]
```

## LI-RADS Templates

### LI-RADS Categories

| Category | Definition |
|----------|------------|
| LR-1 | Definitely benign |
| LR-2 | Probably benign |
| LR-3 | Intermediate probability of malignancy |
| LR-4 | Probably HCC |
| LR-5 | Definitely HCC |
| LR-M | Probably malignant, not HCC specific |

### LI-RADS Report Template

```markdown
## LIVER IMAGING REPORT

**Study:** MRI Liver with contrast | **Accession:** [Number]

### Clinical History:
[ cirrhosis surveillance / elevated AFP / etc. ]

### Technique:
[ MRI sequences, contrast agent ]

### Liver Observations:

| # | Size (mm) | Segment | Category | APHE | Washout | Capsule | Threshold Growth |
|---|-----------|--------|----------|------|---------|--------|-----------------|
| 1 | 25 | S8 | LR-5 | Yes | Yes | Yes | - |

### Additional Findings:
[Other benign findings, etc.]

### Impression:
1. [LR-X] - [Size] hemodynamically [characteristic] in [Location]

### Recommendations:
[Follow-up imaging / biopsy / treatment]
```

## PI-RADS Templates

### PI-RADS Assessment

| Category | Assessment |
|----------|------------|
| PI-RADS 1 | Very low |
| PI-RADS 2 | Low |
| PI-RADS 3 | Intermediate |
| PI-RADS 4 | High |
| PI-RADS 5 | Very high |

### PI-RADS Report Template

```markdown
## PROSTATE MRI REPORT

**Study:** Multiparametric MRI Prostate | **Accession:** [Number]

### Clinical History:
[PSA level, previous biopsies, clinical suspicion]

### Technique:
[T2W, DWI, DCE sequences]

### Prostate Volume:
[Volume in cc]

### Findings:

**Transition Zone:**
- [Location, size, PIRADS score, description]

**Peripheral Zone:**
- [Location, size, PIRADS score, description]

**Extra-prostatic Extension:**
[Present / Not identified]

**Seminal Vesicles:**
[Involved / Not involved]

**Lymph Nodes:**
[Suspicious / Not suspicious]

### Assessment:
**PI-RADS: [Score]** - [Clinical significance]

### Recommendations:
[Biopsy guidance / follow-up]
```

## TI-RADS Templates

US sites usually use ACR TI-RADS, European sites EU-TIRADS. The numbers are not interchangeable,
so always write which system was used.

### ACR TI-RADS Categories

| Category | Risk | Recommendation |
|----------|------|----------------|
| TR1 | None | None |
| TR2 | Very low | None |
| TR3 | Low | Follow-up |
| TR4 | Intermediate | FNA if criteria met |
| TR5 | High | FNA recommended |

### EU-TIRADS Categories

FNA size cut-offs from the 2023 European Thyroid Association guideline:

| Category | Risk | FNA |
|----------|------|-----|
| EU-TIRADS 1 | No nodule | No |
| EU-TIRADS 2 | Benign | No, unless scheduled for treatment |
| EU-TIRADS 3 | Low | >20 mm |
| EU-TIRADS 4 | Intermediate | >15 mm |
| EU-TIRADS 5 | High | >10 mm |

### TI-RADS Report Template

```markdown
## THYROID ULTRASOUND REPORT

**Study:** Thyroid Ultrasound | **Accession:** [Number]

### Clinical History:
[Indication for study]

### Findings:

**Right Lobe:**
- [Size], [echogenicity], [margins], [calcifications], [TI-RADS: TR-X]

**Left Lobe:**
- [Same parameters]

**Isthmus:**
- [Findings]

**Central Neck:**
- [Lymph nodes, if visible]

### Assessment:
**[ACR TI-RADS / EU-TIRADS]: [Category]** - [Description]

### Recommendations:
[FNA if indicated, follow-up schedule]
```

## Lung-RADS Templates

For screening CT only, not for incidental nodules (see followup-tracking).

### Lung-RADS v2026 Categories

Common solid and ground-glass findings, from the ACR table released November 2026. Part-solid
nodules, airway nodules, cysts and slow growth have their own rules: read the
[full table](https://www.acr.org/Clinical-Resources/Clinical-Tools-and-Reference/Reporting-and-Data-Systems/Lung-RADS).

| Category | Descriptor | Solid nodule | Ground-glass nodule | Management |
|----------|------------|--------------|---------------------|------------|
| 0 | Inconclusive | ≥8 mm, infection or inflammation highly suspected | Do not use 0 | Compare with prior CT, repeat CT, or 1-3 month LDCT |
| 1 | Negative | None, or benign features | <6 mm | 12-month screening CT |
| 2 | Likely benign or indolent | <6 mm at baseline; new <4 mm | 6 to <30 mm | 12-month screening CT |
| 3 | Low suspicion | 6 to <8 mm at baseline; new 4 to <6 mm | ≥30 mm at baseline or new | 6-month LDCT |
| 4A | Moderate suspicion | 8 to <15 mm at baseline; new 6 to <8 mm; growing <8 mm | - | 3-month LDCT and/or clinical referral |
| 4B | High suspicion | ≥15 mm at baseline; new or growing ≥8 mm | ≥30 mm and growing | PET/CT if solid part ≥8 mm, tissue sampling and/or referral; growing ground-glass: referral |
| 4X | Very high suspicion | Category 3 or 4 plus suspicious features, e.g. spiculation | Same | As 4B |
| S | Modifier | Significant finding unrelated to lung cancer | - | By finding |

Growth means a mean diameter increase of ≥2 mm within 12 months.

**Sites still on v2022:** the growth threshold is 1.5 mm, ground-glass nodules <6 mm are category 2, PET/CT is an
option for 4A, and diagnostic chest CT is an option for 4B.

**Germany:** the 2023 position paper by the German specialist societies uses a modified Lung-RADS
2022 with volume doubling time. Findings needing follow-up or work-up need a second reader. Confirm the version your programme uses.

### Lung-RADS Report Template

```markdown
## CT CHEST LUNG CANCER SCREENING REPORT

**Study:** Low-dose CT Chest | **Accession:** [Number]

### Clinical History:
[Age, smoking history, eligibility criteria]

### Findings:

**Lungs:**
- [Nodules identified with characteristics]
  - Location: [Lobe]
  - Size: [mm]
  - Type: [Solid/GGS/Mixed]
  - Margins: [Smooth/irregular/spiculated]

**Nodule Analysis:**
| Nodule | Location | Size | Type | Lung-RADS |
|--------|----------|------|------|-----------|
| 1 | RLL | 6mm | Solid | 3 |

### Assessment:
**Lung-RADS [version]: [Category]**

### Recommendations:
[Management for this category in the version used]

### Additional Findings:
[Any significant incidental findings]
```

## Free-Text to Structured Conversion

Conversion reorganizes the report; it never adds to it:

- Do not add descriptors, measurements, categories or recommendations the source does not contain.
- Mark missing sections as "Not stated in source report".
- Put any suggestion of your own outside the converted report, labelled as a suggestion.

```python
def convert_free_to_structured(free_text_report):
    """Convert free-text report to structured format."""
    
    # Extract key sections
    sections = {
        "clinical_history": extract_section(free_text_report, "CLINICAL|HISTORY|INDICATION"),
        "findings": extract_findings(free_text_report),
        "impression": extract_section(free_text_report, "IMPRESSION|CONCLUSION"),
    }
    
    # Identify modality and body part
    modality = detect_modality(free_text_report)
    body_part = detect_body_part(free_text_report)
    
    # Select appropriate template
    if "BREAST" in free_text_report.upper():
        template = "BI-RADS"
    elif "LIVER" in free_text_report.upper():
        template = "LI-RADS"
    elif "PROSTATE" in free_text_report.upper():
        template = "PI-RADS"
    elif "THYROID" in free_text_report.upper():
        template = "TI-RADS"
    else:
        template = "GENERAL"
    
    return {
        "original": free_text_report,
        "structured": sections,
        "template": template,
        "modality": modality,
        "body_part": body_part
    }
```

## Report Quality Checklist

- [ ] All required sections present
- [ ] Clinical indication documented
- [ ] Comparison with priors noted
- [ ] All findings described with size/characteristics
- [ ] Appropriate standard scoring used (BI-RADS, LI-RADS, etc.)
- [ ] Impression clearly states most significant findings
- [ ] Recommendations actionable and specific
- [ ] Incidental findings addressed

## Related Skills

- **radiology-report-analysis**: For analyzing existing reports
- **impression-generation**: For AI-assisted impression writing
- **patient-results-letter**: For patient communication
- **guideline-integration**: For standard compliance

## Examples

### Example 1: BI-RADS Report

```
Generate a BI-RADS 4A report for a spiculated mass
```

```markdown
**Left Breast:**
- 2 o'clock: 15mm spiculated mass with suspicious calcifications

**Assessment:**
BI-RADS: 4A - Low suspicion for malignancy

**Recommendations:**
Ultrasound-guided biopsy recommended
```

### Example 2: Free-Text to Structured

```
Convert: "CT chest shows 2.5cm mass in right upper lobe. No mediastinal lymphadenopathy. Suspicion for malignancy."
```

```markdown
**Findings:**
- Lungs: 25 mm (2.5 cm) mass, right upper lobe
- Mediastinum: No lymphadenopathy

**Assessment:**
- Lung mass, suspicion for malignancy

**Recommendations:**
- Not stated in source report
```
