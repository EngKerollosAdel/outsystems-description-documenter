
# Sample OutSystems 11 Documentation Audit Report

> **IMPORTANT:** This is an illustrative report template. Application names, discovered element counts, audit results, and quality scores are fictional. The support classifications shown in the baseline section reflect the current project coverage matrix; they are not results from inspecting the fictional application below.

## 1. Audit Information

| Field | Value |
|---|---|
| Application | Customer Management Application |
| Module | CustomerManagement |
| Platform | OutSystems 11 |
| Platform Version | Not verified in this illustrative example |
| Audit Date | Illustrative only |
| Auditor | Documentation Audit Skill |
| Coverage Register | `references/coverage-matrix.md` |
| Audit Type | Description Documentation Audit |
| Audit Status | Illustrative - Not Executed |

### Audit Scope

The audit evaluates:

- Element discovery.
- Description property support.
- Description read access.
- Description update access.
- Existing description quality.
- Missing descriptions.
- Description improvements.
- Action Flow complexity.
- Documentation change integrity.

The audit does not perform general application refactoring or modify application functionality.

---

## 2. Executive Summary

| Metric | Illustrative Result |
|---|---:|
| Element Types in Central Matrix | 40 |
| Element Types Discovered | 30 |
| Total Elements Discovered | 125 |
| Supported Element Types in Current Matrix | 18 |
| Unverified Element Types in Current Matrix | 22 |
| Elements with Verified Description Support in This Audit | 0 |
| Elements Inspected for Description Quality | 0 |
| Existing Good Descriptions | 0 |
| Missing Descriptions | 0 |
| Descriptions Improved | 0 |
| Elements Requiring Manual Review | 30 |
| Application Logic Changes | 0 |

**Overall Result:** NOT EXECUTED.

No real OutSystems module was inspected for this illustrative report. The support classifications in the central matrix are separate from the results of inspecting this fictional module. No actual Description read access, update access, or documentation quality result is claimed.

---

## 3. Support Classification

Every element type must have one support classification.

| Classification | Definition |
|---|---|
| `SUPPORTED` | Reliable evidence confirms that the exact element type exposes a Description property. |
| `NOT_SUPPORTED` | Reliable evidence confirms that the exact element type does not expose a Description property. |
| `CONDITIONAL` | Support depends on a documented condition or specific context. |
| `VERSION_DEPENDENT` | Support differs between OutSystems 11 versions or releases. |
| `UNVERIFIED` | Available evidence is insufficient to establish support. |

### Classification Rules

1. Do not infer support from similar element types.
2. Do not classify tooling limitations as platform limitations.
3. Do not classify unreadable properties as unsupported.
4. Do not use ODC documentation as proof of OutSystems 11 behavior.
5. Every verified classification must have traceable evidence.
6. An unverified property must not be updated.
7. Keep property support separate from read and update access.
8. Use the exact element names recorded in `references/coverage-matrix.md`.

---

## 4. Description Property Support Coverage

The current central coverage matrix contains 40 baseline element types.

Its current classification totals are:

| Classification | Element Types | Count |
|---|---|---:|
| `SUPPORTED` | Exact element types listed as supported in the central matrix | 18 |
| `NOT_SUPPORTED` | None currently classified | 0 |
| `CONDITIONAL` | None currently classified | 0 |
| `VERSION_DEPENDENT` | None currently classified | 0 |
| `UNVERIFIED` | Exact element types awaiting verification | 22 |
| **Total** | | **40** |

These are central matrix classifications, not results from the fictional module audit.

Always read `references/coverage-matrix.md` for the latest classification and evidence. Do not maintain a separate hardcoded support register in this sample report.

### 4.1 Element Type Coverage Snapshot

The following table uses the current baseline names and classifications. The discovered and inspected counts are fictional placeholders.

