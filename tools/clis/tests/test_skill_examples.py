"""
Regression tests for the Python examples and safety rules inside SKILL.md files
"""

import re
import sys
from datetime import date
from pathlib import Path
from unittest.mock import Mock, patch

import pytest

from tools.clis import pubmed_search

SKILLS_DIR = Path(__file__).resolve().parents[3] / "skills"


def read_skill(skill: str) -> str:
    """Return the SKILL.md text of a skill given as category/name."""
    return (SKILLS_DIR / skill / "SKILL.md").read_text(encoding="utf-8")


def load_examples(skill: str, *names: str) -> tuple[dict, Mock]:
    """Execute the Python blocks that define the given names, with requests mocked."""
    requests = Mock()
    namespace: dict = {}
    blocks = re.findall(r"```python\n(.*?)```", read_skill(skill), re.DOTALL)
    with patch.dict(sys.modules, {"requests": requests}):
        for block in blocks:
            if any(
                re.search(rf"^(def {name}\(|{name} = )", block, re.MULTILINE)
                for name in names
            ):
                exec(block, namespace)  # noqa: S102 - intentionally runs skill example code
    missing = [name for name in names if name not in namespace]
    assert not missing, f"{skill} no longer defines {missing}"
    return namespace, requests


class TestContrastDetection:
    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("CT head without contrast", "No"),
            ("CT head w/o contrast", "No"),
            ("Non-contrast CT abdomen", "No"),
            ("brain MRI without gadolinium", "No"),
            ("CT chest without IV contrast", "No"),
            ("CT chest with contrast", "Yes"),
            ("MRI brain with and without contrast", "Yes"),
            ("CT abdomen without and with IV contrast", "Yes"),
            ("CT angiography head and neck", "Yes"),
            ("Abdominal ultrasound complete", None),
        ],
    )
    def test_detect_contrast(self, text, expected):
        examples, _ = load_examples("core/modality-detection", "detect_contrast")
        assert examples["detect_contrast"](text) == expected


class TestCriticalFindings:
    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("No pneumothorax. No pulmonary embolism.", []),
            ("No evidence of pneumothorax, effusion or pulmonary embolism.", []),
            ("Pneumothorax is not seen. Pulmonary embolism has been excluded.", []),
            ("Small left pneumothorax. No effusion.", ["pneumothorax"]),
            ("No fracture, but large pneumothorax.", ["pneumothorax"]),
            ("No fracture, large left pneumothorax.", ["pneumothorax"]),
            ("Pulmonary embolism cannot be excluded.", ["pulmonary embolism"]),
            ("Cannot exclude pulmonary embolism.", ["pulmonary embolism"]),
            ("No significant change in pneumothorax.", ["pneumothorax"]),
            ("No pneumothorax on prior. Pneumothorax now present.", ["pneumothorax"]),
            (
                "Large acute subdural hematoma with 8mm midline shift.",
                ["subdural hematoma", "midline shift"],
            ),
        ],
    )
    def test_detect_critical_findings(self, text, expected):
        examples, _ = load_examples(
            "clinical-documentation/radiology-report-analysis",
            "detect_critical_findings",
        )
        found = [item["finding"] for item in examples["detect_critical_findings"](text)]
        assert sorted(found) == sorted(expected)


class TestAiReview:
    def concordance(self, ai: list[int], radiologist: list[int]) -> dict:
        examples, _ = load_examples(
            "ai-assistants/ai-quality-review",
            "compare_ai_radiologist",
            "calculate_concordance",
        )
        return examples["calculate_concordance"](
            [{"uid": uid} for uid in ai], [{"uid": uid} for uid in radiologist]
        )

    def test_concordance(self):
        result = self.concordance([1, 2, 3], [1, 2, 4, 5])
        assert result["sensitivity"] == pytest.approx(2 / 4)
        assert result["ai_precision"] == pytest.approx(2 / 3)
        assert result["agreement_rate"] == pytest.approx(2 / 5)

    def test_concordance_without_findings_is_undefined(self):
        assert self.concordance([], []) == {
            "sensitivity": None,
            "ai_precision": None,
            "agreement_rate": None,
        }

    @pytest.mark.parametrize("score", [0.97, 0.8, 0.6, 0.1])
    def test_every_confidence_level_needs_review(self, score):
        examples, _ = load_examples(
            "ai-assistants/ai-quality-review",
            "CONFIDENCE_THRESHOLDS",
            "assess_confidence",
        )
        assert "radiologist" in examples["assess_confidence"](score)["action"].lower()

    @pytest.mark.parametrize("config", ["HIGH_VOLUME_CONFIG", "QUALITY_FOCUSED_CONFIG"])
    def test_reports_are_never_auto_accepted(self, config):
        examples, _ = load_examples("ai-assistants/ai-report-assist", config)
        assert examples[config]["auto_accept_normal"] is False
        assert examples[config]["require_review_all"] is True


