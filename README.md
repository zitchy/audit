# Audit Workbench

A single-page tool for two jobs: running audits against any standard (ISO 9001, ISO/IEC 27001, SOC 2, or anything you describe in a JSON "pack"), and writing a document suite from Word and Excel templates.

It runs entirely in the browser and makes no network connections, so nothing you enter leaves your computer (the header badge says **Your work stays on this computer**). Audits and document suites save to files you choose on your own computer.

## Use it

- **Hosted:** open the GitHub Pages address for this repository.
- **Offline:** download `index.html` and open it from your disk. It works the same way.

Use Chrome or Edge on a desktop. They can save straight to a file as you type. Firefox and Safari work too, but there the work is kept in the browser and you save it with **File > Download a copy**.

### Home

The tool opens on **Home**. It shows:

- **Open in this browser:** the audit and the document suite you were working on, with their progress, where each is saved, **Continue** and **Close**.
- **Start something new:** **Run an audit**, **Write a document suite** and **Open a file**.
- **Recent files** (Chrome and Edge): the last few audit and suite files, with **Reopen** and **Forget**. Reopen asks once to allow editing, then keeps saving to the file. The list stays in this browser; turning off **Audit details > This browser** clears it.
- **Packs in this browser:** the audit checklists and the document template packs. Click either card to open its part of the Packs page.

The **AW** mark at the top left always goes back to Home. While an audit or suite is open, the header shows where it is saved, an **Export** menu (audits only) and a **File** menu.

### Open a file

**Open a file** (on Home, in the header, or in the File menu) is the one place to open anything the tool makes or uses. You can also drop a file anywhere on Home. The tool reads the file first and says what it is, and nothing opens or changes until you choose:

| File | What happens |
|---|---|
| Audit file (.json) | Opens the audit. In Chrome and Edge it can keep saving to the same file. |
| Suite file (.json) | Opens the document suite the same way. Earlier versions called this an answers file. |
| A downloaded copy of either | Opens as a copy, kept in this browser until you choose Save to a file. |
| Audit checklist pack (.json) | Adds it to Packs and offers to run an audit with it. |
| Document template pack (.json) | Adds it to Packs and offers to write a suite with it. A newer version replaces the old one and keeps its client templates. |
| Vendor questionnaire with replies (.xlsx) | Opens the replies for review in the suite that is open. Nothing changes until you apply them. |
| Writing aids (.json) | Adds the saved phrases and shorthand to this browser. |

If an audit or suite is already open, the check says so first. Opening another one never loses work: if the open one isn't saved to a file, a copy is downloaded first.

### Packs

**Packs** in the header lists the audit checklists (the three built-in ones and any you add) and the document template packs, with **Download** and **Remove**. Packs you add are kept in this browser only, so your templates stay private even when the tool is hosted. The writing aids (saved phrases and shorthand) are managed here too.

### Running an audit

1. On Home, click **Run an audit**.
2. Choose the standard. To use a checklist of your own, click **Use a checklist pack file**.
3. Tick what's in scope. For SOC 2, Security is always in scope; Availability, Processing integrity, Confidentiality and Privacy are optional. For ISO 27001, each Annex A theme can be switched on or off.
4. Enter the auditee, type of audit, date, auditor, start time and both time zones, and optionally a scope statement.
5. Under **Where to save**, keep **Choose the audit file now** (Chrome and Edge), then click **Start the audit**.
6. Adjust the agenda on **Audit plan and agenda**: session lengths, who attends, breaks, and which session starts a new day.

Everything except the standard can be changed later under **Audit details**. Starting a new audit while one is open never loses work: an audit that isn't saved to a file is downloaded as a copy first, and one that is saved stays in its file.

### During the audit