| # | Element Type | Support Status | Property Exists | Read Access | Update Access | Discovered | Inspected |
|---:|---|---|---|---|---|---:|---:|
| 1 | Database Entity | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 8 | 0 |
| 2 | Entity Attribute | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 32 | 0 |
| 3 | Static Entity | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 3 | 0 |
| 4 | Static Entity Record | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 12 | 0 |
| 5 | Structure | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 5 | 0 |
| 6 | Structure Attribute | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 18 | 0 |
| 7 | Entity Diagram | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 1 | 0 |
| 8 | Entity Relationship | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 8 | 0 |
| 9 | Application | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 1 | 0 |
| 10 | Module | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 1 | 0 |
| 11 | UI Flow | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 2 | 0 |
| 12 | Theme | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 1 | 0 |
| 13 | Site Property | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 8 | 0 |
| 14 | Client Variable | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 4 | 0 |
| 15 | Role | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 3 | 0 |
| 16 | Resource | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 2 | 0 |
| 17 | Screen | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 5 | 0 |
| 18 | Web Screen | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 2 | 0 |
| 19 | Block | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 4 | 0 |
| 20 | Web Block | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 2 | 0 |
| 21 | Screen Preparation | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 2 | 0 |
| 22 | Screen Action | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 4 | 0 |
| 23 | Action Input Parameter | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 8 | 0 |
| 24 | Action Output Parameter | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 4 | 0 |
| 25 | Local Variable | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 12 | 0 |
| 26 | UI Event | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 2 | 0 |
| 27 | Event Parameter | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 2 | 0 |
| 28 | Server Action | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 8 | 0 |
| 29 | Client Action | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 5 | 0 |
| 30 | Timer | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 2 | 0 |
| 31 | Process | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 1 | 0 |
| 32 | Entry | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 1 | 0 |
| 33 | Execute Process Activity | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 1 | 0 |
| 34 | SQL | `SUPPORTED` | `YES` | `UNKNOWN` | `UNKNOWN` | 1 | 0 |
| 35 | Human Activity | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 2 | 0 |
| 36 | Automatic Activity | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 2 | 0 |
| 37 | Consumed REST API Method | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 2 | 0 |
| 38 | Exposed REST API Method | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 2 | 0 |
| 39 | Consumed SOAP Web Service | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 1 | 0 |
| 40 | Exposed SOAP Web Service | `UNVERIFIED` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | 1 | 0 |

**Important:**

- The support classifications above must remain consistent with the central coverage matrix.
- `Property Exists` uses `YES`, `NO`, or `UNKNOWN`.
- Read and Update Access use `VERIFIED`, `NOT_AVAILABLE`, `BLOCKED`, `UNKNOWN`, or `NOT_APPLICABLE`.
- Discovered and Inspected counts are fictional placeholders.
- Do not interpret `SUPPORTED` as proof that the current inspection tooling can read or update the property.

---

## 5. Property Access Coverage

Property existence and tooling access must be reported independently.

| Access Metric | Count |
|---|---:|
| Element Types with Verified Read Access | 0 |
| Element Types with Read Access Not Available | 0 |
| Element Types with Verified Update Access | 0 |
| Element Types with Update Access Not Available | 0 |
| Element Types with Read Access Blocked | 0 |
| Element Types with Update Access Blocked | 0 |
| Element Types with Unknown Access | 40 |
| Element Types Requiring Manual Verification | 40 |

### Access Result Definitions

| Result | Meaning |
|---|---|
| `VERIFIED` | The operation was verified successfully. |
| `NOT_AVAILABLE` | The operation is unavailable through the inspected tooling interface. |
| `BLOCKED` | An environmental, permission, or tooling limitation prevented verification. |
| `UNKNOWN` | The operation has not been verified. |
| `NOT_APPLICABLE` | The operation does not apply to the verified property status. |

For `Property Exists`, use only:

- `YES`
- `NO`
- `UNKNOWN`

Do not use access values as support classifications.

Do not use `BLOCKED` as a substitute for `NOT_AVAILABLE`.

---

## 6. Description Quality Assessment

Evaluate only descriptions that were successfully read and verified as belonging to supported element types.

### Quality Dimensions

