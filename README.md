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

There are two ways to use Tender Builder.

### 1. On your own computer, with no internet and no Claude account (offline version)

1. Download **[Tender-Builder.html](https://github.com/khaledca1000-source/tender-builder/raw/main/offline/Tender-Builder.html)** (about 8 MB).
2. Move it somewhere easy to find, such as your Documents folder or Desktop.
3. Double-click it. It opens in your web browser and works without internet.

Tips:

- Use **Google Chrome** or **Microsoft Edge** on Windows, or **Chrome** or **Safari** on a Mac. If it opens in a different browser, right-click the file, choose **Open with**, and pick one of these.
- Your work saves automatically **on this computer, inside that browser**. Always open the file with the same browser, or your tenders won't show.
- Save a backup now and then: **Export → Backup file**. Keep the backup in a safe place (for example OneDrive, Google Drive or a USB stick). To bring it back, or to move your work to another computer, open the app and add the backup file with **Add files**.
- Clearing your browser's history and site data can delete the saved work, so keep backups.

### 2. Online, on claude.ai

The published version on claude.ai needs no download, and your work saves to your own Claude account.

## Good to know

- Pictures inside uploaded files are not brought in yet.
- Scanned PDFs contain no readable text, so the app can't pull anything out of them.
- When you open an exported Word file, Word asks whether to update fields. Say **Yes** and the contents page fills in.

## How it's built (for the curious)

The app is one file, `index.html`. Online, it loads these free libraries from the jsDelivr CDN:

- mammoth (reading Word files)
- pdf.js (reading PDFs)
- docx (creating Word files)
- pdfmake with html-to-pdfmake (creating PDFs)
- DOMPurify (cleaning up pasted and imported text)

The offline file `offline/Tender-Builder.html` is built from `index.html` by `offline/build.py`, which puts the same library versions and fonts inside the file. After changing `index.html`, run `python3 offline/build.py` to rebuild it. Offline, work is stored in the browser's IndexedDB.
