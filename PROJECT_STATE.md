# Project state — 2026-12-14

## Current implementation
- Quarto portfolio, sticky profile, career journey, visual project cards, dedicated ExamPrep case study.
- Production source: main at e2870c1 (homepage PR #6 merged; Pages workflow 49382949673 completed successfully, including live release verification). Historical gh-pages branch is not the current Actions deployment source.
- Release validation branch fix/portfolio-release-validation at 64dd2be (successful workflow 49336444710); reused as the preview base.

## Homepage preview decisions and changes
- Branch feature/homepage-reorganization; user approved publication on 2026-12-14.
- Preserve overall layout and About → My Journey → Education → Projects → Beyond Work order.
- Education: two responsive degree cards; retain honors, add first in class and Yale Global Pre-MBA Leadership Program under UFRJ as an international program, not a degree. Use official MPP title and Lemann link.
- Journey final subtitle exactly Current focus.
- Projects is the second navbar item; remove separate Research & Initiatives item; preserve old research-initiatives and selected-projects anchors.
- AI Governance Lab is first, as a full-width feature card. Visual uses Lab source palette (plum/sage) and actual pillars Governance of AI / AI for Governance, Learn → Research → Build. Early-stage research and innovation, no claim of validated products.
- Teaching & Quantitative Foundations is the last project category; Foundations is explicitly work in progress, original social thumbnail copied from source repository images/principal_2.png (Git blob b749d388f68b12170c9b950ccdca5a2604aeacfc).
- Preserve all eight previous project cards, links, ExamPrep and mentorship; extend browser tests for ten cards, education and thumbnails.
- Preview workflow triggered for this branch; upload standalone artifact; deployment gated to main only.

- Initial homepage preview reviewed positively by user; requested stacked governance pillars and narrower visual (35/65 desktop split). Updated CSS and browser assertions; user approved publication. User approved profile headline DATA & AI · GOVERNANCE · POLICY and interests in AI Systems, Responsible AI & Governance, Causal Inference, and Evidence-Informed Decision-Making; both implemented on preview branch.

## Pending / known issues
- Preview workflow 49382442499 passed clean render and desktop/mobile browser tests for ba53c1d; user approved release.
- Lab feature uses a responsive HTML/CSS visual rather than a new raster logo; design accepted for release.
- Additional project case studies remain future work.
- Homepage release completed. Do not change Pages settings. Existing branches retained.

## ExamPrep architecture refinement — preview
- Active branch: feature/examprep-architecture-governance, based on main e2870c1; no production merge or deployment for this task.
- Expanded case study using public ExamPrep engine.py, app.py, README and architecture.qmd plus user-supplied private preparation workflow. Bronze sources stay local; upstream extraction, standardization and curation have separate supporting artifacts; Silver contains JSONL and assets only.
- DuckDB serving explicitly covers OLTP and OLAP; verified existing questions/sessions/attempts and reusable metric methods. Semantic layer separates current code-based calculations from proposed metrics.yaml/metrics.py, completion and coverage definitions. No production LLM integration; AI inventory example and privacy/human-review boundaries documented.
- Preserved existing case-study visual palette and other sections. Added responsive serving paths and acceptance checks for the architecture and inventory; preview workflow enabled for this branch.
- Pending: verify preview CI and desktop/mobile visual review with user. Merge only after approval. No changes to the actual ExamPrep application or private data; reusable orchestration, cross-batch deduplication, formal semantic files and maintained AI inventory remain proposed.

- Hero refinement: real user-supplied Study mode screenshot at assets/img/examprep-study-screenshot.webp, responsive framed image and demo/source buttons below; added explicit Quarto resource and browser checks. Image is user-managed locally; remote asset not visible at time of update, so commit/push of image and successful CI remain required before release.

- Ingestion refinement: verified public engine.py initializer and ingest() validate full batches before explicit BEGIN/COMMIT and use questions.id primary key with ON CONFLICT DO NOTHING. Updated diagram, prose and acceptance checks to distinguish ID-level idempotency from content deduplication; Bronze/Silver/Gold are logical layers, not database schemas. Existing IDs are skipped, not overwritten. Semantic layer, OLTP/OLAP, governance and hero retained. Preview approval and CI still required before merge.

- Editorial refinement: condensed preparation/ingestion/serving, semantic layer, AI governance and subsequent prose into concise technical highlights; retained diagrams, inventory, metric status distinctions and limitations. User liked ingestion architecture; final editorial preview and release validation pending.

## Release audit — user approved publication
- User approved final editorial preview. Screenshot committed by user in 8e11935; run 49431947288 confirmed HTTP 200 and passed image assertion. That run exposed a Playwright strict-mode error: two workflow-artifacts blocks exist after ingestion refinement. Scoped quarantine assertion to Supporting artifacts without weakening checks. Earlier production run 49382949673 passed build, deployment and live desktop/mobile tests.
- PR #7 merged into main (cc35c5b); see GitHub Actions for release status.
- Branch audit: feature/homepage-reorganization, feature/portfolio-card-navigation, feature/portfolio-project-pages, feature-career-journey, fix/portfolio-release-validation, mentorship-page and quarto-redesign are all zero commits ahead of main and can be removed after release. Preserve main, backup-jekyll-2026 and gh-pages. No remote branches deleted yet.
- Maintenance warning: Actions logs flag Node.js 20 deprecation for checkout@v4 and setup-python@v5; not the cause of failed preview. Review compatible action versions separately.

## Mentorship archive — 2026-12-16
- User requested retirement of the Mentorship page. Remove its navbar item and explicit Quarto render target; retain the original `mentoria/index.qmd` and assets in the repository for future reactivation. Do not archive the entire portfolio repository.
- No changes to the homepage, ExamPrep, other projects, analytics configuration, or Pages settings. Browser acceptance tests now require no Mentorship navbar link and HTTP 404/410 for both legacy page URLs, while retaining all portfolio/ExamPrep checks.
- Branch: `archive-mentorship`; release via the existing main-only GitHub Actions workflow. Deployment verification pending until merged and the workflow succeeds. To reactivate, restore the render target, navbar link and relevant acceptance checks.
