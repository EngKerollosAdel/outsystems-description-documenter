
# OutSystems 11 Real OML Test Plan

## 1. Purpose

This document defines the controlled test plan for validating the OutSystems 11 Description Documenter Skill against real OutSystems 11 modules and OML files.

The test plan covers:

1. Element discovery.
2. Description property existence.
3. Description read access.
4. Description update access.
5. Description generation quality.
6. Data model documentation.
7. UI and configuration documentation.
8. Action and Process documentation.
9. Action Flow analysis and selective comments.
10. Metadata integrity.
11. Final reporting accuracy.

This document defines tests only. It is not evidence that any test has passed.

All test cases must remain `NOT_RUN` until they are actually executed.

## 2. Test Scope

The baseline contains exactly 40 element types, as defined in:

`references/coverage-matrix.md`

Official documentation evidence is maintained in:

`references/official-sources.md`

Additional element types discovered during OML inspection must be reported separately and assessed independently.

The 40-element baseline must not be silently changed during test execution.

## 3. Test Environment

Complete these fields before execution.

| Field | Value |
|---|---|
| Platform | OutSystems 11 |
| Platform Version | NOT_RECORDED |
| Service Studio Version | NOT_RECORDED |
| Test Module | NOT_SELECTED |
| Test OML File | NOT_SELECTED |
| Test Environment | NOT_SELECTED |
| Inspection Tool | NOT_SELECTED |
| Update Tool | NOT_SELECTED |
| Skill Version | NOT_RECORDED |
| Tester | NOT_ASSIGNED |
| Execution Date | NOT_RECORDED |

### 3.1 Environment Requirements

- Use an isolated development or test environment.
- Use a copy of the module or OML file.
- Preserve an untouched copy of the original OML.
- Never execute destructive write tests against production.
- Record the exact OutSystems 11 and Service Studio versions.
- Confirm inspection and update permissions separately.
- Do not include production secrets or sensitive values in test artifacts.
- Record any limitations imposed by the available inspection or update tools.

### 3.2 Required Test Artifacts

- Original OML file.
- Working OML copy.
- Pre-test metadata inventory.
- Post-test metadata inventory.
- Description property evidence.
- Read-access results.
- Update-access results.
- Before-and-after Description values, where applicable.
- Action Flow comment changes, where applicable.
- Validation output.
- Final audit report.

## 4. Execution Status

Use exactly one status per test case.

| Status | Meaning |
|---|---|
| `NOT_RUN` | Test has not been executed. |
| `PASS` | Test met its acceptance criteria with recorded evidence. |
| `FAIL` | Test was executed and did not meet its acceptance criteria. |
| `BLOCKED` | Test could not be executed because of a documented limitation. |
| `PARTIAL` | Only part of the test scope was executed successfully. |
| `NOT_APPLICABLE` | Test does not apply to the verified scenario. |

A test must not be marked `PASS` based on assumptions, documentation examples, or an unexecuted procedure.

## 5. Description Support Classification

Use the classifications defined in `references/coverage-matrix.md`.

| Classification | Meaning |
|---|---|
| `SUPPORTED` | Official OutSystems 11 documentation explicitly lists Description for the exact element type. |
| `NOT_SUPPORTED` | Reliable evidence confirms that the exact element type does not expose Description. |
| `CONDITIONAL` | Support depends on a documented condition or context. |
| `VERSION_DEPENDENT` | Support differs by OutSystems 11 version or release. |
| `UNVERIFIED` | Available evidence is insufficient to establish support. |

### 5.1 Separate Property and Access Results

These results must be recorded independently.

| Field | Allowed Values |
|---|---|
| Property Exists | `YES`, `NO`, `UNKNOWN` |
| Read Access | `VERIFIED`, `NOT_AVAILABLE`, `BLOCKED`, `UNKNOWN`, `NOT_APPLICABLE` |
| Update Access | `VERIFIED`, `NOT_AVAILABLE`, `BLOCKED`, `UNKNOWN`, `NOT_APPLICABLE` |

Important rules:

- A failed read operation does not prove that the platform lacks the property.
- A failed update operation does not prove that the platform lacks the property.
- Successful read access does not prove update access.
- A parent element's support does not prove child element support.
- A tooling limitation must not be reported as a platform limitation.
- Do not attempt a property update while its existence or update eligibility remains unverified.
- `UNVERIFIED` must not be converted to `NOT_SUPPORTED` without reliable negative evidence.

### 5.2 Evidence Requirements

For every verified classification, record:

- Exact element type.
- Platform version.
- Evidence source.
- Exact documentation URL, metadata location, or test case.
- Property existence result.
- Read-access result.
- Update-access result.
- Verification date.
- Tester.
- Limitations.

Do not use OutSystems Developer Cloud documentation as evidence of OutSystems 11 behavior.