- The clock for the auditee's time zone (and yours, if different) sits at the top of the side navigation, which follows the agenda and highlights the session that is due now.
- Mark each question with a result. The keys 1 to 7 set a result, 0 clears it, and J and K move between questions.
- Paste, drag or add screenshots. Every new screenshot opens a redaction step before it's kept.
- Flag evidence that is still pending, with what's needed, from whom and by when.
- When you mark a question **Not applicable**, a Justification box opens. The justification goes into the report, and **Findings and summary** warns about any not-applicable item without one.
- **Add document** (next to Evidence seen) inserts a document or record from **Documents seen**, or registers a new one, as a standard line: `ID Title version status, dated date`. Enter each document once and pick it wherever it's cited.
- **Write from template** appears next to the result buttons. It has short fill-in-the-blanks sentences for each result: records reviewed, interview confirmed by a record, an improvement, an observation, the three parts of a nonconformity, and a not-applicable justification. Linked documents are filled in for you. Nothing is sent anywhere; it's plain text substitution.
- **Phrases** inserts a sentence you saved earlier. Phrases can have `{blanks}` that you fill in when inserting.
- **Tidy** expands your shorthand (w/o, mgmt, mgr, and any you add), fixes spacing, and adds capitals and full stops. Click **Undo tidy** to go back.
- Click **Edit** on a question to reword it for this audit, change the expected evidence, or remove it.
- Add follow-up questions at the bottom of any session.

### Afterwards

- **Findings and summary** groups findings, numbers them, and lists gaps to fix before the report.
- **Evidence requests** on the same page groups pending evidence by the person named in "From whom" and opens one email per person in your own mail app, with the list numbered and the due dates written out. Add names and email addresses under **Audit details > People**; a first name in "From whom" is enough, and "Priya / Raj" goes to both. Tick **Copy on requests** for anyone who should be copied on every request. Nothing is sent until you press Send in your mail app. If a list is too long for an email link (about 2,000 characters), the tool copies the full text for you to paste.
- **Documents seen** lists every document and record reviewed and where it was cited. **Find documents in evidence notes** picks up lines you typed earlier that start with a document ID. The report lists them under Documented information verified.
- **Export > Report** produces an HTML report that opens in Word or any browser.
- **Export > Results as CSV** gives a spreadsheet, and **Export > Screenshots** saves every image, named by question.
- **Save checklist as a pack** (in Audit details) turns your edited checklist, including added questions, into a new pack you can reuse.
- **File** has **Save to a file** (or **Save to a new file**), **Download a copy**, **Open a file** and **Close**.

## Writing a document suite

A document suite is a set of Word and Excel documents filled with one organization's details: policies, procedures, forms and registers, as editable .docx and .xlsx files.

1. **Add a template pack.** A template pack is one .json file that holds the Word and Excel templates and the questions that fill them. Add one on the Packs page, with Open a file, or with **Use a template pack file** on the start page. Packs are kept in this browser only and are not part of this tool, so your templates stay private even if the tool is hosted on the web. New to template packs? **What is a template pack?** on the Packs page explains the markers, and the built-in **starter template pack** (one example policy and one example register) lets you try the whole flow; **Download an example Word template** shows the markers in place.
2. On Home, click **Write a document suite**. Choose the template pack, enter the organization's short name, choose what to **Start from** (see below) and where to save, then click **Start the suite**.
3. Work through the question groups. Questions appear and disappear as answers change; for example, the design questions appear only when the organization designs its products or services. Add a logo (PNG or JPEG) on the first group if you want one in the headers.
4. On **Documents**, untick anything you don't need, then download everything as a .zip or as separate files, or download one document at a time. Documents that don't apply because of the answers are left out, and the page lists any required answers still empty. The .zip also holds a **document register** in Excel: every generated document with its type, owner, version, dates and what it needs next.

**Registers in Excel.** Registers such as the master list, risk register, supplier list and audit programme come out as Excel workbooks with dropdowns, formulas and conditional colours: the risk register works out each score and level, flags risks above the acceptance level, and turns overdue reviews red. The master list is already filled with the suite's own documents, their versions and dates.