| Dimension | Weight | Assessment |
|---|---:|---|
| Accuracy | 30% | Matches the actual implementation and verified purpose. |
| Clarity | 25% | Understandable to another developer. |
| Relevance | 20% | Explains the element's responsibility. |
| Completeness | 15% | Includes essential context. |
| Conciseness | 10% | Avoids unnecessary wording. |
| **Total** | **100%** | |

### Description Assessment Categories

| Category | Meaning |
|---|---|
| `GOOD` | Accurate, clear, relevant, and sufficiently complete. |
| `NEEDS_IMPROVEMENT` | Existing description is vague, inaccurate, incomplete, or repetitive. |
| `MISSING` | Verified supported property is empty or contains only whitespace. |
| `MANUAL_REVIEW` | Available evidence is insufficient to write a reliable description. |
| `NOT_ASSESSED` | Description could not be inspected or support was not established. |

### Illustrative Assessment Summary

| Category | Count |
|---|---:|
| `GOOD` | 0 |
| `NEEDS_IMPROVEMENT` | 0 |
| `MISSING` | 0 |
| `MANUAL_REVIEW` | 0 |
| `NOT_ASSESSED` | 125 |

No descriptions were assessed in this illustrative report.

### Sample Quality Assessment

**Example element:** `Customer.Email`

| Dimension | Score |
|---|---:|
| Accuracy | 30/30 |
| Clarity | 24/25 |
| Relevance | 20/20 |
| Completeness | 13/15 |
| Conciseness | 9/10 |
| **Total** | **96/100** |

**Illustrative Description:**

> Stores the customer's email address used for communication and customer identification where applicable.

This example score is illustrative only and does not represent an actual module assessment.

---

## 7. Data Model Documentation Coverage

Data model coverage must be reported separately because Entity descriptions alone do not provide sufficient documentation of the database schema.

| Data Model Element | Discovered | Description Supported | Inspected | Missing Descriptions | Improved |
|---|---:|---:|---:|---:|---:|
| Database Entities | 8 | 0 | 0 | 0 | 0 |
| Entity Attributes | 32 | 32 | 0 | 0 | 0 |
| Static Entities | 3 | 3 | 0 | 0 | 0 |
| Static Entity Records | 12 | 0 | 0 | 0 | 0 |
| Structures | 5 | 5 | 0 | 0 | 0 |
| Structure Attributes | 18 | 18 | 0 | 0 | 0 |
| Entity Diagrams | 1 | 0 | 0 | 0 | 0 |
| Entity Relationships | 8 | 0 | 0 | 0 | 0 |

All figures are fictional placeholders. The Description Supported column reflects the current baseline classification for the corresponding element type, not successful inspection or update access in this fictional module.

### Data Model Documentation Rules

- Each Entity must have its own meaningful description where supported.
- Each Entity Attribute must be assessed independently.
- Each Structure must have its own meaningful description where supported.
- Each Structure Attribute must be assessed independently.
- Static Entity Records must be assessed separately from their parent Static Entity.
- Entity Relationships and Entity Diagrams must be verified independently.
- Do not assume that a parent element's Description support applies to child elements.

---

## 8. Other Element Category Coverage

Report actual discovery and inspection separately for each category.

| Category | Discovered | Inspected | Missing Descriptions | Improved Descriptions | Manual Review |
|---|---:|---:|---:|---:|---:|
| Application and Module | 2 | 0 | 0 | 0 | 2 |
| UI Flows | 2 | 0 | 0 | 0 | 2 |
| Screens and Web Screens | 7 | 0 | 0 | 0 | 7 |
| Blocks and Web Blocks | 6 | 0 | 0 | 0 | 6 |
| Themes | 1 | 0 | 0 | 0 | 1 |
| Site Properties | 8 | 0 | 0 | 0 | 8 |
| Client Variables | 4 | 0 | 0 | 0 | 4 |
| Roles | 3 | 0 | 0 | 0 | 3 |
| Resources | 2 | 0 | 0 | 0 | 2 |
| Actions and Parameters | 29 | 0 | 0 | 0 | 29 |
| Timers | 2 | 0 | 0 | 0 | 2 |
| Processes and Activities | 5 | 0 | 0 | 0 | 5 |
| SQL | 1 | 0 | 0 | 0 | 1 |
| REST and SOAP Integrations | 6 | 0 | 0 | 0 | 6 |

