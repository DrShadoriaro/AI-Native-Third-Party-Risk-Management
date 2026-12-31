# AI-Native Third-Party Risk Management

**Applied AI governance and cybersecurity assurance research prototype**

[Researcher profile](https://github.com/DrShadoriaro) · [Explainability laboratory](SIMULATION.md) · [Automated validation results](https://github.com/DrShadoriaro/AI-Native-Third-Party-Risk-Management/actions/runs/50237169647)

An AI-assisted research prototype exploring how third-party assurance evidence can be assessed, explained, and reviewed by a human analyst. It demonstrates why evidence provenance, correct interpretation, and human judgment are distinct requirements.

**Research status:** executable Python/Streamlit prototype using synthetic evidence only. The automated Python validation workflow passed 15 tests on December 18, 2026. This is not a production system, completed SOC 2 assessment, validated live-model benchmark, or automated vendor approval tool.

## Featured demonstration — v0.4 explainability laboratory (no API key)

The laboratory provides deterministic, synthetic response scenarios to illustrate:

| Scenario | Learning objective |
| --- | --- |
| Reference labels | Observe agreement with the fixed illustrative reference labels. |
| Fabricated citation | Observe how exact-quote validation rejects a quotation not present in the source evidence. |
| Semantic error | Observe how an authentic quotation can still be incorrectly interpreted, even when provenance validation passes. |

Expected fixture agreement is 100%, 66.7%, and 66.7%, respectively. These are intentionally constructed outcomes for three illustrative controls in one synthetic example, **not measured AI accuracy**. The reference labels are fixed illustrative labels, not independently adjudicated research data.

### Run locally

Python 3.10+ is required. From the repository root:

```bash
python -m pip install -r requirements.txt
python -m streamlit run simulation_demo.py
```

No API key, live LLM, external service, or paid model call is used by this simulation. See [SIMULATION.md](SIMULATION.md) for scenario details.

## Research and educational applications

- Evidence provenance and exact-quotation checks.
- Human–AI comprehension, explainability, and responsible oversight.
- Third-party risk classification and cybersecurity assurance.
- Analyst decision recording, remediation tracking, and structured JSON export.
- Classroom discussion of false assurance, unsupported claims, and the limits of automation.

## Additional prototype demonstrations

| Demonstration | Instructions and scope |
| --- | --- |
| Original evidence assessment | `python -m streamlit run app.py`. Manual mode requires no API key. An optional live API mode can request model-generated draft findings; human review is mandatory. |
| v0.2 vendor intelligence | Install `requirements-v2.txt` and run `python -m streamlit run vendor_demo.py`. Adds illustrative three-factor vendor tiering, labeled metadata extraction, text-based PDF ingestion (5 MB / 100 pages), and analyst export. |
| Local integration demonstration | [DEMO.md](DEMO.md) describes the local HTTP endpoint and separate n8n/Python workflow. Default mode is manual and synthetic-only; do not expose the server publicly. |
| n8n manual intake | [n8n/vendor-intake.json](n8n/vendor-intake.json) creates a manual risk-triage payload, not persistent tasks. See [workflow instructions](n8n/README.md). |

Optional live AI mode requires the OPENAI_API_KEY environment variable and a compatible chat-completions model; API calls may incur charges and transmit the entered evidence. The simulation does not use this mode. Use fictional evidence only.

## Validation and reproducibility

```bash
python -m unittest -v
```

[GitHub Actions Python validation, December 18, 2026](https://github.com/DrShadoriaro/AI-Native-Third-Party-Risk-Management/actions/runs/50237169647): **15 tests passed**. The test suite covers manual assessment, citation validation, human review, vendor tiering, metadata handling, local HTTP integration, and synthetic explainability scenarios/export.

This validates specified code behavior and test fixtures. It does not establish model accuracy, browser/UI execution, end-to-end n8n import/execution, PDF accuracy on diverse documents, security against real adversaries, or production readiness. These capabilities require separate validation.

## Limitations and research roadmap

- Three illustrative assurance controls, not a comprehensive SOC 2 control framework.
- No authenticated reviewer identity, persistent database, or automated vendor approval.
- PDF ingestion is limited to synthetic text-based documents; OCR and scanned PDFs are unsupported. The metadata parser expects labeled lines rather than interpreting arbitrary SOC 2 reports.
- Exact-quotation validation establishes source provenance, not semantic correctness.
- Optional live AI processing does not provide production-grade prompt injection protection.
- Proposed future work: expand the synthetic benchmark, evaluate per-control precision/recall and analyst agreement with an independently defined protocol, improve document parsing, and investigate secure storage and authenticated review.

**Research integrity:** developed with AI assistance; human verification is required. Synthetic data and constructed labels are for educational demonstration, not empirical results. Do not submit real vendor reports, proprietary data, or personal information.
