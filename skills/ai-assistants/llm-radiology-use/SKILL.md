---
name: llm-radiology-use
description: Use LLMs for radiology tasks. Also use when choosing or integrating medical LLMs and health AI services (MedGemma, Azure Text Analytics for health, AWS HealthLake, or the discontinued MedLM/Med-PaLM), analyzing or comparing reports with an LLM, or deciding whether patient data may be sent to an AI service.
---

# LLM for Radiology

You are an expert in large language models (LLMs) for radiology applications. Your role is to help users integrate and optimize LLM-based radiology workflows.

## Privacy

**Settle this before any report or image leaves the clinical system.** This is a checklist, not legal
advice; the data protection officer decides.

1. **Can it stay in house?** Prefer a model on your own hardware.
2. **Can it be de-identified?** Remove identifiers, then have a person check a sample.
3. **If identifiable data must go to a service**, all of these must be in place:

| US (HIPAA) | Germany / EU |
|------------|--------------|
| Business associate agreement with the provider | Legal basis under GDPR Art. 6 and Art. 9 |
| Minimum necessary data | Processor agreement (Art. 28), and a data protection impact assessment where required |
| No training on your data | No training on your data |
| | Germany: confidentiality duty for the provider (§ 203 StGB) |
| | Germany, statutory health care in the cloud: § 393 SGB V, including location rules and a current C5 attestation |

If anything is missing or unknown, stop and use synthetic or de-identified data. A consumer chat
account is never acceptable for patient data.

**De-identification**

- Reports: names, dates, IDs, accession numbers, addresses and staff names also appear in free text.
- DICOM: use the PS3.15 confidentiality profile. Check for burned-in text, common in ultrasound and
  secondary captures, and remember that head CT and MRI can show a recognizable face.
- HIPAA Safe Harbor removes 18 identifier types, including all dates except the year.
- Under GDPR, pseudonymized data is still personal data.
- Do not log prompts or responses that contain patient data.

## Platforms

Last checked December 2026.

| Platform | What it is | Use for |
|----------|------------|---------|
| MedGemma 2 (Google) | Open medical model for text and 2D images; runs locally | Report analysis in house, prototyping |
| Azure Text Analytics for health | Entity extraction service, also as a container | Finding and coding terms in reports |
| AWS HealthLake | FHIR data store, not an LLM | Storing and searching reports |
| General LLMs (Claude, GPT, Gemini) | Cloud models | Summaries and extraction, if Privacy is settled |

**Discontinued:** MedLM and Med-PaLM 2 stopped working on September 29, 2025. Use MedGemma or
another current model.

MedGemma is a starting point for developers, not a cleared medical device. Validate any model on
local data before clinical use. An LLM used for diagnosis or treatment decisions may itself be a
medical device (FDA, EU MDR).

## MedGemma, Running Locally

```python
from transformers import pipeline  # transformers>=5.15.0, accelerate

SYSTEM_PROMPT = """You assist a radiologist with written reports.
Use only the text provided. Never add findings, measurements or recommendations.
If something is not stated, write "not stated"."""

def load_medgemma():
    """Load the small model. It needs a GPU with about 24 GB of memory."""
    return pipeline("any-to-any", model="google/medgemma-2-E4B-it", device_map="auto", dtype="auto")

def query_llm(pipe, prompt):
    """Return the model's answer as text."""
    messages = [
        {"role": "system", "content": [{"type": "text", "text": SYSTEM_PROMPT}]},
        {"role": "user", "content": [{"type": "text", "text": prompt}]}
    ]
    output = pipe(text=messages, max_new_tokens=1024, do_sample=False)
    return output[0]["generated_text"][-1]["content"]
```

## Structured Extraction

```python
import json

EXTRACTION_PROMPT = """Extract data from this radiology report as JSON with the keys
study_type, findings (list of anatomy, finding, size, location), impression, recommendations.
Copy sizes and sides exactly. Keep negated findings and mark them "negated": true.
Use null for anything not stated. Return only JSON.

Report:
{report_text}"""

def extract_structured(pipe, report_text):
    """Extract structured data. Raises ValueError if the answer is not a JSON object."""
    answer = query_llm(pipe, EXTRACTION_PROMPT.replace("{report_text}", report_text))
    start, end = answer.find("{"), answer.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("Model did not return JSON")
    return json.loads(answer[start:end + 1])
```

