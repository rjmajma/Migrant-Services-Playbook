# Plataforma Screenshot and Interactive Illustration

These are two distinct items.

## Actual Application Screenshot

- Source: https://github.com/gutsiak-tech/plataforma
- Captured revision: `5e518969643450355377807dfaf9d367dab5acf3`
- Frontend directory: `services/web-frontend`
- Capture date: 2 December 2026
- Image: `media/plataforma-demo.png`, copied into `docs/assets/`
- Reproduction helper: `tools/capture_plataforma.py`

The actual React frontend was rendered locally in Chromium. The repository has mock responses, but they do not cover all endpoints used by this dashboard revision. The capture helper supplies all needed responses: some values match the repository's mock handlers; the rest are additional synthetic examples. These are illustrative fixtures, not a coherent research dataset or actual employment findings.

The browser added the visible demonstration banner and changed the displayed RAIS source labels to say the values are simulated. The application layout, filters, measures, and charts are the repository's frontend. This is a screenshot of a local preview, not a hosted production service.

To reproduce, obtain the exact repository revision, install the frontend dependencies, and start Vite on `127.0.0.1:4174` with `VITE_MSW=0` and `VITE_API_BASE_URL=http://127.0.0.1:4174`. Install Playwright and Chromium separately, then run the capture helper. The helper intercepts API requests with its fixtures; no backend or production dataset is required. The existing image is already included, so none of these steps are needed to publish the playbook.

## Playbook Illustration

`theme/demo.html`, `theme/demo.css`, and `theme/demo.js` are original, small static files written for this playbook. They demonstrate filtering, aggregation, bar charts, and a downloadable table. They do not embed or redistribute Plataforma's application code.

The illustration generates 35 synthetic aggregate rows spanning three months, three municipalities, and four countries of origin. One combination is deliberately omitted to demonstrate a no-data state: March 2025, Londrina, Argentina. Hires and job separations are illustrative counts; net change is calculated as their difference. The counts describe sample job movements, not unique people or population estimates.

Guided-view buttons select the three-month Maringá example, February in Maringá, and the intentionally missing combination. Missing records display dashes in the summary measures rather than zeros. Filters update the summary measures, both charts, table, and CSV export. Reset returns all filters and the comparison measure to their initial state. The demo makes no data requests and contains no analytics or external dependencies.

## Credit Still to Confirm

Author question Q07 retains the team-credit wording, preferred public demonstration URL, and licensing questions. The public repository did not identify a reuse license in the metadata checked. No blanket license for the source project or its dataset is asserted by this package. The screenshot's source is linked next to the image.
