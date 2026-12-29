# Architecture
```mermaid
flowchart LR
    A[Gmail read-only API] --> C[Mail parser and rules]
    B[Local MBOX] --> C
    D[Synthetic demo] --> C
    C --> E[(SQLite or in-memory ledger)]
    E --> F[Excel report via XlsxWriter]
```
The Python CLI invokes parsing, deduplication and reporting. SQLite uses account and message ID as a composite key. Demo mode uses an in-memory database and never contacts Gmail. OAuth tokens and exported workbooks live outside the repository. Classification is heuristic, not validated ML. See tracker.py for the concrete interface.