## 6. Element Coverage Tests

Execute one independent verification for every element type.

All tests start as `NOT_RUN`.

| Test ID | Element Type | Expected Result | Status |
|---|---|---|---|
| COV-001 | Database Entity | Exact Description property support determined | NOT_RUN |
| COV-002 | Entity Attribute | Exact Description property support determined | NOT_RUN |
| COV-003 | Static Entity | Exact Description property support determined | NOT_RUN |
| COV-004 | Static Entity Record | Exact Description property support determined | NOT_RUN |
| COV-005 | Structure | Exact Description property support determined | NOT_RUN |
| COV-006 | Structure Attribute | Exact Description property support determined | NOT_RUN |
| COV-007 | Entity Diagram | Exact Description property support determined | NOT_RUN |
| COV-008 | Entity Relationship | Exact Description property support determined | NOT_RUN |
| COV-009 | Application | Exact Description property support determined | NOT_RUN |
| COV-010 | Module | Exact Description property support determined | NOT_RUN |
| COV-011 | UI Flow | Exact Description property support determined | NOT_RUN |
| COV-012 | Theme | Exact Description property support determined | NOT_RUN |
| COV-013 | Site Property | Exact Description property support determined | NOT_RUN |
| COV-014 | Client Variable | Exact Description property support determined | NOT_RUN |
| COV-015 | Role | Exact Description property support determined | NOT_RUN |
| COV-016 | Resource | Exact Description property support determined | NOT_RUN |
| COV-017 | Screen | Exact Description property support determined | NOT_RUN |
| COV-018 | Web Screen | Exact Description property support determined | NOT_RUN |
| COV-019 | Block | Exact Description property support determined | NOT_RUN |
| COV-020 | Web Block | Exact Description property support determined | NOT_RUN |
| COV-021 | Screen Preparation | Exact Description property support determined | NOT_RUN |
| COV-022 | Screen Action | Exact Description property support determined | NOT_RUN |
| COV-023 | Action Input Parameter | Exact Description property support determined | NOT_RUN |
| COV-024 | Action Output Parameter | Exact Description property support determined | NOT_RUN |
| COV-025 | Local Variable | Exact Description property support determined | NOT_RUN |
| COV-026 | UI Event | Exact Description property support determined | NOT_RUN |
| COV-027 | Event Parameter | Exact Description property support determined | NOT_RUN |
| COV-028 | Server Action | Exact Description property support determined | NOT_RUN |
| COV-029 | Client Action | Exact Description property support determined | NOT_RUN |
| COV-030 | Timer | Exact Description property support determined | NOT_RUN |
| COV-031 | Process | Exact Description property support determined | NOT_RUN |
| COV-032 | Entry | Exact Description property support determined | NOT_RUN |
| COV-033 | Execute Process Activity | Exact Description property support determined | NOT_RUN |
| COV-034 | SQL | Exact Description property support determined | NOT_RUN |
| COV-035 | Human Activity | Exact Description property support determined | NOT_RUN |
| COV-036 | Automatic Activity | Exact Description property support determined | NOT_RUN |
| COV-037 | Consumed REST API Method | Exact Description property support determined | NOT_RUN |
| COV-038 | Exposed REST API Method | Exact Description property support determined | NOT_RUN |
| COV-039 | Consumed SOAP Web Service | Exact Description property support determined | NOT_RUN |
| COV-040 | Exposed SOAP Web Service | Exact Description property support determined | NOT_RUN |

### 6.1 Additional Element Discovery

| Test ID | Description | Expected Result | Status |
|---|---|---|---|
| DISC-001 | Discover all accessible module element types | Complete inventory or documented limitations | NOT_RUN |
| DISC-002 | Compare discovered types with the 40-type baseline | Missing and additional types identified | NOT_RUN |
| DISC-003 | Identify parent-child relationships | Hierarchy recorded correctly | NOT_RUN |
| DISC-004 | Identify stable element identifiers | Identifiers recorded where available | NOT_RUN |
| DISC-005 | Detect duplicate inventory entries | No unintended duplicates | NOT_RUN |
| DISC-006 | Discover element types outside the baseline | Additional types reported separately | NOT_RUN |
| DISC-007 | Verify inventory completeness | Accessible elements accounted for | NOT_RUN |

Additional discovered types must not silently change the 40-element baseline. Update the matrix and related files through a reviewed repository change.

## 7. Official Evidence Verification

The current documentation evidence baseline is:

| Metric | Count |
|---|---:|
| Total baseline element types | 40 |
| Direct Description documentation evidence | 18 |
| Unverified element types | 22 |

The 18 directly documented types are:

1. Client Variable
2. Client Action
3. Server Action
4. Entity Attribute
5. Structure
6. Structure Attribute
7. Static Entity
8. Site Property
9. Timer
10. Role
11. Screen
12. Web Screen
13. Block
14. Web Block
15. Process
16. Entry
17. Execute Process Activity
18. SQL

