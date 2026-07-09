# Enterprise Mainframe Workflow Automation

## Project Overview

This project is a portfolio-safe Python implementation of a multi-step enterprise workflow involving email-based identifier extraction, client report processing, fuzzy matching, configuration updates, mainframe-compatible file generation, file transfer, and downstream mainframe update processing.

The project is based on an enterprise automation workflow that originally interacts with systems such as Microsoft Outlook, internal client reports, FTP infrastructure, and mainframe environments.

The public implementation will reproduce the workflow behavior and engineering challenges using only synthetic data, fictional systems, local adapters, and original code.

No proprietary source code, credentials, internal server addresses, production datasets, company-specific identifiers, or confidential business data will be included.

---

## Original Workflow Understanding

The workflow consists of nine major stages.

### 1. Team Assignment Configuration

A configuration file maintains information required for workflow processing.

Typical information includes:

- client or account name
- case number
- business analyst
- developer
- group or team assignment

This configuration provides the initial client context used by later workflow stages.

### 2. Sender Identifier Extraction

The workflow processes messages from a designated mailbox location.

Relevant messages are identified according to workflow rules.

Sender identifiers are extracted from eligible messages and stored for downstream processing.

The portfolio implementation will use a synthetic local mailbox data source instead of connecting to Microsoft Outlook.

### 3. New Identifier Checkpoint

Extracted sender identifiers are compared with previously processed state.

If no new identifiers are found, the workflow stops successfully.

If new identifiers exist, processing continues.

This checkpoint prevents unnecessary downstream processing.

### 4. Client Report Retrieval

The workflow obtains the latest client report used for sender-to-client mapping.

The original process includes manual interaction with an enterprise reporting system.

The portfolio implementation will use synthetic local report files.

### 5. Sender-to-Client Matching

Sender records are mapped to eligible client records.

The matching process includes:

- text normalization
- removal of irrelevant naming variations
- client eligibility filtering
- fuzzy name comparison
- deterministic match selection
- handling of unmatched or ambiguous records

The output of this stage is a structured collection of match results.

### 6. Configuration Update

Successfully matched sender identifiers are added to the workflow configuration data.

The portfolio implementation will update a synthetic local configuration store.

Updates must be deterministic, auditable, and safe to repeat.

### 7. Mainframe Artifact Generation

The workflow generates two mainframe-compatible files for downstream processing.

The portfolio implementation will model these outputs as deterministic fixed-width artifacts.

Artifact generation will include:

- structured record formatting
- field validation
- deterministic file naming
- output directory management
- generation result tracking
- failure isolation where appropriate

All dataset names, identifiers, and record values will be fictional.

### 8. File Transfer

Generated artifacts are transferred to a downstream environment.

The original workflow uses enterprise file-transfer infrastructure.

The portfolio implementation will define a transfer abstraction and provide a local synthetic transfer adapter.

No real FTP server, credentials, network addresses, or enterprise infrastructure will be used.

### 9. Mainframe Update Processing

Transferred artifacts are used by downstream mainframe processing to update two logical data stores or tables.

The portfolio implementation will simulate these operations locally.

The simulation will produce structured processing results and audit records.

No production mainframe connection or proprietary update logic will be included.