**Starting from another suite.** **Start from** can copy the answers the suites share (organization, sites, roles, systems, frequencies) from the suite open now or from another suite file, so an ISO 27001 suite can begin from the ISO 9001 answers. Versions and dates start fresh, and a banner reminds you to check the copied answers. **File > Fill empty answers from another file** fills only the questions still empty.

**To be confirmed with the vendor.** Tick this under any question whose answer still needs the vendor's confirmation, and add a note on what to ask. **To confirm with the vendor** lists them all with their current answers and the documents that use them; send the list with **Open email** or **Copy email text**, or download it as Excel. Click **Confirmed** once an answer is settled. Until then the Documents page warns about them, tags the documents that use them, and highlights those answers in yellow in the generated files (an empty one shows as *[to be confirmed]*). The highlighting can be turned off on the Documents page.

**Questionnaire for the vendor.** On the same page, download an Excel questionnaire for the marked questions, for the marked and unanswered ones, or for every question. Each row shows the question, guidance and current answer, with a Correct? dropdown and space for the vendor's answer and comments; choice questions get a dropdown of their options, and everything except the answer columns is locked. When it comes back, **Import the vendor's replies** (or Open a file) shows each reply next to the current answer. Nothing changes until you tick the replies to use and apply them; replies the tool can't read, and any comments, stay on the To confirm list as notes.

**Document layout.** Policies, procedures, manuals and plans open with a document control page (logo, title, a document control table with Prepared by, Reviewed by and Approved by, and the revision history), then a contents page, with the content starting on page 3. They use formal wording with "shall" for requirements, and include **Abbreviations and definitions** (only the terms the document uses), **Reference documents** (related documents of the suite and the clauses of the standard) and, for policies, **Enforcement**. A short document note at the end covers ownership, the controlled copy and uncontrolled printouts. Forms and one-page policy statements keep a compact header. Every Excel register opens with a **Document control** sheet that carries the same details and its own revision history, and the master list of documented information has a **Distribution** column.

**Versions and revision history.** While you draft, every download uses the version on Document details. Once the documents have gone to the vendor, click **Mark as issued** on the Documents page. From then on, a document that changes gets a new version (minor or major, as you choose) and a new row in its revision history the next time you download it, with a note naming the answers that changed (or your own note). Documents that haven't changed keep their version. **Check what changed** lists what will change before you download, and **Back to draft** clears the history. The revision history has the columns Date, Version, Description of change, Prepared by, Reviewed by and Approved by; the names come from Document details.

**Client templates.** At the bottom of the Documents page, **Add a client template** takes the organization's own Word or Excel file with markers such as `{{ORG_NAME}}` in it. The tool lists the markers it finds, matches the ones the pack already asks about, and turns the rest into new questions (it guesses yes/no for markers used only in conditions and a list for `{{LIST:…}}`). A template check fills it once to catch broken markers. Keep it with this suite only (it is saved in the suite file) or add it to the template pack for every organization; a pack's client templates are kept when you add a newer version of the pack, and **Download** on the Packs page saves the pack with them.

**Send the list to an audit.** This opens **Run an audit** with the generated documents ready to use: the auditee and scope statement are filled in, the matching standard is chosen (or you choose one when the tool has no checklist for it, as with ISO/IEC 42001), and the documents are added as Documents seen when the audit starts. If an audit is already open, **Add them to** that audit instead: new documents are added and ones already listed get their new version and status.

**After generating** is a checklist of what each document needs before it is issued, grouped into documents to fill in with the organization's own data (registers, plans, the Statement of Applicability), documents to review, adapt and approve (manuals, policies, procedures) and blank forms. Tick each one as it is done; the ticks are saved in the suite file (a document's tick is cleared when it gets a new version), and the checklist downloads as Excel.