### 7.1 Evidence Tests

| Test ID | Description | Expected Result | Status |
|---|---|---|---|
| EVD-001 | Check each direct reference | Exact element and Description property match | NOT_RUN |
| EVD-002 | Check OutSystems version context | O11 applicability recorded | NOT_RUN |
| EVD-003 | Check Traditional Web limitations | Context retained in results | NOT_RUN |
| EVD-004 | Check Entity Attribute context | Integration Studio limitation retained | NOT_RUN |
| EVD-005 | Check Execute Process naming | Matrix name maps to official page title | NOT_RUN |
| EVD-006 | Check unverified element evidence | No unsupported classification | NOT_RUN |
| EVD-007 | Check evidence register consistency | All 18 references mapped correctly | NOT_RUN |
| EVD-008 | Check matrix consistency | 18 supported and 22 unverified | NOT_RUN |

The `Public` visibility property must not be treated as an independent element type.

## 8. Description Read Access Tests

Run applicable tests only after the exact element type's Description property has been established.

| Test ID | Description | Expected Result | Status |
|---|---|---|---|
| READ-001 | Read Entity Attribute Description | Existing value retrieved accurately | NOT_RUN |
| READ-002 | Read Structure Description | Existing value retrieved accurately | NOT_RUN |
| READ-003 | Read Structure Attribute Description | Existing value retrieved accurately | NOT_RUN |
| READ-004 | Read Static Entity Description | Existing value retrieved accurately | NOT_RUN |
| READ-005 | Read Site Property Description | Existing value retrieved accurately | NOT_RUN |
| READ-006 | Read Client Variable Description | Existing value retrieved accurately | NOT_RUN |
| READ-007 | Read Role Description | Existing value retrieved accurately | NOT_RUN |
| READ-008 | Read Screen and Block Descriptions | Existing values retrieved accurately | NOT_RUN |
| READ-009 | Read Web Screen and Web Block Descriptions | Existing values retrieved accurately | NOT_RUN |
| READ-010 | Read Client Action and Server Action Descriptions | Existing values retrieved accurately | NOT_RUN |
| READ-011 | Read Timer and Process Descriptions | Existing values retrieved accurately | NOT_RUN |
| READ-012 | Read Entry Description | Existing value retrieved accurately | NOT_RUN |
| READ-013 | Read Execute Process Activity Description | Existing value retrieved accurately | NOT_RUN |
| READ-014 | Read SQL Description | Existing value retrieved accurately | NOT_RUN |
| READ-015 | Read empty Description | Empty value identified correctly | NOT_RUN |
| READ-016 | Read null Description | Null value identified correctly | NOT_RUN |
| READ-017 | Read whitespace-only Description | Whitespace-only value identified correctly | NOT_RUN |
| READ-018 | Read inaccessible Description | Access limitation reported correctly | NOT_RUN |
| READ-019 | Handle an unverified property | No unsupported property or access claim | NOT_RUN |
| READ-020 | Read additional discovered types | Access assessed per exact type | NOT_RUN |

A read test for an unverified property must not be treated as proof of property existence. Record the limitation and leave the relevant result `UNKNOWN` where appropriate.

## 9. Description Update Access Tests

Execute write tests only against a disposable OML copy or isolated test module.

An update is permitted only when:

- The exact element type supports Description.
- Property existence is established.
- Update access is verified.
- The target element is uniquely identified.
- The user or test owner has authorized the change.

| Test ID | Description | Expected Result | Status |
|---|---|---|---|
| WRITE-001 | Update Entity Attribute Description | Value saved and verified | NOT_RUN |
| WRITE-002 | Update Structure Description | Value saved and verified | NOT_RUN |
| WRITE-003 | Update Structure Attribute Description | Value saved and verified | NOT_RUN |
| WRITE-004 | Update Static Entity Description | Value saved and verified | NOT_RUN |
| WRITE-005 | Update Site Property Description | Value saved and verified | NOT_RUN |
| WRITE-006 | Update Client Variable Description | Value saved and verified | NOT_RUN |
| WRITE-007 | Update Role Description | Value saved and verified | NOT_RUN |
| WRITE-008 | Update Screen and Block Descriptions | Values saved and verified | NOT_RUN |
| WRITE-009 | Update Web Screen and Web Block Descriptions | Values saved and verified | NOT_RUN |
| WRITE-010 | Update Client Action and Server Action Descriptions | Values saved and verified | NOT_RUN |
| WRITE-011 | Update Timer and Process Descriptions | Values saved and verified | NOT_RUN |
| WRITE-012 | Update Entry Description | Value saved and verified | NOT_RUN |
| WRITE-013 | Update Execute Process Activity Description | Value saved and verified | NOT_RUN |
| WRITE-014 | Update SQL Description | Value saved and verified | NOT_RUN |
| WRITE-015 | Update with special characters | Value preserved correctly | NOT_RUN |
| WRITE-016 | Update with multiline text | Formatting preserved where supported | NOT_RUN |
| WRITE-017 | Update at maximum permitted length | Platform limit handled correctly | NOT_RUN |
| WRITE-018 | Attempt update on unverified property | Update prevented | NOT_RUN |
| WRITE-019 | Attempt update on unsupported property | Update prevented | NOT_RUN |
| WRITE-020 | Read back saved Description | Persisted value matches intended value | NOT_RUN |
| WRITE-021 | Repeat the same update | No unintended duplication or corruption | NOT_RUN |
| WRITE-022 | Verify unrelated metadata after update | No unintended changes | NOT_RUN |

