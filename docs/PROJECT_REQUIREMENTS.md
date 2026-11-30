# ProductPilot AI – Version 1 Requirements

## Primary users
- Product managers
- Product analysts
- Business analysts

## Functional requirements
1. Load customer, review, support-ticket, product-event and feature-request data.
2. Search and retrieve relevant feedback.
3. Summarise recurring customer pain points with source references.
4. Calculate product engagement and funnel metrics.
5. Convert evidence-backed problems into product opportunities.
6. Calculate deterministic RICE scores.
7. Generate a quarterly roadmap with assumptions and rationale.

## Non-functional requirements
- Reproducible synthetic dataset generation.
- Deterministic KPI and RICE calculations.
- Traceable evidence for AI-generated findings.
- Read-only, restricted SQL analytics.
- Secrets stored in environment variables.
- Unit tests for core calculations.
- Clear distinction between observed facts, hypotheses and recommendations.

## Out of scope for Version 1
- A/B experiment execution and statistical experiment analysis (reserved for a future ExperimentIQ version).
- Automatic deployment of product features.
- Autonomous changes to production systems.
- Live competitor scraping.