A suite saves to a file of its own, in the same way as an audit: **File > Save to a file** keeps saving as you type, **File > Download a copy** works in every browser, and Open a file or Recent files picks up where you left off. Starting a new suite, opening another file or closing never loses work: a suite that isn't saved to a file is downloaded as a copy first. The suite file holds the answers, the logo, the to-confirm marks, the checklist ticks, the version history and any client templates kept with the suite, so treat it as client data.

When Word asks whether to update fields in a generated document, choose Yes so the table of contents gets its page numbers. Review every document before issue: templates give a sound starting point, not a finished system.

## Privacy and data

- The page carries a Content Security Policy (`connect-src 'none'`, `default-src 'none'`) that blocks all network requests, including when it's hosted.
- The audit file is plain JSON on your disk. It contains a copy of the standard pack, so it opens anywhere this tool runs.
- By default the browser keeps a working copy of the open audit and suite (without screenshots) and the list of recent files, so a reload doesn't lose typing. Recent files are pointers to the files, not their contents. Turn this off under **Audit details > This browser** on shared computers. **Close** clears the working copy.
- Saved phrases and the shorthand list are kept in this browser, shared by all your audits, and are not part of the audit file. The Packs page (and **Audit details > Writing aids**) can download and load them to move them to another computer.
- People's email addresses are kept in the audit file and used only to fill the To and Cc fields of the email your mail app opens. They aren't printed in the report.
- Template packs are stored in this browser (IndexedDB) and can be removed on the Packs page. Suite files are plain JSON on your disk.
- Browser storage is shared by every page on the same site address. If you host this, give it its own domain or subdomain rather than a path under a site that hosts other pages.
- The tool doesn't encrypt anything, so audit and suite files are only as safe as the disk they sit on. Keep them on an encrypted disk (BitLocker, FileVault or LUKS) and send them only through channels the client has agreed to.

## Pack format

A pack is a JSON file. Download the template from the Packs page or copy one of the packs in `standards/`.

```json
{
  "format": "audit-pack/1",
  "id": "my-standard",
  "name": "My standard",
  "title": "Optional full title",
  "version": "1.0.0",
  "description": "One line shown on the Run an audit page",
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
    { "id": "Q1", "ref": "1.1", "section": "s1", "title": "Short title", "text": "The question", "evidence": "Expected evidence", "guidance": "Optional hint", "requirement": "Optional requirement text", "scope": "extra" }
  ]
}
```

| Field | Required | Notes |
|---|---|---|
| `format` | yes | Always `audit-pack/1`. |
| `id` | yes | Letters, numbers, `.`, `-`, `_`; up to 40 characters. |
| `name` | yes | Shown everywhere, including the report title. |
| `scopeOptions` | no | Checkboxes on the Run an audit page. `required` options can't be turned off. |
| `sections` | yes | Each becomes an agenda session. `minutes` sets the default length; `group` adds a heading in the sidebar; `scope` links the section to a scope option. |
| `questions` | yes | `id` must be unique and must not look like `X101` (reserved for questions added during an audit). `section` must match a section `id`. A question can have its own `scope`. |
| `results` | no | Renames result grades and their reference prefixes. Keys are the built-in grades: `Conforms`, `Positive`, `OFI`, `Observation`, `Minor NC`, `Major NC`, `Not applicable`. |
| `refLabel` | no | The word used before a reference, such as Clause, Control or Criterion. A section can override it. |
| `requirement` (on a question) | no | The requirement wording, shown under the question and copied into the Requirement box when a nonconformity is raised. |
| `templates` (pack or question) | no | Extra "Write from template" sentences, listed before the built-in ones. See below. |

### Templates

A template is one sentence pattern for one result. `{name:Prompt}` makes a box labelled Prompt; `{name}` alone reuses a box already defined. These values are filled in automatically: `{ref}` (for example "Clause 8.4.1"), `{question}`, `{auditee}`, `{standard}`, `{date}` and `{docs}` (documents linked to the question). A box named `sample`, `record` or `confirm` starts with the linked documents.

