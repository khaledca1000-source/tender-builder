# Tender Builder

A simple, single-user tool for preparing tenders and proposals. You bring in the client's documents and your past proposals, organise everything into numbered sections, write and track each section, and export the finished tender.

## What you can do

- **Create a tender** with its title, client, reference number and submission deadline.
- **Add PDF and Word (.docx) files.** Headings in the file can become sections, with the text under each heading.
- **Organise sections.** Sections are numbered automatically (1, 1.1, 2…). You can drag them into a new order, turn them into sub-sections, and mark each one as Draft, Needs review or Done.
- **Write and edit** with headings, lists, tables, bold, italic and underline.
- **Reuse content.** The Files panel lets you insert pieces of any uploaded file. The Content library keeps answers you use again and again, such as your company profile, CVs or policies.
- **Preview** the tender as pages: a cover, a contents page, then the sections.
- **Export** to Word (.docx) or PDF, or save a backup file you can restore later.

## How to open it

The easiest way is the published version on claude.ai. It needs no installation, and your work saves automatically to your own Claude account.

You can also open `index.html` in any web browser. When you open it that way, your work is saved only in that browser, and you should export a backup file from time to time.

## Good to know

- Pictures inside uploaded files are not brought in yet.
- Scanned PDFs contain no readable text, so the app can't pull anything out of them.
- When you open an exported Word file, Word asks whether to update fields. Say **Yes** and the contents page fills in.

## How it's built (for the curious)

Everything is in one file, `index.html`. It uses these free libraries, loaded from the jsDelivr CDN:

- mammoth (reading Word files)
- pdf.js (reading PDFs)
- docx (creating Word files)
- pdfmake with html-to-pdfmake (creating PDFs)
- DOMPurify (cleaning up pasted and imported text)
