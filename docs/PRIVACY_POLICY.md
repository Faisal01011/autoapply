# AutoApply Privacy Policy

**Last updated:** August 18, 2026

AutoApply is a Chrome extension that helps you fill job application forms using a resume profile that **you** provide.

## What data we handle

- **Resume / profile data** you enter or upload (name, email, phone, work history, education, links, custom answers).
- **Form field metadata** on application pages (labels, input types, names) used only to match and fill fields.
- **Optional application log** (company, role, URL, site, fill accuracy scores) if you click "Log as applied" and a backend is configured.

## Where data is stored

- **By default, on your device** via Chrome's local extension storage (`chrome.storage.local`).
- **Cloud / backend sync is opt-in.** The extension does not upload your profile or application data unless you explicitly use "Sync from backend" or "Log as applied" with a backend URL you configure.
- The default backend URL is `http://127.0.0.1:8000` (your own machine). If you point the extension at a hosted API that you or a third party operate, that operator's policy also applies.

## What we do *not* do

- We do not sell your data.
- We do not use your resume data for advertising.
- We do not send form contents to third-party analytics services by default.
- We do not access browsing history outside supported job-application pages (host permissions are limited to known ATS domains and your configured backend).

## Permissions

- **storage** — save your profile and settings locally.
- **activeTab / scripting** — detect and fill fields on the current application page when you use the extension.
- **Host permissions** — only for listed ATS domains (Greenhouse, Lever, Workday, LinkedIn job pages) and optional local/hosted backend.

## Contact

For privacy questions about this open-source project, open an issue on the GitHub repository:  
https://github.com/Faisal01011/autoapply

You can also remove the extension at any time; local storage for the extension is cleared when you uninstall (per Chrome's normal behavior).