All figures are fictional placeholders. Category totals may overlap depending on the reporting design and must not be summed as unique elements without deduplication.

---

## 9. Action Flow Complexity Analysis

Action documentation and internal Action Flow comments must be evaluated separately.

### Complexity Indicators

- Node count.
- Branch count.
- Nested conditions.
- Loops and nested loops.
- Data transformations.
- Integration calls.
- Exception handling.
- Transaction-sensitive processing.
- Order-dependent operations.
- Multiple responsibilities.

### Long Flow Indicators

| Flow Type | Long Flow Threshold |
|---|---:|
| Preparation | More than 20 nodes |
| Screen Action | More than 20 nodes |
| Other Actions | More than 40 nodes |

These thresholds are maintainability indicators, not automatic instructions to add comments.

Official reference:

https://success.outsystems.com/documentation/11/monitoring_and_troubleshooting_apps/manage_technical_debt/code_analysis_patterns/

Verify applicability for the inspected OutSystems 11 version.

### Illustrative Action Analysis

| Action | Node Count | Logical Complexity | Classification | Comments Required |
|---|---:|---|---|---|
| GetCustomerById | 8 | Low | Simple | No |
| CalculateInvoiceTotal | 28 | Moderate | Moderate | Review |
| ProcessInvoiceApproval | 48 | High | Complex | Yes |
| SynchronizeExternalInvoices | 55 | High | Complex | Yes |

These are fictional examples, not measured module results.

### Comment Assessment

For each Action, record:

- Why the logic is non-obvious.
- Which part needs explanation.
- Whether existing comments are sufficient.
- Whether new comments are necessary.
- Whether a refactoring observation should be reported.

Do not comment every node.

---

## 10. Documentation Changes

Record actual changes only after successful save and verification.

| Element | Element Type | Previous Description | New Description | Change Result |
|---|---|---|---|---|
| Customer | Database Entity | Not assessed | Not assessed | NOT EXECUTED |
| Customer.Email | Entity Attribute | Not assessed | Not assessed | NOT EXECUTED |
| CustomerSummary | Structure | Not assessed | Not assessed | NOT EXECUTED |
| MaxRetryCount | Site Property | Not assessed | Not assessed | NOT EXECUTED |

### Change Result Values

- `CREATED`
- `UPDATED`
- `PRESERVED`
- `SKIPPED`
- `FAILED`
- `MANUAL_REVIEW`
- `NOT_EXECUTED`

Never report a change as `CREATED` or `UPDATED` unless the saved result has been verified.

---

## 11. Action Flow Comment Changes

| Action | Comment Location | Comment Purpose | Change Result |
|---|---|---|---|
| ProcessInvoiceApproval | Approval decision section | Explain a non-obvious approval rule | NOT EXECUTED |
| SynchronizeExternalInvoices | Retry handling section | Explain the retry decision | NOT EXECUTED |

Do not add comments unless the implementation provides sufficient evidence.

---

## 12. Findings and Recommendations

Classify findings by priority.

| Priority | Meaning |
|---|---|
| `CRITICAL` | A documentation or metadata issue that could lead to a serious misunderstanding or unsafe change. |
| `HIGH` | Important missing or incorrect documentation affecting maintainability. |
| `MEDIUM` | Documentation improvement that would improve understanding. |
| `LOW` | Minor consistency or wording improvement. |
| `INFO` | Observation or non-actionable note. |

### Finding Template

**Finding ID:** DOC-001

**Element:** `Customer.Email`

**Element Type:** Entity Attribute

**Support Status:** `SUPPORTED`

**Property Exists:** `YES`

**Read Access:** `UNKNOWN`

