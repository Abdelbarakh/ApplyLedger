<p align="center"><img src="docs/logo.svg" alt="ApplyLedger logo" width="100"></p>

**[Live project website](https://abdelbarakh.github.io/ApplyLedger/)** · [How it works — 11 languages](docs/HOW_IT_WORKS.md) · [Technical architecture](docs/ARCHITECTURE.md)

# ApplyLedger

Turn German and English application emails into a local Excel tracker. Run a demo, import an MBOX archive, or connect Gmail accounts one at a time. No Telegram, AI provider or GPU required.

<!-- technical-navigation:start -->
**Engineering & technical documentation:** [Architecture & data flow](docs/ARCHITECTURE.md) · [Engineering case study](docs/CASE_STUDY.md) · [Security](docs/SECURITY.md) · [CI & build status](https://github.com/Abdelbarakh/ApplyLedger/actions) · [Tests & verification](#development)
<!-- technical-navigation:end -->

<!-- platform-access:start -->
## Downloads & quick install

[![Windows: Source](docs/platform-badges/windows.svg)](#windows-quick-start) [![Linux: Source](https://img.shields.io/badge/Linux-Source-555555?style=for-the-badge&logo=linux&logoColor=white)](#windows-quick-start) [![macOS: Source](https://img.shields.io/badge/macOS-Source-555555?style=for-the-badge&logo=apple&logoColor=white)](#windows-quick-start) [![CLI: Guide](https://img.shields.io/badge/CLI-Guide-555555?style=for-the-badge&logo=gnubash&logoColor=white)](#windows-quick-start)

- **Desktop:** [Run from source](#windows-quick-start) with Python; Windows, Linux and macOS are source-based targets, not published native installers. Compatibility and test coverage vary by OS.
- **Mobile:** no standalone Android/iOS application is linked.
- **Terminal:** use the project’s documented [CLI commands](#windows-quick-start).

![Google Play: Not listed](https://img.shields.io/badge/Google%20Play-Not%20listed-666666?style=for-the-badge&logo=googleplay&logoColor=white) ![App Store: Not listed](https://img.shields.io/badge/App%20Store-Not%20listed-666666?style=for-the-badge&logo=appstore&logoColor=white)

No verified store listing is linked. Store badges indicate availability status, not download buttons.
<!-- platform-access:end -->

## Windows quick start

Install Python 3.11+ with the Python launcher. Extract the ZIP and open PowerShell in the folder containing tracker.py.

    .\run.ps1 demo

The first run installs dependencies into .venv. If scripts are restricted, use Python directly without changing your execution policy.

    py -3 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe tracker.py demo

Find the new workbook in the printed location under %LOCALAPPDATA%\ApplyLedgerData. Demo records stay separate. On Linux and macOS use python3 in a virtual environment and look in ~/ApplyLedgerData.

## Import without Google Cloud

Export Mail via https://takeout.google.com and extract the archive locally. Use distinct filenames for different accounts.

    .\run.ps1 mbox --file "D:\Mail\personal.mbox" --since 2023-01-01

## Gmail sync

1. Follow the project, API enablement and desktop OAuth client steps in https://developers.google.com/workspace/gmail/api/quickstart/python using your own Google Cloud project. If testing, add each Gmail address as a test user.
2. Run demo once. Save your desktop client download as %LOCALAPPDATA%\ApplyLedgerData\credentials.json outside the code folder.
3. Run each login separately and select the intended account. For one mailbox skip slot 2.

    .\run.ps1 login --slot 1
    .\run.ps1 login --slot 2
    .\run.ps1 sync --since 2023-01-01

Only gmail.readonly is requested. This grants read access to the mailbox. The program searches likely application terms including archived messages, skips drafts, and retrieves matching raw emails into memory. Spam and trash are excluded by default. It sends no email and never changes labels. Repeated syncs list candidates again and skip stored Gmail IDs. If interrupted, rerun sync. To export saved rows without connecting, run .\run.ps1 export.

Optional daily sync via Windows Task Scheduler after interactive login. Set the program to the absolute path of .venv\Scripts\python.exe and arguments to the quoted absolute path of tracker.py followed by sync. Run as the same Windows user. No task is installed automatically. Expired consent may require a new login slot and moving the expired token out of the data directory.

## Reading the report

Bewerbungen groups candidates by account and job ID, falling back to thread or individual message. Verlauf preserves each matched email. Interview-Termine sorts recognized German numeric dates with times, with missing times last. Zusagen lists possible offers. Check Prüfen and open the linked messages before relying on any status. The sender may be a recruiting service. Dates in mail are displayed in Berlin time. Interview times are interpreted as written. Cancellations, alternate dates, forwarded text, replies, shared threads and messages without IDs can lead to incorrect matches. Calendar attachments and PDFs are not interpreted. Importing the same mailbox through both methods can produce duplicates.

Each export creates a new file from the cumulative SQLite ledger. The since date limits new imports only. Existing spreadsheets are untouched and manual edits do not propagate to later exports. Back up your private data separately. Local files including OAuth tokens, subjects, sender names and reports are unencrypted. Keep the data directory private. Never publish your own tokens, mail archives or workbooks.

## Development

Run python -m unittest -v after installing requirements. Tests use synthetic data. To publish a fresh public repository named ApplyLedger, review the eight source files and run .\publish.ps1 with Git and an authenticated GitHub CLI. This optional maintainer command uses a clean staging directory and an explicit file list.

## Recovery status — 29 December 2026

**Work in progress — archival snapshot, not the latest local version.** This is the recovered 14 December 2026 archive. No Git history was present in that archive. The seven original unit tests passed on Linux with Python and XlsxWriter 3.3.5; the synthetic CLI demo generated a workbook. Gmail OAuth and Windows launchers were not exercised. Newer ingestion and ML work remains on the original computer and is not included. No personal data is bundled.

- [Status](STATUS.md) · [Roadmap](ROADMAP.md) · [Architecture](docs/ARCHITECTURE.md) · [Case study](docs/CASE_STUDY.md) · [Security](docs/SECURITY.md)
- [Project website](https://abdelbarakh.github.io/ApplyLedger/)

