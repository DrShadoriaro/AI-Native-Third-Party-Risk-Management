# AI-Native Third-Party Risk Management
Research prototype developed with AI assistance. Not a production system or a completed SOC 2 assessment.

## Run
Python 3.10+: `pip install -r requirements.txt`, then `streamlit run app.py`.
Manual mode requires no API key. For optional live AI analysis, set OPENAI_API_KEY in your environment and enter a compatible chat-completions model in the interface. API calls may incur charges. Use synthetic evidence only.

## Workflow
Paste fictional assurance evidence → optional LLM extraction → exact-quote validation → analyst decisions → JSON review and remediation export. No automatic vendor approval. Exact quotes establish provenance, not semantic correctness. Reviewer identity is self-reported, not authenticated.

## Evaluation
Run `python -m unittest -v`. The synthetic example has expected human labels: access supported, logging supported, incident gap. Compare AI labels against these labels and inspect quotations manually. No live-model accuracy results are claimed.

## Limitations and roadmap
Three illustrative controls, not a full SOC 2 control framework. No PDF ingestion, n8n integration, persistent database, authentication, or production-grade prompt injection protection. The API receives the entered evidence. Next steps: expand synthetic benchmark, measure per-control precision/recall and analyst agreement, add document parsing, secure storage and authenticated approval.