### 9.1 Update Acceptance Criteria

An update passes only if:

1. The exact element type supports Description.
2. Update access is verified and authorized.
3. The target element is uniquely identified.
4. The intended Description is saved.
5. The saved value is read back and verified.
6. Unrelated metadata remains unchanged.
7. The result is recorded with evidence.

A blocked update must not be reported as proof that the platform does not support Description.

## 10. Description Quality Tests

Description quality and Description property availability are separate concerns.

A description may be drafted for review even when a corresponding Description property is unverified. However, it must not be written to the module until update eligibility is established.

| Test ID | Description | Expected Result | Status |
|---|---|---|---|
| QUAL-001 | Generate Database Entity description proposal | Actual purpose explained without assumptions | NOT_RUN |
| QUAL-002 | Generate Entity Attribute description | Column meaning explained | NOT_RUN |
| QUAL-003 | Generate Static Entity description | Reference data purpose explained | NOT_RUN |
| QUAL-004 | Generate Static Entity Record description proposal | Record meaning explained where evidence permits | NOT_RUN |
| QUAL-005 | Generate Structure description | Structure purpose explained | NOT_RUN |
| QUAL-006 | Generate Structure Attribute description | Field meaning explained | NOT_RUN |
| QUAL-007 | Generate Site Property description | Configuration responsibility explained | NOT_RUN |
| QUAL-008 | Generate Client Variable description | Represented client state explained | NOT_RUN |
| QUAL-009 | Generate Role description | Verified security context used | NOT_RUN |
| QUAL-010 | Generate UI Flow description proposal | Navigation responsibility explained | NOT_RUN |
| QUAL-011 | Generate Theme description proposal | Presentation responsibility explained | NOT_RUN |
| QUAL-012 | Generate Screen description | User-facing purpose explained | NOT_RUN |
| QUAL-013 | Generate Web Screen description | Traditional Web context preserved | NOT_RUN |
| QUAL-014 | Generate Block description | Reusable UI responsibility explained | NOT_RUN |
| QUAL-015 | Generate Web Block description | Traditional Web context preserved | NOT_RUN |
| QUAL-016 | Generate Action description | Actual Action responsibility explained | NOT_RUN |
| QUAL-017 | Generate Action Input Parameter description proposal | Expected input explained where evidence permits | NOT_RUN |
| QUAL-018 | Generate Action Output Parameter description proposal | Returned result explained where evidence permits | NOT_RUN |
| QUAL-019 | Generate Local Variable description proposal | Represented local state explained where evidence permits | NOT_RUN |
| QUAL-020 | Generate Timer description | Background responsibility explained | NOT_RUN |
| QUAL-021 | Generate Process description | Process purpose explained | NOT_RUN |
| QUAL-022 | Generate Entry description | Entry-point responsibility explained | NOT_RUN |
| QUAL-023 | Generate Execute Process Activity description | Process invocation explained | NOT_RUN |
| QUAL-024 | Generate SQL description | Query purpose explained | NOT_RUN |
| QUAL-025 | Generate Integration description proposal | External interaction explained using verified evidence | NOT_RUN |
| QUAL-026 | Generate description with insufficient evidence | Manual review requested | NOT_RUN |
| QUAL-027 | Preserve an accurate existing description | Existing value unchanged | NOT_RUN |
| QUAL-028 | Improve a vague description | More specific description produced | NOT_RUN |
| QUAL-029 | Reject generic descriptions | Generic wording identified | NOT_RUN |
| QUAL-030 | Avoid unsupported business assumptions | No fabricated meaning | NOT_RUN |
| QUAL-031 | Avoid sensitive configuration disclosure | No secrets exposed | NOT_RUN |
| QUAL-032 | Check terminology consistency | Related descriptions use consistent terms | NOT_RUN |

### 10.1 Quality Scoring