class TestQueryBuilders:
    def test_qido_sends_filters_and_include_fields(self):
        examples, requests = load_examples(
            "platform-integration/dicom-web-query", "qido_studies"
        )
        examples["qido_studies"]({"PatientID": "123"}, ["00081030", "00080060"])
        assert requests.get.call_args.kwargs["params"] == {
            "PatientID": "123",
            "includefield": ["00081030", "00080060"],
        }

    def test_pubmed_year_range(self):
        examples, requests = load_examples(
            "platform-integration/pubmed-search", "pubmed_search"
        )
        examples["pubmed_search"]("lung nodule", min_year=2020, max_year=2026)
        params = requests.get.call_args.kwargs["params"]
        assert (params["datetype"], params["mindate"], params["maxdate"]) == (
            "pdat",
            2020,
            2026,
        )
        assert "reldate" not in params

    def test_pubmed_modality_search_uses_recent_years(self):
        examples, requests = load_examples(
            "platform-integration/pubmed-search", "pubmed_search", "search_ct_studies"
        )
        examples["search_ct_studies"]("lung nodule", years=5)
        params = requests.get.call_args.kwargs["params"]
        assert params["mindate"] == date.today().year - 5
        assert params["maxdate"] == date.today().year

    def test_pubmed_cli_sends_whole_days(self):
        argv = ["pubmed_search.py", "lung nodule", "--days", "30"]
        with (
            patch("tools.clis.pubmed_search.APIClient") as client,
            patch.object(sys, "argv", argv),
        ):
            client.return_value.get.return_value.json.return_value = {}
            pubmed_search.main()
        params = client.return_value.get.call_args.kwargs["params"]
        assert (params["reldate"], params["datetype"]) == ("30", "pdat")


class TestClinicalRules:
    def test_lung_rads_table(self):
        text = read_skill("clinical-documentation/structured-reporting")
        section = text.split("## Lung-RADS Templates")[1].split("## Free-Text")[0]
        assert "v2026" in section
        assert "4X" in section
        assert "4C" not in section
        assert "| 1 | RLL | 6mm | Solid | 3 |" in section

    def test_conversion_example_adds_nothing(self):
        text = read_skill("clinical-documentation/structured-reporting")
        example = text.split("### Example 2: Free-Text to Structured")[1]
        for invented in ("spiculated", "PET/CT", "biopsy"):
            assert invented not in example

    def test_nodule_protocols_are_separate(self):
        examples, _ = load_examples(
            "workflow-coordination/followup-tracking",
            "INCIDENTAL_NODULE_PROTOCOL",
            "SCREENING_NODULE_PROTOCOL",
            "FOLLOWUP_ENTRY",
        )
        incidental = examples["INCIDENTAL_NODULE_PROTOCOL"]
        assert incidental["ground_glass"]["<6mm"] == "No routine follow-up"
        assert "3-month LDCT" in examples["SCREENING_NODULE_PROTOCOL"]["4A"]
        entry = examples["FOLLOWUP_ENTRY"]
        assert entry["finding"]["category"] == "Lung-RADS 4A"
        assert entry["followup"]["interval_months"] == 3

    def test_mammography_intervals_by_region(self):
        examples, _ = load_examples(
            "workflow-coordination/care-gap-closure", "CARE_GAP_QUERIES"
        )
        queries = examples["CARE_GAP_QUERIES"]
        us, de = queries["US"]["mammography"], queries["DE"]["mammography"]
        assert (us["age_range"], us["interval_months"]) == ([40, 74], 24)
        assert (de["age_range"], de["interval_months"]) == ([50, 75], 24)

    def test_no_blanket_fasting_before_contrast_ct(self):
        text = read_skill("patient-communication/patient-education-material")
        assert not re.search(
            r"stop (eating )?solid food|stop (drinking|all drinks)", text, re.IGNORECASE
        )


class TestRepositoryHygiene:
    SKILLS = sorted(SKILLS_DIR.rglob("SKILL.md"))
    # Endpoints that were never documented publicly, or belong to discontinued products
    UNSUPPORTED = (
        "api.aidoc.com",
        "api.radai.ai",
        "api.abba.ai",
        "api.deeprad.ai",
        "api.maxq.ai",
        "api.zebra-med.com",
        "api.clara.nvidia.com",
        "api.qure.ai",
        "medpalm-2",
        "health.googleapis.com",
        "search_by_range",
        "create_fhir_resource",
        "/text/analytics/v3.1",
    )

    @pytest.mark.parametrize("path", SKILLS, ids=lambda p: p.parent.name)
    def test_related_skills_exist(self, path):
        names = {skill.parent.name for skill in self.SKILLS}
        related = path.read_text(encoding="utf-8").partition("## Related Skills")[2]
        referenced = re.findall(r"^- \*\*([a-z0-9-]+)\*\*", related, re.MULTILINE)
        assert set(referenced) <= names

    def test_no_unsupported_endpoints(self):
        root = SKILLS_DIR.parent
        docs = [*SKILLS_DIR.rglob("*.md"), *(root / "tools/integrations").glob("*.md")]
        found = {
            (doc.relative_to(root).as_posix(), term)
            for doc in docs
            for term in self.UNSUPPORTED
            if term in doc.read_text(encoding="utf-8")
        }
        assert not found

    @pytest.mark.parametrize(
        "skill",
        [
            "ai-assistants/ai-detection-pipeline",
            "ai-assistants/ai-report-assist",
            "ai-assistants/llm-radiology-use",
            "clinical-documentation/radiology-report-analysis",
            "dataset/dataset-preprocessing",
            "patient-communication/patient-results-letter",
            "platform-integration/dicom-web-query",
            "platform-integration/pacs-workflow",
        ],
    )
    def test_skills_that_handle_patient_data_cover_privacy(self, skill):
        assert "\n## Privacy\n" in read_skill(skill)

    def test_no_onedrive_conflict_copies(self):
        root = SKILLS_DIR.parent
        folders = [SKILLS_DIR, root / "tools", root / ".opencode", root / ".codex"]
        assert not [path for folder in folders for path in folder.rglob("*-Computer*")]
