# Project state — 2026-12-14

## Current implementation
- Quarto portfolio, sticky profile, career journey, mentorship page, visual project cards, dedicated ExamPrep case study.
- Production source: main at f020cd7 (successful Pages workflow 49334443918). Historical gh-pages branch is not the current Actions deployment source.
- Release validation branch fix/portfolio-release-validation at 64dd2be (successful workflow 49336444710); reused as the preview base.

## Homepage preview decisions and changes
- Branch feature/homepage-reorganization; no production merge or deployment.
- Preserve overall layout and About → My Journey → Education → Projects → Beyond Work order.
- Education: two responsive degree cards; retain honors, add first in class and Yale Global Pre-MBA Leadership Program under UFRJ as an international program, not a degree. Use official MPP title and Lemann link.
- Journey final subtitle exactly Current focus.
- Projects is the second navbar item; remove separate Research & Initiatives item; preserve old research-initiatives and selected-projects anchors.
- AI Governance Lab is first, as a full-width feature card. Visual uses Lab source palette (plum/sage) and actual pillars Governance of AI / AI for Governance, Learn → Research → Build. Early-stage research and innovation, no claim of validated products.
- Teaching & Quantitative Foundations is the last project category; Foundations is explicitly work in progress, original social thumbnail copied from source repository images/principal_2.png (Git blob b749d388f68b12170c9b950ccdca5a2604aeacfc).
- Preserve all eight previous project cards, links, ExamPrep and mentorship; extend browser tests for ten cards, education and thumbnails.
- Preview workflow triggered for this branch; upload standalone artifact; deployment gated to main only.

- Initial homepage preview reviewed positively by user; requested stacked governance pillars and narrower visual (35/65 desktop split). Updated CSS and browser assertions; final visual review pending. User approved profile headline DATA & AI · GOVERNANCE · POLICY and interests in AI Systems, Responsible AI & Governance, Causal Inference, and Evidence-Informed Decision-Making; both implemented on preview branch.

## Pending / known issues
- Confirm preview workflow result and visually review desktop/mobile layout with user before merge. No claim of passing tests until workflow completes.
- Lab feature uses a responsive HTML/CSS visual rather than a new raster logo; design review pending.
- Additional project case studies remain future work.
- After approval, merge via normal PR; verify live release marker and Pages workflow. Do not change Pages settings.