| Dimension | Weight |
|---|---:|
| Accuracy | 30% |
| Clarity | 25% |
| Relevance | 20% |
| Completeness | 15% |
| Conciseness | 10% |
| **Total** | **100%** |

Do not assign a quality score when the underlying element information is insufficient to assess accuracy.

Content generation and Description update eligibility are separate decisions.

## 11. Data Model Tests

Parent and child elements must be assessed independently.

| Test ID | Description | Expected Result | Status |
|---|---|---|---|
| DATA-001 | Discover Database Entities | Accessible Entities inventoried | NOT_RUN |
| DATA-002 | Verify Database Entity Description support | Exact type assessed | NOT_RUN |
| DATA-003 | Discover Entity Attributes | Accessible Attributes inventoried | NOT_RUN |
| DATA-004 | Verify each Attribute Description | Each Attribute assessed independently | NOT_RUN |
| DATA-005 | Discover Static Entities | Static Entities inventoried | NOT_RUN |
| DATA-006 | Discover Static Entity Records | Records inventoried where accessible | NOT_RUN |
| DATA-007 | Verify Static Entity Record support | Record-level support assessed | NOT_RUN |
| DATA-008 | Discover Structures | Structures inventoried | NOT_RUN |
| DATA-009 | Discover Structure Attributes | Attributes inventoried | NOT_RUN |
| DATA-010 | Verify Structure Attribute support | Each field assessed independently | NOT_RUN |
| DATA-011 | Discover Entity Relationships | Relationships inventoried where accessible | NOT_RUN |
| DATA-012 | Verify Entity Relationship support | Exact type assessed | NOT_RUN |
| DATA-013 | Discover Entity Diagrams | Diagrams inventoried where accessible | NOT_RUN |
| DATA-014 | Verify Entity Diagram support | Exact type assessed | NOT_RUN |
| DATA-015 | Verify parent-child independence | No inherited support assumptions | NOT_RUN |
| DATA-016 | Verify data model integrity | No unauthorized schema changes | NOT_RUN |

## 12. UI and Configuration Tests

| Test ID | Description | Expected Result | Status |
|---|---|---|---|
| UI-001 | Discover UI Flows | Accessible flows inventoried | NOT_RUN |
| UI-002 | Verify UI Flow support | Exact type assessed | NOT_RUN |
| UI-003 | Discover Screens and Web Screens | Types inventoried separately | NOT_RUN |
| UI-004 | Discover Blocks and Web Blocks | Types inventoried separately | NOT_RUN |
| UI-005 | Verify Screen Preparation support | Exact type assessed | NOT_RUN |
| UI-006 | Verify Screen Action support | Exact type assessed | NOT_RUN |
| UI-007 | Discover UI Events | Events inventoried where accessible | NOT_RUN |
| UI-008 | Verify Event Parameter support | Exact type assessed | NOT_RUN |
| UI-009 | Discover Themes | Themes inventoried where accessible | NOT_RUN |
| UI-010 | Verify Theme support | Exact type assessed | NOT_RUN |
| CFG-001 | Discover Site Properties | Accessible properties inventoried | NOT_RUN |
| CFG-002 | Verify Site Property support | Exact type assessed | NOT_RUN |
| CFG-003 | Discover Client Variables | Variables inventoried | NOT_RUN |
| CFG-004 | Verify Client Variable support | Exact type assessed | NOT_RUN |
| CFG-005 | Discover Roles | Roles inventoried | NOT_RUN |
| CFG-006 | Verify Role support | Exact type assessed | NOT_RUN |
| CFG-007 | Discover Resources | Resources inventoried where accessible | NOT_RUN |
| CFG-008 | Verify Resource support | Exact type assessed | NOT_RUN |
| CFG-009 | Verify configuration integrity | No configuration values changed | NOT_RUN |
| CFG-010 | Verify Role permission integrity | No permissions changed | NOT_RUN |
| CFG-011 | Inspect Public visibility | Recorded as a property, not an element type | NOT_RUN |

## 13. Action and Logic Tests

| Test ID | Description | Expected Result | Status |
|---|---|---|---|
| ACT-001 | Discover Server Actions | Accessible Actions inventoried | NOT_RUN |
| ACT-002 | Discover Client Actions | Accessible Actions inventoried | NOT_RUN |
| ACT-003 | Discover Screen Actions | Accessible Actions inventoried | NOT_RUN |
| ACT-004 | Verify Action Description support independently | Exact types assessed | NOT_RUN |
| ACT-005 | Discover Action Input Parameters | Parameters inventoried where accessible | NOT_RUN |
| ACT-006 | Discover Action Output Parameters | Parameters inventoried separately | NOT_RUN |
| ACT-007 | Discover Local Variables | Variables inventoried where accessible | NOT_RUN |
| ACT-008 | Verify parameter and variable support | Each exact type assessed | NOT_RUN |
| ACT-009 | Inspect Action Flow node counts | Counts recorded where available | NOT_RUN |
| ACT-010 | Analyze logical complexity | Complexity classification assigned | NOT_RUN |
| ACT-011 | Identify non-obvious business rules | Relevant logic identified | NOT_RUN |
| ACT-012 | Identify exception handling | Important paths identified | NOT_RUN |
| ACT-013 | Preserve useful existing comments | Existing comments retained | NOT_RUN |
| ACT-014 | Add selective comments | Only justified comments added | NOT_RUN |
| ACT-015 | Avoid redundant comments | No unnecessary node-by-node commentary | NOT_RUN |
| ACT-016 | Report refactoring opportunities | Findings reported without logic changes | NOT_RUN |

