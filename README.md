# Audit Workbench

A single-page checklist tool for running audits against any standard: ISO 9001, ISO/IEC 27001, SOC 2, or anything you describe in a JSON "pack".

It runs entirely in the browser and can't make network connections. Audit notes and screenshots save to a file you choose on your own computer.

## Use it

- **Hosted:** open the GitHub Pages address for this repository.
- **Offline:** download `index.html` and open it from your disk. It works the same way.

Use Chrome or Edge on a desktop. They can save straight to a file as you type. Firefox and Safari work too, but there you save with **Export backup** and reload with **Import backup**.

### Starting an audit

1. Choose a standard on the Start page, or load your own pack.
2. Tick what's in scope. For SOC 2, Security is always in scope; Availability, Processing integrity, Confidentiality and Privacy are optional. For ISO 27001, each Annex A theme can be switched on or off.
3. Enter the auditee, date, start time and both time zones, then click **Create audit and choose where to save it**.
4. Adjust the agenda on **Audit plan and agenda**: session lengths, who attends, breaks, and which session starts a new day.

### During the audit

- Mark each question with a result. The keys 1 to 7 set a result, 0 clears it, and J and K move between questions.
- Paste, drag or add screenshots. Every new screenshot opens a redaction step before it's kept.
- Flag evidence that is still pending, with what's needed, from whom and by when.
- Click **Edit** on a question to reword it for this audit, change the expected evidence, or remove it.
- Add follow-up questions at the bottom of any session.

### Afterwards

- **Findings and summary** groups findings, numbers them, and lists gaps to fix before the report.
- **Export report** produces an HTML report that opens in Word or any browser.
- **Export CSV** gives a spreadsheet, and **Export screenshots** saves every image to a folder.
- **Save checklist as a pack** turns your edited checklist, including added questions, into a new pack you can reuse.

## Privacy and data

- The page carries a Content Security Policy (`connect-src 'none'`, `default-src 'none'`) that blocks all network requests, including when it's hosted.
- The audit file is plain JSON on your disk. It contains a copy of the standard pack, so it opens anywhere this tool runs.
- By default the browser keeps a working copy of the notes, without screenshots, plus a pointer to the last audit file, so a reload doesn't lose typing. Turn this off under **Audit details > This browser** on shared computers. **Close this audit** clears both.
- Browser storage is shared by every page on the same site address. If you host this, give it its own domain or subdomain rather than a path under a site that hosts other pages.

## Pack format

A pack is a JSON file. Download the template from the Start page or copy one of the packs in `standards/`.

```json
{
  "format": "audit-pack/1",
  "id": "my-standard",
  "name": "My standard",
  "title": "Optional full title",
  "version": "1.0.0",
  "description": "One line shown on the Start page",
  "notice": "Where the questions come from; copyright note",
  "refLabel": "Clause",
  "scopeOptions": [
    { "id": "core", "label": "Core requirements", "required": true, "default": true },
    { "id": "extra", "label": "Optional part", "description": "Shown under the checkbox", "default": false }
  ],
  "results": {
    "Minor NC": { "label": "Exception", "prefix": "EXC" }
  },
  "opening": ["Opening meeting checklist items (optional)"],
  "closing": ["Closing meeting checklist items (optional)"],
  "sections": [
    { "id": "s1", "name": "Section 1", "minutes": 30, "group": "Core", "scope": "core", "who": "Management", "refLabel": "Clause" }
  ],
  "questions": [
    { "id": "Q1", "ref": "1.1", "section": "s1", "title": "Short title", "text": "The question", "evidence": "Expected evidence", "guidance": "Optional hint", "scope": "extra" }
  ]
}
```

| Field | Required | Notes |
|---|---|---|
| `format` | yes | Always `audit-pack/1`. |
| `id` | yes | Letters, numbers, `.`, `-`, `_`; up to 40 characters. |
| `name` | yes | Shown everywhere, including the report title. |
| `scopeOptions` | no | Checkboxes on the Start page. `required` options can't be turned off. |
| `sections` | yes | Each becomes an agenda session. `minutes` sets the default length; `group` adds a heading in the sidebar; `scope` links the section to a scope option. |
| `questions` | yes | `id` must be unique and must not look like `X101` (reserved for questions added during an audit). `section` must match a section `id`. A question can have its own `scope`. |
| `results` | no | Renames result grades and their reference prefixes. Keys are the built-in grades: `Conforms`, `Positive`, `OFI`, `Observation`, `Minor NC`, `Major NC`, `Not applicable`. |
| `refLabel` | no | The word used before a reference, such as Clause, Control or Criterion. A section can override it. |

The tool checks a pack when you load it and lists any problems.

## Built-in packs

| Pack | Content |
|---|---|
| ISO 9001:2015 | 49 questions across clauses 4 to 10; 8.3 can be excluded. |
| ISO/IEC 27001:2022 | 27 questions on clauses 4 to 10 and one per Annex A control (93); each Annex A theme is a scope option. |
| SOC 2 (2017 TSC) | 3 system description questions and all 61 criteria (CC1 to CC9, A1, PI1, C1, P1 to P8), with SOC 2 result names (Exception, Control gap). |

The questions are written in plain words for this tool. They summarise each requirement and don't reproduce the text of ISO standards or the AICPA criteria. Use your licensed copies for the exact wording. If you publish your own packs, write them the same way.

## Hosting on GitHub Pages

1. Create a repository and add `index.html`, the `standards` folder and this README.
2. In the repository settings, open **Pages**, choose **Deploy from a branch**, and pick the main branch and the root folder.
3. Optionally set a custom subdomain so the tool has its own site address.

GitHub Pages can't add custom response headers, so the security policy lives in a `<meta>` tag at the top of `index.html`. Keep it there if you edit the page.