**Update Access:** `UNKNOWN`

**Priority:** `INFO`

**Finding:**

The element type is classified as supported in the central coverage matrix, but read and update access have not been verified for this inspection.

**Evidence:**

No module-specific verification evidence has been recorded.

**Recommendation:**

Inspect the exact element in OutSystems 11 and record the read and update access results separately.

**Action Status:** `NOT_EXECUTED`

---

## 13. Exclusions and Limitations

Always record:

- Element types that could not be discovered.
- Element types absent from the inspection interface.
- Properties that could not be read.
- Properties that could not be updated.
- Unverified support classifications.
- Elements requiring manual review.
- Missing official evidence.
- OutSystems version uncertainty.
- Incomplete Action Flow inspection.
- Metadata integrity checks that could not be completed.

Do not interpret an unavailable inspection method as proof that a platform property does not exist.

---

## 14. Metadata Integrity and Safety Validation

After documentation updates, verify that only authorized documentation properties changed.

| Validation | Expected Result |
|---|---|
| Element names | Unchanged |
| Element identifiers | Unchanged |
| Data types | Unchanged |
| Entity relationships | Unchanged |
| Default values | Unchanged |
| Site Property values | Unchanged |
| Client Variable values | Unchanged |
| Role permissions | Unchanged |
| Theme configuration | Unchanged |
| UI Flow structure | Unchanged |
| Action Flow logic | Unchanged |
| Integration configuration | Unchanged |
| Authorized Description properties | Only intended updates |
| Authorized Action Flow comments | Only intended additions |

If a check cannot be performed, mark it `NOT_VERIFIED` instead of claiming success.

---

## 15. Final Completion Checklist

### Discovery

- [ ] Central coverage matrix loaded.
- [ ] All applicable element types discovered.
- [ ] Additional discovered types identified.
- [ ] Missing element categories reported.

### Description Support

- [ ] Exact element types verified.
- [ ] All five support classifications applied correctly.
- [ ] Property existence verified independently.
- [ ] Read access verified independently.
- [ ] Update access verified independently.
- [ ] Evidence recorded for every verified classification.
- [ ] Unverified types remain visible.

### Documentation

- [ ] All accessible supported descriptions inspected.
- [ ] Missing descriptions identified.
- [ ] Weak descriptions assessed.
- [ ] Good descriptions preserved.
- [ ] Descriptions updated only when authorized.
- [ ] Data model coverage assessed independently.
- [ ] Configuration and UI categories assessed.
- [ ] Integration documentation assessed.

### Action Flows

- [ ] Relevant Actions inspected.
- [ ] Node counts recorded where available.
- [ ] Logical complexity assessed.
- [ ] Long-flow indicators evaluated.
- [ ] Comments added only where justified.
- [ ] Refactoring observations reported separately.

### Safety

- [ ] No business logic intentionally modified.
- [ ] No element names or identifiers modified.
- [ ] No data types or relationships modified.
- [ ] No configuration values modified.
- [ ] No permissions or security settings modified.
- [ ] Metadata integrity verified or limitations recorded.

### Reporting

- [ ] Actual counts reported.
- [ ] Coverage and access metrics separated.
- [ ] Quality assessment reported.
- [ ] Evidence references included.
- [ ] Limitations documented.
- [ ] Unverified items clearly identified.

---

## 16. Audit Sign-Off

| Field | Value |
|---|---|
| Audit Execution Status | NOT EXECUTED |
| Description Support Verified in This Audit | No |
| Documentation Updates Applied | No |
| Action Flow Comments Applied | No |
| Metadata Integrity Verified | No |
| Manual Review Required | Yes |
| Final Approval | Pending |

**Final Note:**

This sample report defines the expected reporting structure. Replace fictional application details, counts, and audit results with actual evidence collected from the inspected OutSystems 11 module.

Always use the current `references/coverage-matrix.md` as the source of truth for element types and support classifications.

Never report complete coverage, successful updates, or verified platform support without corresponding evidence.