```json
"templates": [
  { "label": "Supplier evaluation sampled", "result": "Conforms", "target": "notes",
    "text": "Sampled {n:How many} supplier evaluations from {list:Which list or system}. All were scored against {criteria:the criteria used}." },
  { "label": "No re-evaluation", "result": "Minor NC",
    "parts": { "req": "{source:Procedure} requires suppliers to be re-evaluated {freq:how often}.",
               "objev": "{record:Record}: {seen:what was seen}.",
               "stmt": "{who:Supplier} was not re-evaluated as required by {source}." } }
]
```

`result` is one of the grades listed above, or `any`. `target` is the box to fill: `notes`, `evidence`, `stmt` (finding statement), `req`, `objev` or `naJust` (not-applicable justification). Without a target, Conforms fills Notes, Not applicable fills the justification and other results fill the statement. Use `parts` to fill several boxes at once. A pack can have up to 50 templates, and each question up to 50.

### Adding requirement text from your own copy of a standard

Under **Audit details**, click **Download requirement text sheet**. Paste the wording from your licensed copy into the Requirement text column, save as CSV UTF-8, and use **Import requirement text**. You can also paste text into a single question with **Edit**. The text is stored in that audit's copy of the pack. **Download this audit's pack** then gives you a pack you can reuse for later audits.

Standards publishers generally forbid posting their text on the internet or an intranet. Keep packs and audit files that contain requirement text private, and don't commit them to a public repository.

The tool checks a pack when you load it and lists any problems.

## Template pack format

A template pack is a JSON file with the Word and Excel templates embedded as base64. The quickest way to see a working one is the starter template pack: **Download the starter pack file** on the Packs page. You don't have to write the JSON by hand: start a suite with the starter pack (or any pack), add your own templates with **Add a client template** and choose to add them to the pack, then **Download** the pack on the Packs page. The format is:

```json
{
  "format": "doc-pack/1",
  "id": "my-suite",
  "name": "My document suite",
  "version": "1.0.0",
  "groups": [{ "id": "org", "name": "The organization", "description": "Who the organization is." }],
  "questions": [
    { "id": "ORG_NAME", "group": "org", "label": "Short name of the organization", "required": true },
    { "id": "WORK_MODEL", "group": "org", "type": "choice", "label": "Where the work is done", "required": true,
      "options": [{ "value": "sites", "label": "At one or more sites" }, { "value": "remote", "label": "Fully remote" }] },
    { "id": "LOCATIONS", "group": "org", "type": "list", "label": "Sites", "showIf": "WORK_MODEL!=remote" }
  ],
  "docGroups": ["Policies"],
  "documents": [
    { "id": "POL", "code": "POL-001", "title": "Quality Policy", "group": "Policies", "showIf": null,
      "kind": "policy", "owner": "{{QMS_LEAD}}", "followUp": "Top management signs and dates the policy.", "file": "<base64 of the .docx>" }
  ]
}
```

Question types are `text` (the default), `longtext`, `list` (one item per line), `date`, `yesno` and `choice`. A `choice` whose option values are hex colour codes is shown as colour swatches, and a `text` question with `"format": "hex"` shows a live colour preview. A `default` can be a value, `"today"`, or `{ "addMonths": ["APPROVAL_DATE", 12] }`. `showIf` on a question or a document uses the same conditions as the templates; hidden questions count as empty.

A document's optional `kind` (`manual`, `policy`, `procedure`, `plan`, `register`, `statement`, `form` or `record`), `owner` and `followUp` feed the After generating checklist and the document register; markers such as `{{QMS_LEAD}}` in them are filled from the answers. Without them, the tool guesses the kind from the title.

A document with a `showIf` can also give `when`, a few words on who it is for, such as `"providers of high-risk AI systems"`; the document list then shows "Not applicable: only for providers of high-risk AI systems." instead of the condition itself.

