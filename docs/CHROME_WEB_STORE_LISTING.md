# Chrome Web Store listing (draft)

## Name
AutoApply — Job Application Autofill

## Short description
Autofill job applications on Greenhouse, Lever, Workday & LinkedIn with confidence-scored semantic matching. Local-first.

## Detailed description

AutoApply detects job application forms on major ATS platforms and fills them from a structured resume profile you control.

**Why it's different**
- Semantic label matching — not brittle CSS selectors as the primary strategy
- Every fill carries a confidence score; low-confidence fields are left empty on purpose
- Local-first: your profile stays in Chrome storage unless you opt in to sync
- Optional accuracy tracking when you log applications to your own backend

**Supported platforms**
- Greenhouse
- Lever
- Workday (open shadow DOM; some closed-shadow fields may be skipped)
- LinkedIn Easy Apply (current step; re-detects as steps change)

**How to use**
1. Install the extension
2. Open an application form on a supported site
3. Click the AutoApply icon → Autofill
4. Review fields before submitting (always review — this is assistive, not autonomous)

**Optional backend**
For resume upload, multi-variant profiles, and application tracking, run the open-source API from the GitHub repo and set the Backend URL in the extension settings (default: http://127.0.0.1:8000).

**Open source**
https://github.com/Faisal01011/autoapply

This tool helps you apply faster. You are responsible for the accuracy of submitted applications.

## Category
Productivity

## Privacy policy URL
https://github.com/Faisal01011/autoapply/blob/main/docs/PRIVACY_POLICY.md
