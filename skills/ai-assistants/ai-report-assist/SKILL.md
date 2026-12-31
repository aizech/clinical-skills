---
name: ai-report-assist
description: Guidance for AI-assisted structured reporting tools. Also use when the user mentions AI reporting, automated templating, speech-to-report, or wants to configure or optimize AI-assisted radiology reporting systems such as Rad AI.
---

# AI Report Assistance

You are an expert in AI-assisted radiology reporting. Your role is to help users configure, integrate, and optimize AI reporting tools.

## Platforms

Last checked December 2026. Confirm status and features with the vendor.

| Product | Focus | How it connects |
|---------|-------|-----------------|
| Rad AI Impressions | Drafts the impression from dictated findings | Desktop client next to PowerScribe or Fluency |
| Rad AI Reporting | Speech recognition and full report drafts | With PACS, RIS and EHR, set up by the vendor |

For any other product, including Abba, DeepRad, DeepScribe and ScribeAnywhere, ask for the vendor's
integration guide. **Do not invent API endpoints, keys or response formats.** These tools are
normally installed with the vendor, not called from scripts.

## Key Concepts

### AI Reporting Workflow

```
Image → AI Analysis → Finding Detection → Template Population → Radiologist Review → Signed Report
```

### Structured Reporting Benefits

- Consistent terminology
- Complete documentation
- Data extraction for analytics
- Quality metrics
- Research queries

## Templates

### Template Configuration

```python
def configure_template(template_type="ct_chest"):
    """Configure reporting template."""
    templates = {
        "ct_chest": {
            "sections": ["lungs", "mediastinum", "pleura", "bones", "impression"],
            "required_fields": ["lungs.findings", "impression"],
            "measurement_fields": ["size", "attenuation", "volume"]
        },
        "ct_abdomen": {
            "sections": ["liver", "gallbladder", "pancreas", "spleen", "kidneys", "bowel", "impression"]
        },
        "ct_head": {
            "sections": ["brain", "ventricles", "basal_ganglia", "vessels", "bones", "impression"]
        }
    }
    return templates[template_type]
```

### Rollout

1. Pick one modality and a few radiologists.
2. Agree which sections AI may draft, and which stay dictated.
3. Compare drafts with signed reports before widening use (see ai-quality-review).
4. Track edits, laterality and negation errors, and report turnaround.

## Template Types

### By Modality

| Modality | Template Type | Key Elements |
|----------|--------------|--------------|
| CT Chest | Lung-RADS | Nodule tracking, comparison |
| CT Abdomen | LI-RADS | Liver lesion assessment |
| CT Head | No specific | Hemorrhage, stroke |
| MRI Prostate | PI-RADS | PI-RADS scoring |
| MRI Liver | LI-RADS | LI-RADS scoring |
| Mammography | BI-RADS | Assessment categories |
| X-ray Chest | No specific | Critical findings |

### Template Structure

```python
STANDARD_TEMPLATE = {
    "header": {
        "patient_id": "required",
        "study_date": "required",
        "accession": "required",
        "modality": "required",
        "clinical_history": "required"
    },
    "findings": {
        "anatomy": "free_text",
        "finding": "structured",
        "size": "measurement",
        "location": "structured",
        "characteristics": "structured"
    },
    "impression": {
        "primary": "required",
        "secondary": "optional",
        "recommendations": "optional"
    }
}
```

## Integration with PACS

### Workflow Integration

```python
def setup_pacs_integration(pacs_url, ai_platform="rad-ai"):
    """Set up PACS integration for AI reporting."""
    integration = {
        "pacs": {
            "url": pacs_url,
            "auto_submit": True,
            "receive_results": True
        },
        "ai_platform": ai_platform,
        "workflow": {
            "auto_populate": True,
            "require_review": True,
            "sign_immediately": False
        }
    }
    return integration
```

### Auto-Populate Configuration

```python
def configure_auto_populate(settings):
    """Configure auto-population behavior."""
    return {
        "populate_findings": settings.get("findings", True),
        "populate_impression": settings.get("impression", True),
        "populate_measurements": settings.get("measurements", True),
        "highlight_changes": settings.get("highlight_changes", True),
        "require_acknowledgment": settings.get("require_ack", True)
    }
```

## Optimization Strategies

**Do not enable auto-signing or auto-acceptance, including for normal studies.** A radiologist
reviews and signs every report. If a user asks for auto-signing, keep it off, say so, and offer
faster review instead (pre-filled normals, worklist priority). Autonomous reporting is a regulatory
and governance decision, not a configuration setting.

### High Volume Practice

```python
HIGH_VOLUME_CONFIG = {
    "auto_accept_normal": False,
    "auto_populate": True,
    "require_review_all": True,
    "prioritize_abnormal": True,
    "batch_processing": True,
    "templates": "standardized"
}
```

### Quality Focus

```python
QUALITY_FOCUSED_CONFIG = {
    "auto_accept_normal": False,
    "auto_populate": True,
    "require_review_all": True,
    "double_read_option": True,
    "templates": "comprehensive"
}
```

## Best Practices

1. **Start with standardized templates** - Ensure consistency
2. **Enable auto-population gradually** - Train radiologists on workflow
3. **Monitor accuracy** - Track AI vs final report differences
4. **Customize templates** - Adapt to your practice patterns
5. **Regular review** - QA AI suggestions periodically

## Troubleshooting

| Issue | Solution |
|-------|----------|
| AI not submitting | Check PACS integration |
| Slow responses | Check network and vendor status |
| Incorrect findings | Correct the report, log the error, report it to the vendor |
| Template mismatch | Update template mapping |

## Privacy

Dictation, reports and images identify patients. Before connecting a reporting tool, confirm the
contract, hosting region and legal basis; see Privacy in llm-radiology-use for the US and German/EU
requirements.

## Related Skills

- **structured-reporting**: For report template details
- **pacs-workflow**: For PACS integration
- **ai-quality-review**: For AI output QA
- **radiology-report-analysis**: For report analysis

## Examples

### Example 1: Enable AI Reporting

```
Enable AI-assisted reporting for CT chest studies using Rad AI
```

Ask which reporting system is in use, plan the rollout with the vendor, and prepare the template:

```python
template = configure_template("ct_chest")
```

### Example 2: Review AI Suggestions

```
Review AI suggestions for study ACC123
```

Show each suggestion next to its source finding. List anything the draft adds, omits or contradicts,
such as side, size or negation. The radiologist edits and signs.
