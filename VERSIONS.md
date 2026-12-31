# Clinical Skills Versions

Current versions of all skills. Agents can compare against local versions to check for updates.

| Skill | Version | Last Updated |
|-------|---------|--------------|
| modality-detection | 1.1.0 | 2026-12-31 |
| radiology-context | 1.1.0 | 2026-12-31 |
| radiology-report-analysis | 1.1.0 | 2026-12-31 |
| structured-reporting | 1.1.0 | 2026-12-31 |
| imaging-study-review | 1.0.0 | 2026-04-04 |
| patient-results-letter | 1.1.0 | 2026-12-31 |
| patient-education-material | 1.1.0 | 2026-12-31 |
| imaging-referral | 1.0.0 | 2026-04-04 |
| followup-tracking | 1.1.0 | 2026-12-31 |
| care-gap-closure | 1.1.0 | 2026-12-31 |
| pacs-workflow | 1.1.0 | 2026-12-31 |
| dicom-web-query | 1.1.0 | 2026-12-31 |
| pubmed-search | 1.1.0 | 2026-12-31 |
| ai-report-assist | 1.1.0 | 2026-12-31 |
| ai-detection-pipeline | 1.1.0 | 2026-12-31 |
| llm-radiology-use | 1.1.0 | 2026-12-31 |
| ai-quality-review | 1.1.0 | 2026-12-31 |
| radiology-research | 1.0.0 | 2026-04-04 |
| guideline-integration | 1.1.0 | 2026-12-31 |
| cross-reference-linking | 1.0.0 | 2026-04-04 |
| radiology-metrics | 1.0.0 | 2026-04-04 |
| image-quality-audit | 1.0.0 | 2026-04-04 |
| report-quality-review | 1.0.0 | 2026-04-04 |
| radiology-dataset-guide | 1.0.0 | 2026-04-04 |
| dataset-preprocessing | 1.1.0 | 2026-12-31 |
| model-validation | 1.0.0 | 2026-04-04 |

## Recent Changes

### 2026-12-31
- 17 skills updated: current guidelines with US, German and EU rules, safer examples, privacy guidance
- Discontinued AI products and undocumented vendor APIs removed
- See CHANGELOG.md for details

### 2026-04-04
- Version 1.0.1 release - Comprehensive improvements
- Added 6 documentation files (DEVELOPMENT.md, TROUBLESHOOTING.md, WORKFLOW_EXAMPLES.md, CLI_API.md, DOCKER.md, INTEGRATION_TEMPLATE.md)
- Added comprehensive test suite (85 tests: 78 unit + 7 integration) with 59% CLI coverage
- Added shared CLI utilities module (base_cli, api_client, json_formatter)
- Added Docker support (Dockerfile, docker-compose.yml, .dockerignore)
- Added development tooling (pytest.ini, requirements.txt, pre-commit hooks, yamllint)
- Added GitHub Actions workflow for CLI tests
- Refactored CLI tools to use shared utilities
- Fixed workflow issues (npm cache, security-baseline auto-commit, branch references)
- Updated REGISTRY.md with new documentation and development tools

### 2026-04-03
- Initial release of Clinical Skills for Radiology
- Created 26 skills across 9 categories
- Focus: Radiological analytics
- Built by Corpus Analytica
- TDD workflow with evals for all skills
