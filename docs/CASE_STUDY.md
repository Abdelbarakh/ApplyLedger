# Case study
## Problem
Application correspondence is scattered across inboxes and archived messages.
## Approach
A local CLI uses read-only Gmail or MBOX input, rule-based classification, SQLite deduplication, and Excel export. The recovered implementation supports a synthetic demo without a mailbox.
## Contribution
Personal side project developed in an AI-assisted workflow. The exact human/AI authorship split is not independently established by the archive.
## Verification
Seven original unittest cases passed; a synthetic demo produced an XLSX. No real mailbox was accessed during recovery. No accuracy or production claims.
## Trade-offs
Local storage avoids a hosted mailbox database but is unencrypted; regex rules are explainable but can misclassify. The newer local implementation was not available.