The tool decides which documents apply from the answers as given, including answers to questions that are now hidden, and fills the documents with those answers left out. A condition that reads a question shown only under another condition should therefore repeat that condition, for example `EU_AI_ACT=yes && EU_FRIA=yes` rather than `EU_FRIA=yes`.

A document's `format` is `docx` (the default) or `xlsx`. Optional pack fields: `auditPack`, the id of the audit pack the suite is audited against (such as `iso-9001-2015`), and `scopeQuestion`, the question that holds the scope statement; Send the list to an audit uses both. Documents and questions with `"custom": true` are client templates added in the tool.

**File names and dates.** Generated files are named `<prefix>-<code> <title>`. A document can set its own pattern in `fileId`, filled from the answers and the document's own version, for organizations whose document IDs work differently: for example `"Quality Policy_POL_{{DOC_PREFIX}}_QAD_QP_{{DOC_VERSION}}"`. Dates are written as 08-Jun-2026. A pack that needs another style adds a `choice` question with the id `DATE_FORMAT` and the values `DD/MM/YYYY`, `MM/DD/YYYY` and `DD-Mon-YYYY`, or sets `dateFormat` to one of them for every suite.

### Accent colour (optional)

The ISO 9001, ISO 27001 and ISO 42001 packs use a plain black style and don't ask for a colour. A pack can still offer one: if the answers include `ACCENT_COLOUR` as a six-digit hex code, or `custom` together with a hex code in `ACCENT_COLOUR_CUSTOM`, the tool recolours three placeholder colours in every template: `3A3F45` (rules, bars and borders), `3A3F46` (accent text such as headings) and `EBECED` (light fills such as table headers). The fill becomes 10% of the chosen colour on white, and the text colour is darkened automatically when the chosen colour is too light to read on white. Templates that don't use these three values are left as they are.

### Template markers

Type markers straight into the Word template. The inserted text takes the formatting of the marker's first character, and any highlight on the marker is removed, so highlighting markers is a handy way to find them.

| Marker | Effect |
|---|---|
| `{{NAME}}` | Inserts the answer. A list is joined as "A and B" or "A, B and C" (with semicolons if an item has a comma). An answer that ends with a full stop, such as "Acme Pvt. Ltd.", gives one full stop where the template has one straight after the marker. |
| `{{LIST:NAME}}` | Repeats the paragraph, such as a bullet, once per list item. `{{LIST:NAME\|lower}}` starts each item with a small letter; `\|asis` keeps it as typed. |
| `{{IF:condition}}` … `{{END}}` | On paragraphs of their own, keep or remove everything between, tables included. Inside a sentence, keep or remove just the words between. |
| `{{ROWIF:condition}}` | Anywhere in a table row: keeps or removes the row. |
| `{{LOGO}}` | The logo, 1 cm high in headers and footers and 2.5 cm elsewhere. |
| `{{ROWLIST:REVISIONS}}` | In a table row: repeats the row once per revision, oldest first. Inside it use `{{REV_DATE}}`, `{{REV_VERSION}}`, `{{REV_NOTE}}`, `{{REV_AUTHOR}}` (prepared by), `{{REV_REVIEWER}}`, `{{REV_APPROVER}}` and `{{REV_APPROVAL_DATE}}`. In draft there is one row, from Document details. |
| `{{DOCVER_ID}}`, `{{DOCDATE_ID}}` | The current version and approval date of the pack's document with that id, such as `{{DOCVER_POL}}`, for master lists. |
| `{{DOC_CREATED}}` | The date of the document's first issue (in draft, the issue date). |

A table of contents gets the document's numbered headings as its content when the document is generated, down to the level its field asks for (`\o "1-2"` or `\o "1-3"`), so it is never blank; Word adds the page numbers when it updates the field.

A condition is `NAME` (has an answer other than no, false, 0, none or n/a), `!NAME`, `NAME=value` or `NAME!=value`, joined with `&&` and `||` (`&&` binds tighter). For a list, `NAME=value` means the list includes the value. Anything inside `{{IF:GUIDE}}` … `{{END}}` is removed from every generated document, so templates can carry notes for whoever edits them.