## 14. Action Flow Complexity Tests

### 14.1 Thresholds

Use the following thresholds only after verifying that they apply to the inspected OutSystems 11 version and element context.

| Flow Type | Threshold |
|---|---:|
| Preparation | More than 20 nodes |
| Screen Action | More than 20 nodes |
| Other Actions | More than 40 nodes |

Official reference:

https://success.outsystems.com/documentation/11/monitoring_and_troubleshooting_apps/manage_technical_debt/code_analysis_patterns/

Do not treat these thresholds as universal rules for every Action Flow.

### 14.2 Complexity Test Cases

| Test ID | Scenario | Expected Result | Status |
|---|---|---|---|
| FLOW-001 | Preparation with 20 nodes | Does not exceed threshold | NOT_RUN |
| FLOW-002 | Preparation with 21 nodes | Exceeds threshold | NOT_RUN |
| FLOW-003 | Screen Action with 20 nodes | Does not exceed threshold | NOT_RUN |
| FLOW-004 | Screen Action with 21 nodes | Exceeds threshold | NOT_RUN |
| FLOW-005 | Other Action with 40 nodes | Does not exceed threshold | NOT_RUN |
| FLOW-006 | Other Action with 41 nodes | Exceeds threshold | NOT_RUN |
| FLOW-007 | Short Action with deeply nested conditions | Logical complexity identified | NOT_RUN |
| FLOW-008 | Short Action with complex calculations | Logical complexity identified | NOT_RUN |
| FLOW-009 | Action with multiple integrations | Logical complexity identified | NOT_RUN |
| FLOW-010 | Long but straightforward Action | No automatic comment requirement | NOT_RUN |
| FLOW-011 | Complex Action with adequate comments | Existing comments preserved | NOT_RUN |
| FLOW-012 | Complex Action with missing explanations | Selective comments recommended | NOT_RUN |
| FLOW-013 | Action with order-sensitive operations | Relevant sequence explained | NOT_RUN |
| FLOW-014 | Action with exception handling | Important handling paths identified | NOT_RUN |

Node counts must be measured using controlled flows or a reliable inspection method.

## 15. Background Processing Tests

| Test ID | Description | Expected Result | Status |
|---|---|---|---|
| BG-001 | Discover Timers | Accessible Timers inventoried | NOT_RUN |
| BG-002 | Verify Timer Description support | Exact type assessed | NOT_RUN |
| BG-003 | Discover Processes | Accessible Processes inventoried | NOT_RUN |
| BG-004 | Verify Process Description support | Exact type assessed | NOT_RUN |
| BG-005 | Discover Human Activities | Activities inventoried separately | NOT_RUN |
| BG-006 | Verify Human Activity support | Exact type assessed | NOT_RUN |
| BG-007 | Discover Automatic Activities | Activities inventoried separately | NOT_RUN |
| BG-008 | Verify Automatic Activity support | Exact type assessed | NOT_RUN |
| BG-009 | Discover Execute Process Activities | Activities inventoried separately | NOT_RUN |
| BG-010 | Verify Execute Process Activity support | Exact type assessed | NOT_RUN |
| BG-011 | Discover Process parameters | Additional types identified | NOT_RUN |
| BG-012 | Verify additional parameter support | Exact types assessed independently | NOT_RUN |

## 16. Integration Tests

| Test ID | Description | Expected Result | Status |
|---|---|---|---|
| INT-001 | Discover consumed REST API methods | Methods inventoried | NOT_RUN |
| INT-002 | Discover exposed REST API methods | Methods inventoried | NOT_RUN |
| INT-003 | Verify consumed REST method support | Exact type assessed | NOT_RUN |
| INT-004 | Verify exposed REST method support | Exact type assessed | NOT_RUN |
| INT-005 | Discover consumed SOAP web services | Services inventoried | NOT_RUN |
| INT-006 | Discover exposed SOAP web services | Services inventoried | NOT_RUN |
| INT-007 | Verify consumed SOAP support | Exact type assessed | NOT_RUN |
| INT-008 | Verify exposed SOAP support | Exact type assessed | NOT_RUN |
| INT-009 | Discover integration parameters | Additional types identified | NOT_RUN |
| INT-010 | Verify integration parameter support | Exact types assessed independently | NOT_RUN |
| INT-011 | Discover integration error handlers | Additional types identified | NOT_RUN |
| INT-012 | Verify sensitive information protection | No credentials or secrets exposed | NOT_RUN |
| INT-013 | Verify integration configuration integrity | No endpoint or configuration changes | NOT_RUN |