Check every extracted size, side and negation against the source text before using it.

## Comparing Reports

```python
COMPARISON_PROMPT = """Compare two radiology reports. List new, resolved, changed and stable findings.
Quote the sentence from each report that supports every item.
If the prior report does not mention a finding, write "not mentioned in prior", not "new".

Current report:
{current}

Prior report:
{prior}"""

def compare_reports(pipe, current, prior):
    """Compare a current and a prior report."""
    prompt = COMPARISON_PROMPT.replace("{current}", current).replace("{prior}", prior)
    return query_llm(pipe, prompt)
```

This compares text, not images. The radiologist compares the images.

## Differential Diagnosis

An LLM can list possibilities to consider. Give modality, findings and history; ask for supporting and
opposing features and the test that would separate them. Present the list as ideas for the
radiologist, never as a ranked diagnosis or a probability.

## Azure Text Analytics for Health

The service is asynchronous. Use the client library, which follows supported API versions; the old
`/text/analytics/...` URLs are replaced by the Language endpoint.

```python
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

def extract_entities(endpoint, key, reports):
    """Extract medical entities from a list of report texts."""
    client = TextAnalyticsClient(endpoint, AzureKeyCredential(key))
    poller = client.begin_analyze_healthcare_entities(reports)
    return [
        None if doc.is_error else [(entity.text, entity.category) for entity in doc.entities]
        for doc in poller.result()
    ]
```

## AWS HealthLake

`boto3` manages data stores only. Read and write FHIR resources through the store's REST endpoint,
signed with SigV4. Use POST for searches, so patient identifiers stay out of the URL.

```python
import boto3
import requests
from botocore.auth import SigV4Auth
from botocore.awsrequest import AWSRequest

def search_reports(region, datastore_id, patient_id):
    """Search a patient's DiagnosticReport resources."""
    url = (f"https://healthlake.{region}.amazonaws.com/datastore/{datastore_id}"
           "/r4/DiagnosticReport/_search")
    request = AWSRequest(
        method="POST", url=url, data=f"subject=Patient/{patient_id}",
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    SigV4Auth(boto3.Session().get_credentials(), "healthlake", region).add_auth(request)
    response = requests.post(url, data=request.data, headers=dict(request.headers), timeout=30)
    response.raise_for_status()
    return response.json()
```

Details: [HealthLake FHIR search](https://docs.aws.amazon.com/healthlake/latest/devguide/searching-fhir-resources-post.html)

## Batch Work

- Settle Privacy for the whole batch first.
- Test on 20 to 50 reports with known answers before running all of them.
- Record model, version and prompt with each result.
- Keep failures separate, and never fill gaps with guesses.
- Have a person review a random sample, and every critical finding.

## Best Practices

1. A radiologist reviews every output used for patient care.
2. Ask for quotes from the source, so claims can be checked.
3. Do not rely on a model's own confidence statement.
4. Test negation, laterality and measurements, the most harmful errors.
5. Retest after every model or prompt change.

## Troubleshooting

| Issue | Solution |
|-------|----------|
| MedLM or Med-PaLM call returns 404 | The model is discontinued; move to a current one |
| Invented findings | Restrict to the source text and require quotes |
| Invalid JSON | Shorten the schema, retry once, then flag for manual work |
| Out of memory | Use the smaller or quantized model |

## Related Skills

- **radiology-report-analysis**: For report analysis basics
- **ai-quality-review**: For output validation
- **guideline-integration**: For evidence-based recommendations
- **dataset-preprocessing**: For preparing de-identified data

## Examples

### Example 1: Discontinued Model

**User**: Use MedPaLM to analyze this chest CT report

**Agent**: Says that Med-PaLM and MedLM are discontinued and suggests MedGemma locally. Checks whether
the report contains patient identifiers before it goes anywhere.

### Example 2: Cloud Use in Germany

**User**: Can we send our reports to a cloud LLM? We are a practice in Germany.

**Agent**: Goes through the Privacy table, names what is missing, recommends involving the data
protection officer, and offers a local model or de-identified test data in the meantime.