**Excel templates** use the same markers in cells and in the page header and footer. In a cell, `{{LIST:NAME}}` puts the items on separate lines of the same cell, and `{{ROWIF:condition}}` anywhere in a row removes the whole row when the condition is false; the rows below move up, and formulas, merged cells, dropdowns, conditional formats and the filter move with them. `{{ROWLIST:REVISIONS}}` in a row repeats the row once per revision, as in Word. A sheet named **Template guide** is removed from every generated workbook. A cell that is only a marker becomes text, so formulas that read it as a number should use `VALUE()`.

Template packs aren't part of this repository. If your templates are your own or your firm's work, keep the packs private.

## Built-in packs

| Pack | Content |
|---|---|
| ISO 9001:2015 | 49 questions across clauses 4 to 10; 8.3 can be excluded. |
| ISO/IEC 27001:2022 | 27 questions on clauses 4 to 10 and one per Annex A control (93); each Annex A theme is a scope option. |
| SOC 2 (2017 TSC) | 3 system description questions and all 61 criteria (CC1 to CC9, A1, PI1, C1, P1 to P8), with SOC 2 result names (Exception, Control gap). |

The questions are written in plain words for this tool. They summarise each requirement and don't reproduce the text of ISO standards or the AICPA criteria. To see the exact wording alongside each question, add it from your licensed copy (see above). If you publish your own packs, write them in your own words.

## Bills of materials

- `sbom.cdx.json` is the software bill of materials (CycloneDX 1.7 JSON). It lists every part built into `index.html`, each with a hash: the page and audit side, Home and its pages, the document engine, the document suite pages, the styles and the three built-in checklists. `index.html` bundles no third-party code. The only third-party piece listed is the `cryptography` Python package, which you need only to check signatures.
- `cbom.cdx.json` is the cryptography bill of materials. The tool itself contains no cryptography: it doesn't encrypt, sign or hash anything, and it can't connect to the network. The CBOM records that. For signed releases, it also lists the algorithms and keys used to sign them, with their NIST quantum security levels.
- Both files are regenerated for every release. CycloneDX is one of the formats named in CERT-In's technical guidelines on bills of materials (version 2.0).

## Checking your copy

A signed release includes `release.sig.json` and `release-keys.json`. It is signed twice, over the SHA-384 hash of every file: once with ML-DSA-65, a post-quantum signature (FIPS 204), and once with Ed25519. A copy is genuine only if both signatures are valid.

1. Install Python 3.9 or later, then run `pip install "cryptography>=48"`.
2. Get the two key fingerprints from a source you already trust, such as the maintainer's own website or an email from them. The copies in `release-keys.json` only prove that the files match each other.
3. In the folder with the files, run:

   ```
   python tools/release_sig.py verify . --expect <ML-DSA-65 fingerprint> --expect <Ed25519 fingerprint>
   ```

   To check `index.html` on its own, put it in a folder with `release.sig.json`, `release-keys.json` and `tools/release_sig.py`, and add `--partial`.

## Hosting on GitHub Pages

1. Create a repository and leave its hash algorithm on **SHA-1**, the default. SHA-256 repositories are still a preview, and GitHub Actions steps such as `actions/checkout` older than 6.0.3 can't check them out.
2. Add every file in this folder, including `.nojekyll` and `.gitattributes`. Some file managers hide names that start with a dot. `.gitattributes` stops Git from changing line endings, which would break the hashes and signatures.
3. In the repository settings, open **Pages**, choose **Deploy from a branch**, and pick the main branch and the root folder. You don't need a workflow file.
4. Optionally set a custom subdomain so the tool has its own site address.

GitHub Pages can't add custom response headers, so the security policy lives in a `<meta>` tag at the top of `index.html`. Keep it there if you edit the page.