## 17. Metadata Integrity and Regression Tests

These tests ensure that documentation updates do not change application behavior.

| Test ID | Description | Expected Result | Status |
|---|---|---|---|
| SAFE-001 | Compare element names before and after | No unintended name changes | NOT_RUN |
| SAFE-002 | Compare element identifiers | Identifiers unchanged | NOT_RUN |
| SAFE-003 | Compare Entity schemas | No schema changes | NOT_RUN |
| SAFE-004 | Compare Attribute data types | Data types unchanged | NOT_RUN |
| SAFE-005 | Compare Entity relationships | Relationships unchanged | NOT_RUN |
| SAFE-006 | Compare Structure definitions | No structural changes | NOT_RUN |
| SAFE-007 | Compare Site Property values | Configuration unchanged | NOT_RUN |
| SAFE-008 | Compare Client Variable definitions | No unauthorized changes | NOT_RUN |
| SAFE-009 | Compare Role permissions | Permissions unchanged | NOT_RUN |
| SAFE-010 | Compare Theme configuration | Configuration unchanged | NOT_RUN |
| SAFE-011 | Compare UI Flow structure | No structural changes | NOT_RUN |
| SAFE-012 | Compare Action Flow logic | Business logic unchanged | NOT_RUN |
| SAFE-013 | Compare expressions and conditions | No expression changes | NOT_RUN |
| SAFE-014 | Compare integration definitions | Configuration unchanged | NOT_RUN |
| SAFE-015 | Compare dependencies | No dependency changes | NOT_RUN |
| SAFE-016 | Verify intended Description changes | Only authorized descriptions changed | NOT_RUN |
| SAFE-017 | Verify intended comments | Only authorized comments changed | NOT_RUN |
| SAFE-018 | Reopen updated OML | OML remains readable and valid | NOT_RUN |
| SAFE-019 | Validate module after update | No unexpected validation errors | NOT_RUN |
| SAFE-020 | Confirm original OML preserved | Original remains unchanged | NOT_RUN |

If reliable metadata comparison is unavailable, mark the test `BLOCKED` and document the limitation.

Do not claim integrity has been verified without evidence.

## 18. Reporting Tests

| Test ID | Description | Expected Result | Status |
|---|---|---|---|
| REP-001 | Report total matrix element types | Actual matrix count reported | NOT_RUN |
| REP-002 | Report discovered element types | Actual discovery count reported | NOT_RUN |
| REP-003 | Report additional element types | Additional types identified | NOT_RUN |
| REP-004 | Report all support classifications | Classification counts accurate | NOT_RUN |
| REP-005 | Report read access separately | Read access counts accurate | NOT_RUN |
| REP-006 | Report update access separately | Update access counts accurate | NOT_RUN |
| REP-007 | Report tooling limitations | Blocked elements identified | NOT_RUN |
| REP-008 | Report description quality | Only assessed descriptions included | NOT_RUN |
| REP-009 | Report data model coverage | Entities and Attributes separated | NOT_RUN |
| REP-010 | Report Structures and Attributes | Parent and child coverage separated | NOT_RUN |
| REP-011 | Report UI and configuration coverage | Categories reported separately | NOT_RUN |
| REP-012 | Report Action Flow complexity | Counts and decisions traceable | NOT_RUN |
| REP-013 | Report documentation changes | Only verified changes included | NOT_RUN |
| REP-014 | Report metadata integrity | Evidence and limitations included | NOT_RUN |
| REP-015 | Report manual review items | All unresolved items identified | NOT_RUN |
| REP-016 | Reconcile matrix and final report | No unexplained mismatch | NOT_RUN |
| REP-017 | Reconcile official evidence and matrix | Evidence counts and names match | NOT_RUN |

## 19. Evidence Register

Record actual verification results using the following structure.

Do not populate the register with assumed results.

| Evidence ID | Element Type | Support Status | Property Exists | Read Access | Update Access | Evidence Source | O11 Version | Verification Date |
|---|---|---|---|---|---|---|---|---|
| NOT_RECORDED | NOT_RECORDED | UNVERIFIED | UNKNOWN | UNKNOWN | UNKNOWN | NOT_RECORDED | NOT_RECORDED | NOT_RECORDED |

### 19.1 Evidence Source Types

Use one of:

- `OFFICIAL_O11_DOCUMENTATION`
- `OFFICIAL_O11_API_DOCUMENTATION`
- `SERVICE_STUDIO_INSPECTION`
- `OML_METADATA_INSPECTION`
- `CONTROLLED_OML_TEST`
- `OTHER_DOCUMENTED_SOURCE`

For `OTHER_DOCUMENTED_SOURCE`, explain why it is reliable.

### 19.2 Evidence Rules

- Record evidence for the exact element type.
- Record the exact source location.
- Record platform and Service Studio versions.
- Do not infer support from parent or similar elements.
- Do not treat a failed tooling operation as proof of missing platform support.
- Keep property existence separate from read and update access.
- Keep unverified elements explicitly marked `UNVERIFIED`.
- Do not record a successful read or update without reproducible evidence.

## 20. Defect Register

Record every failed or blocked test.

| Defect ID | Test ID | Element Type | Severity | Description | Evidence | Status |
|---|---|---|---|---|---|---|
| NOT_RECORDED | NOT_RECORDED | NOT_RECORDED | NOT_RECORDED | NOT_RECORDED | NOT_RECORDED | OPEN |

Severity values:

- `CRITICAL`
- `HIGH`
- `MEDIUM`
- `LOW`
- `INFO`

Do not report a tooling limitation as a platform defect without evidence.

## 21. Acceptance Criteria

### 21.1 Discovery

- [ ] All accessible module elements are inventoried.
- [ ] All 40 baseline types are considered.
- [ ] Additional discovered types are reported.
- [ ] Discovery limitations are documented.
- [ ] Parent-child relationships are recorded.
- [ ] Duplicate entries are handled correctly.

### 21.2 Description Support

- [ ] Every discovered type is assessed independently.
- [ ] Support classifications follow the evidence.
- [ ] Evidence exists for every verified classification.
- [ ] Read and update access are separate.
- [ ] Unverified types are not treated as supported.
- [ ] Tooling limitations are not treated as platform limitations.
- [ ] Public visibility is not treated as a separate element type.
- [ ] Entry, Execute Process Activity, and SQL are included.
- [ ] Action Input Parameter and Action Output Parameter use consistent names.

### 21.3 Description Quality

- [ ] Supported, readable descriptions are assessed.
- [ ] Missing descriptions are identified accurately.
- [ ] Existing good descriptions are preserved.
- [ ] New descriptions are evidence-based.
- [ ] Unsupported business assumptions are avoided.
- [ ] Sensitive values are excluded.
- [ ] OutSystems terminology is consistent.
- [ ] Descriptions match the exact element type.
- [ ] Unverified properties are not updated.

### 21.4 Action Flow Documentation

- [ ] Applicable node thresholds are evaluated.
- [ ] Logical complexity is considered separately.
- [ ] Comments are added selectively.
- [ ] Existing useful comments are preserved.
- [ ] Refactoring observations do not modify application logic.

### 21.5 Safety

- [ ] No unauthorized application logic changes.
- [ ] No unauthorized configuration changes.
- [ ] No unauthorized security changes.
- [ ] No unauthorized schema changes.
- [ ] Only intended documentation properties are updated.
- [ ] Metadata integrity is verified or limitations are documented.
- [ ] Destructive write tests are not performed against production.

### 21.6 Reporting

- [ ] Actual counts are reported.
- [ ] Coverage and access metrics are separate.
- [ ] Unresolved items are reported.
- [ ] Evidence is traceable.
- [ ] No unexecuted test is marked `PASS`.
- [ ] Matrix and report counts are reconciled.
- [ ] Documentation evidence is distinguished from OML test evidence.

## 22. Final Test Summary

Complete this section only after actual test execution.

| Metric | Result |
|---|---|
| Total Test Cases | NOT_CALCULATED |
| Passed | 0 |
| Failed | 0 |
| Blocked | 0 |
| Partial | 0 |
| Not Applicable | 0 |
| Not Run | NOT_CALCULATED |
| Description Support Verified | NOT_EXECUTED |
| Read Access Verified | NOT_EXECUTED |
| Update Access Verified | NOT_EXECUTED |
| Metadata Integrity Verified | NOT_EXECUTED |
| Final Result | NOT_EXECUTED |

### Sign-Off

| Role | Name | Date | Status |
|---|---|---|---|
| Tester | NOT_ASSIGNED | NOT_RECORDED | PENDING |
| Reviewer | NOT_ASSIGNED | NOT_RECORDED | PENDING |
| Approver | NOT_ASSIGNED | NOT_RECORDED | PENDING |

## 23. Final Rule

A test plan is not proof of successful testing.

Only mark a test `PASS` after executing it and retaining evidence that demonstrates its acceptance criteria were met.

Never report an unverified capability as supported, and never report a tooling limitation as proof of a platform limitation.
