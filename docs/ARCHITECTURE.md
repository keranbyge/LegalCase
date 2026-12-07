# M1 — Requirements and architecture | Sai Kiran S
Baseline: user-provided LegalEase AI project specification (five milestones, five objectives, evaluation weights 20/25/30/15/10). The overview says one week, but milestones 4 and 5 say Week 2; use the milestone schedule until the assessor confirms otherwise.

## Data flow
Upload bytes -> extract(name, data) -> Document (source text, location, method, digest, warnings) -> segment(Document) -> list[Clause] (stable local chunk ID and source metadata) -> VectorStore.index -> persistent session-specific Chroma collection with normalized 384-dimensional embeddings -> retrieve(question) -> VertexEngine.answer / analyze -> validate_items -> structured evidence -> app -> report.export.

Full analysis processes every chunk in batches; questions use vector retrieval. All evidence IDs are resolved only within the supplied chunk list. Source quotations are exact after whitespace normalization. The system never fabricates page numbers or substitutes fallback AI responses.

## Roles / acceptance criteria
| Milestone | Owner | Acceptance gate |
|---|---|---|
| 1 | Sai Kiran S | architecture, requirements, config, dependency and data-flow contract |
| 2 | Mohammed Irfan | extract PDF/DOCX/TXT, OCR, stable source IDs, 384-d vector storage/query |
| 3 | Mohammed Afaaz | real Vertex calls, prompt separation, evidence validation, structured clause/party/deadline/risk/counsel analysis |
| 4 | Sarmas Hussain | nine-stage workspace, analysis tabs, source evidence, obligation matrix, deadline table, conversational Q&A, exports |
| 5 | Sai Kiran S + all members | 12-section exports, local and credentialed testing, secure configuration, deployment readiness |

Nine stages (design decision): upload, validate, extract/OCR, segment, embed, index, AI analysis, review evidence, export. Seven risk categories and 12 report sections are defined in grounding.py and report.py; they are project-specific choices because the specification gives counts but no names. No legal-risk scoring or legal determinations. The selected cloud provider is Vertex AI Gemini because GCP integration is explicitly evaluated. Use feature branches and integrate sequentially; each ZIP is a cumulative source snapshot with unchanged shared modules. Actual completion and submission ownership must be confirmed by the team, not inferred from code generation.
