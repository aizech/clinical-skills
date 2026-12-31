# NVIDIA Medical Imaging Integration

Developer tools for medical imaging AI. "Clara" is NVIDIA's healthcare brand, not a hosted detection
service with a public API.

| Tool | Use |
|------|-----|
| MONAI | Open-source framework to train and deploy models; see [monai-framework.md](monai-framework.md) |
| VISTA-3D NIM | 3D CT segmentation |
| MAISI NIM | Synthetic CT for research |
| FLARE | Federated learning |

The medical imaging NIMs are labelled experimental. They are not cleared medical devices.

## VISTA-3D NIM (Self-Hosted)

```bash
# Ready?
curl http://localhost:8000/v1/health/ready

# Model version and labels
curl http://localhost:8000/v1/vista3d/info

# Segment: the image is a URL to a NIfTI or NRRD volume
curl -X POST http://localhost:8000/v1/vista3d/inference \
  -H "Content-Type: application/json" \
  -d '{"image": "https://example.com/ct.nii.gz", "prompts": {"classes": ["liver", "spleen"]}}'
```

Host and port depend on your deployment. Convert DICOM to NIfTI first, and use de-identified data.

## References

- [NVIDIA Medical NIM documentation](https://docs.nvidia.com/nim/medical/overview)
- [VISTA-3D API reference](https://docs.nvidia.com/nim/medical/vista3d/api-reference)

Last checked: December 2026
