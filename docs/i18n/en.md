# ApplyLedger

Work in progress · archive snapshot

Organize application email with read-only Gmail or MBOX import, a local SQLite ledger and Excel reports.

## Problem
Application updates can get lost across long email threads and multiple accounts.

## Solution
Rule-based classification and message deduplication feed an Excel report. No cloud mailbox database.

## Verification
7 original tests passed; synthetic Excel export succeeded. Gmail and Windows are unverified.

## Local walkthrough
Install dependencies, then run the synthetic demo. No real email is required.

`python -m pip install -r requirements.txt`

`python tracker.py demo`

## Limitations & roadmap
Recover the newer local revision; validate OAuth, Windows and classification. No production claim.
