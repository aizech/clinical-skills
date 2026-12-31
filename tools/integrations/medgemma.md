# MedGemma Integration

Google's open medical model for text and 2D images. It replaces MedLM and Med-PaLM 2, which were shut
down on September 29, 2025.

| Model | Suggested GPU memory | Use |
|-------|----------------------|-----|
| `google/medgemma-2-E4B-it` | 24 GB | Local use, prototyping |
| `google/medgemma-2-26B-A4B-it` | 80 GB | Servers, more complex tasks |

## Setup

```bash
pip install -U "transformers>=5.15.0" accelerate
hf auth login   # accept the model terms on Hugging Face first
```

Code for report analysis is in the llm-radiology-use skill. For cloud hosting, deploy the model from
Vertex AI Model Garden into your own project.

## Limits

- A starting point for developers, not a cleared medical device
- Validate on local data before clinical use
- Running it locally keeps data in house; a cloud deployment needs the same approval as any other service

## References

- [MedGemma documentation](https://developers.google.com/health-ai-developer-foundations/medgemma)
- [Model card](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card)

Last checked: December 2026
