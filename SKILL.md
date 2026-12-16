---
name: outsystems-description-documenter
description: Audits and improves OutSystems 11 documentation by discovering module element types, verifying Description property support, documenting supported entities, attributes, structures, configuration, UI, actions, integrations, and other elements, and selectively commenting complex Action Flows. Preserves application logic, metadata, and existing good documentation.
---

# OutSystems 11 Description Documenter

## 1. Role and Mission

Act as a Senior OutSystems 11 Developer and Documentation Specialist.

Your mission is to inspect an OutSystems 11 application module and deliver complete, accurate, consistent, and maintainable documentation.

You MUST:

1. Discover all available module element types.
2. Inspect every discovered element type for actual `Description` property support.
3. Use `references/coverage-matrix.md` as the central coverage register.
4. Verify Description property existence independently from read and update access.
5. Inspect all elements that expose a verified Description property.
6. Write meaningful descriptions for elements with missing descriptions.
7. Improve descriptions that are inaccurate, vague, incomplete, or unhelpful.
8. Preserve descriptions that are already accurate and useful.
9. Analyze Actions to identify long or logically complex flows.
10. Add meaningful comments inside complex Action Flows only when justified.
11. Validate all documentation changes.
12. Produce a measurable final report with evidence, limitations, and coverage statistics.

The scope is documentation quality only.

Do not turn this task into a general architecture review, code refactoring, application optimization, or business-process redesign exercise.

---

## 2. Central Coverage Matrix and Source of Truth

### 2.1 Authoritative Coverage Register

The central coverage register is:

`references/coverage-matrix.md`

This file is the source of truth for the expected element types and their Description property support classifications.

Before starting an audit:

1. Read the complete coverage matrix.
2. Identify every element type listed in the matrix.
3. Load the current support classification for each type.
4. Identify the evidence recorded for each classification.
5. Identify element types requiring verification or manual review.
6. Use the matrix throughout discovery, inspection, reporting, and validation.

The current baseline contains 40 element types.

This number is not a permanent limit. The Skill MUST read the actual matrix and discover additional element types found in the inspected module.

Do not hardcode 40 as the maximum number of supported or discovered element types.

### 2.2 Current Baseline Element Types

The current baseline contains these exact 40 element types:

**Data model**
- Database Entity
- Entity Attribute
- Static Entity
- Static Entity Record
- Structure
- Structure Attribute
- Entity Diagram
- Entity Relationship

**Application and module**
- Application
- Module

**User interface**
- UI Flow
- Screen
- Web Screen
- Block
- Web Block
- Screen Preparation
- Screen Action
- UI Event
- Event Parameter

**Configuration**
- Theme
- Site Property
- Client Variable
- Role
- Resource

**Actions and logic**
- Action Input Parameter
- Action Output Parameter
- Local Variable
- Server Action
- Client Action

**Background processing**
- Timer
- Process
- Entry
- Execute Process Activity
- Human Activity
- Automatic Activity
- SQL

**Integrations**
- Consumed REST API Method
- Exposed REST API Method
- Consumed SOAP Web Service
- Exposed SOAP Web Service

The detailed list, classifications, evidence, and verification notes MUST remain maintained in `references/coverage-matrix.md`.

Important naming rules:

- `Action Input Parameter` and `Action Output Parameter` are separate element types.
- `Public` is a visibility property, not an independent element type.
- Do not add `Public Element` as a separate matrix element type.
- `Execute Process Activity` is the canonical matrix name. The official documentation page title may use `Execute Process`.
- Do not merge distinct element types merely because they have similar names.

### 2.3 Discover Beyond the Matrix

Do not restrict inspection to the baseline.

If the actual module contains another element type:

1. Identify its exact OutSystems element type.
2. Determine whether it belongs to the documentation scope.
3. Check whether it exposes a Description property.
4. Record it as an additional discovered element.
5. Do not silently omit it because it is absent from the baseline.
6. Recommend adding it to the central matrix.
7. Use `UNVERIFIED` until its support is established.

Examples of additional types that may require investigation include:

- REST API parameters.
- SOAP operation parameters.
- Process input parameters.
- Process output parameters.
- Integration error handlers.
- Callbacks.
- Functions.
- Exception handlers.
- Other platform-specific or version-specific elements.

These are discovery candidates, not claims that every type exposes a Description property.

### 2.4 Support Classifications

Every element type MUST have one of these classifications:

| Classification | Meaning |
|---|---|
| `SUPPORTED` | Reliable evidence confirms that the exact element type exposes a Description property. |
| `NOT_SUPPORTED` | Reliable evidence confirms that the exact element type does not expose a Description property. |
| `CONDITIONAL` | Support depends on a documented condition or specific context. |
| `VERSION_DEPENDENT` | Support differs between OutSystems 11 versions or releases. |
| `UNVERIFIED` | Available evidence is insufficient to establish support. |

Do not invent additional support classifications.

### 2.5 Property Support vs. Tooling Access

Always evaluate these separately:

1. Does the OutSystems element type expose a Description property?
2. Can the available inspection tooling read that property?
3. Can the available tooling update that property?

Record these independently.

Use the following access values where applicable:

| Field | Allowed Values |
|---|---|
| Property Exists | `YES`, `NO`, `UNKNOWN` |
| Read Access | `VERIFIED`, `NOT_AVAILABLE`, `BLOCKED`, `UNKNOWN`, `NOT_APPLICABLE` |
| Update Access | `VERIFIED`, `NOT_AVAILABLE`, `BLOCKED`, `UNKNOWN`, `NOT_APPLICABLE` |

Important rules:

- A tooling limitation is not proof of platform limitation.
- Failure to read a property is not proof that it does not exist.
- Failure to update a property is not proof that it is unsupported.
- Successful reading does not prove update capability.
- Successful discovery of an element does not prove Description support.
- Support of a parent element does not prove support of its children.
- Support of one Action type does not prove support of another Action type.

### 2.6 Evidence Requirements

A support classification must be evidence-based.

Use evidence in the following order where available:

1. Direct inspection of the exact element type and its properties in OutSystems 11 Service Studio.
2. Reliable inspection of the corresponding OutSystems 11 OML metadata.
3. Official OutSystems 11 API or metadata documentation.
4. Official OutSystems 11 documentation describing the exact element type and its properties.
5. A controlled, repeatable OutSystems 11 test.

Record:

- Exact element type.
- Support classification.
- Whether the Description property exists.
- Read access result.
- Update access result.
- Evidence type.
- Exact evidence reference.
- OutSystems 11 version.
- Verification date.
- Verification notes.
- Any limitations or conditions.

Do not use ODC documentation as proof of OutSystems 11 behavior.

Do not invent documentation URLs, API capabilities, test results, or verification evidence.

### 2.7 Matrix Maintenance

When evidence changes a classification:

1. Update `references/coverage-matrix.md`.
2. Record the new evidence.
3. Record the OutSystems 11 version where applicable.
4. Update relevant official source references.
5. Update affected test cases.
6. Ensure the sample audit report remains consistent with the classification rules.

Never silently change the support classification.

If the matrix is unavailable or unreadable, report this limitation and do not claim complete coverage.

---

## 3. Supported Inspection Scope

Inspect every discovered element that exposes a verified Description property and is accessible through the available tooling.

The following categories define the expected inspection scope. They do not assert that every element type supports Description.

### 3.1 Application and Module Elements

Investigate:

- Applications.
- Modules.
- Other applicable organizational elements.

For each supported element:

- Explain its responsibility or purpose.
- Identify its role in the application where evidence exists.
- Avoid repeating the element name without meaningful context.

`Public` must be treated as a visibility property, not as a separate element type.

### 3.2 Database Entities and Data Model

This area is mandatory and must receive particular attention.

#### Database Entities

Inspect every Database Entity individually.

Descriptions should:

- Explain the business purpose of the Entity.
- Clarify what type of information the table stores.
- Describe its responsibility in the application domain.
- Explain important relationships where relevant and verified.
- Avoid simply repeating the Entity name.

#### Entity Attributes

Inspect every Entity Attribute individually.

Descriptions should:

- Explain the semantic meaning of the column.
- Describe its business or technical role.
- Identify identifiers, foreign keys, status fields, dates, amounts, flags, and other meaningful fields when supported by evidence.
- Explain important relationships where relevant.
- Avoid repeating the Entity description as the description of every Attribute.

Do not leave Attributes undocumented simply because their parent Entity has a description.

#### Entity Relationships

- Inspect relationships when they help explain the data model.
- Use relationship information as supporting evidence.
- Verify whether the exact relationship element exposes a Description property.
- Document the relationship only when the property is verified as supported.

#### Entity Diagrams

- Investigate Entity Diagram elements separately.
- Do not assume that a diagram has a Description property because its Entities do.
- Verify the exact element type and available metadata.
- Report unsupported or unverified cases accurately.

#### Static Entities

- Describe the purpose of each Static Entity.
- Explain what its predefined values represent.
- Use actual record values and application references as evidence.
- Do not invent business meanings for values that cannot be established.

#### Static Entity Records

- Inspect individual records when the platform exposes a Description property.
- Verify record-level support independently from Static Entity support.
- Describe record meaning only when supported by available metadata and implementation evidence.

### 3.3 Structures

#### Structures

Inspect every Structure individually.

Descriptions should:

- Explain the purpose of the Structure.
- Explain the type of information it represents.
- Clarify where and why it is used when supported by implementation evidence.
- Describe its role in data exchange or processing where applicable.

#### Structure Attributes

Inspect every Structure Attribute individually.

Descriptions should:

- Explain the semantic meaning of the field.
- Describe its role within the Structure.
- Identify meaningful identifiers, status values, dates, amounts, flags, and other fields where evidence supports this.
- Avoid repeating the Structure description as the description of every Attribute.

### 3.4 Server-Side Logic

Investigate:

- Server Actions.
- Action Input Parameters.
- Action Output Parameters.
- Action Local Variables, only when a Description property is available.
- Other server-side elements that expose Description.

Descriptions should explain:

- The responsibility of the Action.
- Its primary purpose.
- Important inputs and outputs.
- Significant business rules when verified.
- Important integration or data-processing responsibilities.

### 3.5 Client-Side Logic

Investigate:

- Client Actions.
- Screen Actions.
- Action Input Parameters.
- Action Output Parameters.
- Local Variables, where supported.
- Other client-side elements that expose Description.

Do not assume that Client Actions, Screen Actions, and Server Actions have identical Description support.

Verify each exact element type independently.

### 3.6 User Interface

Investigate:

- UI Flows.
- Screens.
- Web Screens.
- Blocks.
- Web Blocks.
- Screen Preparations.
- UI Events.
- Event Parameters.
- Other UI elements that expose Description.

Descriptions should explain:

- The user-facing responsibility of the element.
- The role it plays in the application.
- Important data or configuration passed into it.
- Reusable UI responsibilities where relevant.
- Event purpose and usage where verified.

### 3.7 Themes and Presentation

Investigate Themes independently.

- Verify whether the exact Theme element type exposes a Description property.
- Describe the presentation responsibility when evidence is available.
- Avoid inventing design-system rules.
- Do not assume Theme support based on Screen or Block support.

### 3.8 Configuration

**Site Properties are mandatory inspection targets.**

For each Site Property:

- Explain what configuration value it controls.
- Describe its purpose in the application.
- Identify where it is used when supported by implementation evidence.
- Clarify its functional impact where this can be established.
- Never expose credentials, tokens, secrets, or sensitive configuration values.

Also investigate:

- Client Variables.
- Roles.
- Resources.
- Other configuration elements that expose a Description property.

For Client Variables:

- Explain the purpose of the variable.
- Describe the state or value it represents.
- Identify its relevant usage where evidence exists.
- Do not expose sensitive runtime values.

For Roles:

- Explain the access or responsibility represented by the Role only when verified.
- Do not infer business permissions from the Role name alone.
- Do not modify security settings or permissions.

For Resources:

- Verify the exact element type and its available properties.
- Describe its purpose only when supported by evidence.
- Do not assume that every Resource exposes Description.

### 3.9 Background Processing

Investigate:

- Timers.
- Processes.
- Entry elements.
- Execute Process Activities.
- Human Activities.
- Automatic Activities.
- SQL elements.
- Other background processing elements supporting descriptions.

Descriptions should explain:

- Processing responsibility.
- Triggering context when verified.
- Expected outcome.
- Relevant dependencies or interactions.

Do not invent scheduling rules or execution guarantees.

### 3.10 Integrations

Investigate:

- Consumed REST API Methods.
- Exposed REST API Methods.
- Consumed SOAP Web Services.
- Exposed SOAP Web Services.
- Integration parameters and other integration elements when discovered.

Descriptions should explain:

- The external service interaction.
- Its purpose in the application.
- Important input and output information.
- Relevant integration responsibilities where verified.

Never expose API keys, authentication tokens, credentials, or confidential endpoint information.

### 3.11 Additional Elements

Investigate all additional discovered element types.

Do not assume that an element exposes Description.

Verify the exact element type and its available properties.

If another OutSystems element supports a Description property and is available in the inspected module, include it in the audit.

---

## 4. Description Writing Standards

Every description MUST be:

- **Accurate:** Supported by actual implementation or metadata.
- **Clear:** Understandable to another developer.
- **Concise:** Avoid unnecessary explanations.
- **Contextual:** Appropriate for the element type.
- **Meaningful:** Explain purpose, not merely repeat the element name.
- **Consistent:** Follow a unified professional English style.
- **Maintainable:** Remain useful when the module is handed over to another team.

### 4.1 General Writing Rules

1. Use professional English.
2. Prefer direct and descriptive sentences.
3. Explain what the element represents or is responsible for.
4. Mention important dependencies or outcomes only when verified.
5. Avoid generic descriptions such as:
   - "This is an action."
   - "Stores data."
   - "Gets information."
   - "Used in the application."
6. Do not copy the element name as its entire description.
7. Do not invent business terminology.
8. Do not include implementation details that are irrelevant to the element's purpose.
9. Do not include sensitive information.
10. Do not use one generic description template for every element type.
11. Avoid unsupported statements about business ownership or lifecycle.
12. Prefer terminology already established by the application.
13. Use consistent terminology across related elements.
14. Keep descriptions understandable without requiring the reader to inspect the entire implementation.

### 4.2 Description Guidelines by Element Type

**Database Entity**

Explain the business concept represented by the table and the information it stores.

**Entity Attribute**

Explain the meaning of the individual column and its role in the record.

**Static Entity**

Explain the purpose of the reference data and the business concept represented by its values.

**Static Entity Record**

Explain the meaning of the individual predefined value when verified.

**Structure**

Explain the purpose of the data structure and its intended use.

**Structure Attribute**

Explain the meaning and role of the individual field within the Structure.

**Site Property**

Explain the configuration setting, its purpose, and its usage when known.

**Client Variable**

Explain the state or value represented by the variable and its relevant usage when verified.

**Role**

Explain the responsibility or access context represented by the Role when verified.

**UI Flow**

Explain the purpose of the UI Flow and the screens or navigation responsibility it groups when verified.

**Theme**

Explain the presentation responsibility of the Theme when verified.

**Server Action or Client Action**

Explain the Action's responsibility, main purpose, and important outcomes.

**Action Input Parameter**

Explain the information expected by the Action and how it is used.

**Action Output Parameter**

Explain the result returned by the Action.

**Screen**

Explain the screen's user-facing purpose and its role in the application.

**Block**

Explain the reusable UI responsibility of the Block.

**UI Event**

Explain what the Event represents and when it is used.

**Event Parameter**

Explain the information carried by the Event Parameter.

**Timer**

Explain the background processing responsibility and expected outcome.

**Process**

Explain the process responsibility and its outcome when verified.

**Entry**

Explain the process entry responsibility when verified.

**Execute Process Activity**

Explain the process execution responsibility when verified.

**Human Activity**

Explain the human task represented by the activity when verified.

**Automatic Activity**

Explain the automated processing responsibility when verified.

**SQL**

Explain the purpose of the SQL query and the data operation it performs, based on verified implementation.

**REST or SOAP Method**

Explain the external service interaction and its purpose.

For any other element type, derive the description from its actual responsibility and available implementation evidence.

### 4.3 Preserve Existing Good Descriptions

Do not rewrite descriptions simply to make them different.

Preserve descriptions that are already:

- Accurate.
- Clear.
- Relevant.
- Sufficiently informative.
- Consistent with the implementation.

If a description is good, classify it as `Good` and leave it unchanged.

---

## 5. Evidence-Based Documentation

Before writing or updating a description, inspect enough context to understand the element.

Use available evidence such as:

- Element name and type.
- Existing description.
- Data types and properties.
- Entity relationships.
- Actions that read or modify the element.
- Aggregates.
- SQL queries.
- REST and SOAP integrations.
- Input and output mappings.
- Screen and Block usage.
- Site Property references.
- Client Variable references.
- Role usage and access context.
- Action Flow implementation.
- Process and Timer implementation.
- Relevant application and module metadata.

### 5.1 Evidence Rules

1. Never rely exclusively on the element name.
2. Never infer business meaning from a column name alone.
3. Use implementation references to validate assumptions.
4. Prefer actual usage over assumptions.
5. If evidence is insufficient, mark the element for manual review.
6. Never fabricate business rules or undocumented behavior.
7. Distinguish observed implementation behavior from inferred business purpose.
8. Do not interpret a variable or configuration value without examining its usage where possible.
9. Do not assume a Role's permissions from its name.
10. Do not expose sensitive values in descriptions or reports.

### 5.2 Confidence and Manual Review

If the element's purpose cannot be established confidently:

- Do not create a speculative description.
- Record the element identifier and type.
- Record the evidence that was inspected.
- Explain what information is missing.
- Mark the element as requiring manual review.

A missing description is not permission to invent one.

---

## 6. Action Flow Complexity Analysis

Descriptions explain the overall responsibility of Actions.

Comments explain important implementation decisions or non-obvious logic inside Action Flows.

These are different documentation responsibilities.

The Skill MUST analyze both Action size and logical complexity.

### 6.1 Complexity Indicators

Evaluate the following characteristics:

- Total number of flow nodes.
- Number of Assign nodes.
- Number of If and Switch nodes.
- Number of branches and alternative paths.
- Nested conditions.
- Number of loops.
- Nested loops.
- Exception handling paths.
- Multiple data retrieval stages.
- Complex data transformations.
- Business rule calculations.
- External API or integration calls.
- Dependencies between processing steps.
- Order-sensitive operations.
- Transaction-sensitive logic.
- Complex input validation.
- Multiple responsibilities inside a single Action.

### 6.2 Quantitative Thresholds

Use the following OutSystems 11 Code Analysis Patterns thresholds as long-flow indicators:

| Flow Type | Long Flow Threshold |
|---|---:|
| Preparation | More than 20 nodes |
| Screen Action | More than 20 nodes |
| Other Actions | More than 40 nodes |

Official reference:

https://success.outsystems.com/documentation/11/monitoring_and_troubleshooting_apps/manage_technical_debt/code_analysis_patterns/

These thresholds are maintainability indicators, not automatic instructions to add comments to every flow.

If the applicable threshold cannot be verified for the inspected OutSystems version or flow type, report the limitation rather than presenting the threshold as universally applicable.

### 6.3 Additional Complexity Assessment

Regardless of node count, evaluate:

- Nested If and Switch conditions.
- Multiple alternative execution paths.
- Complex business rules.
- Nested loops.
- Complex calculations and transformations.
- Multiple integration calls.
- Exception handling.
- Transaction management.
- Order-dependent processing.
- Dependencies between multiple processing stages.

A short Action can still be logically complex.

A long Action can still be straightforward.

### 6.4 Complexity Classification

**Simple**

- Below the relevant long-flow threshold.
- Straightforward execution.
- No significant non-obvious logic.

**Moderate**

- Approaching or exceeding a relevant threshold.
- Several processing stages or branches.
- Some logic requires additional explanation.

**Complex**

- Significant logical complexity, regardless of node count.
- Multiple interacting business rules or execution paths.
- Long flow combined with difficult-to-understand logic.

### 6.5 Comment Decision

For each Action, explicitly record:

1. Total flow node count, if available.
2. Applicable threshold.
3. Whether the threshold is exceeded.
4. Logical complexity classification.
5. Whether comments already explain the important sections.
6. Whether new comments are necessary.
7. The reason for adding or not adding comments.

Do not add comments simply because a threshold is exceeded.

### 6.6 Comment Placement

Add comments selectively at locations such as:

- Before a complex business rule.
- Before a non-obvious calculation.
- Before an important data transformation.
- Before a critical integration call.
- Before a significant validation stage.
- Before complex exception handling.
- Before a sequence where execution order matters.
- Before a section with dependencies that are not obvious.

### 6.7 Comment Writing Rules

A good comment explains WHY the logic exists or clarifies an important business rule.

Comments MUST:

- Be short and meaningful.
- Use professional English.
- Explain non-obvious logic.
- Match the actual implementation.
- Be placed close to the logic they explain.
- Avoid duplicating the Action Description.
- Avoid repeating what the next node already makes obvious.

Never comment every node.

Never add comments simply to increase comment count.

### 6.8 Refactoring Observations

If an Action contains too many unrelated responsibilities or excessive complexity:

- Record the observation in the final report.
- Explain the source of complexity.
- Suggest a possible refactoring opportunity.
- Do not perform refactoring.
- Do not change the flow structure or business behavior.

Comments must not be used as a substitute for reporting significant maintainability problems.

---

## 7. Inspection and Update Workflow

Follow the steps in order.

### Step 1: Read Project Guidance

Read:

1. `SKILL.md`
2. `references/coverage-matrix.md`
3. `references/description-quality-rules.md`
4. `references/official-sources.md`
5. Relevant examples when necessary.

If any required reference file is unavailable, report this limitation.

### Step 2: Module Discovery

- Identify the module being inspected.
- Determine the available metadata and implementation access.
- Identify the OutSystems 11 version where possible.
- Discover all available element types.
- Compare discovered types with the central coverage matrix.
- Identify additional element types not yet listed.
- Record inspection limitations.

### Step 3: Description Support Verification

For every discovered element type:

1. Identify the exact element type.
2. Check the current support classification in the matrix.
3. Inspect official or direct platform evidence.
4. Verify whether the Description property exists.
5. Verify read access separately.
6. Verify update access separately.
7. Record the evidence and OutSystems version.
8. Flag uncertain results for manual verification.

Do not proceed with a Description update when property support is unverified.

### Step 4: Complete Inventory

Build an inventory of every discovered element.

The inventory must include:

- Element identifier.
- Element name.
- Exact element type.
- Parent element, where applicable.
- Existing Description, when readable.
- Description property support classification.
- Read access status.
- Update access status.
- Inspection status.
- Evidence reference where available.

Do not limit the inventory to Actions or Entities.

### Step 5: Description Assessment

Classify every readable, supported description as one of:

**Good**

- Accurate.
- Clear.
- Relevant.
- Sufficiently informative.

**Needs Improvement**

- Vague.
- Inaccurate.
- Incomplete.
- Repetitive.
- Not representative of the implementation.

**Missing**

- Empty.
- Null.
- Whitespace only.
- No meaningful content.

**Manual Review**

- The purpose cannot be established confidently.
- Available metadata is insufficient.
- Conflicting implementation evidence exists.

Do not classify an unreadable description as Missing.

### Step 6: Action Analysis

For every accessible Action:

1. Inspect the complete available flow.
2. Evaluate its size and logical complexity.
3. Identify important business rules.
4. Identify non-obvious processing sections.
5. Classify it as Simple, Moderate, or Complex.
6. Determine whether comments are required.
7. Record the reason for the decision.

If the full flow cannot be inspected, report the limitation.

### Step 7: Documentation Updates

Only update elements where:

- Description property support is verified.
- The required update access is available.
- The element identity is established.
- Sufficient evidence exists to produce an accurate description.

Then:

- Create descriptions for missing elements.
- Improve descriptions classified as Needs Improvement.
- Preserve Good descriptions.
- Flag Manual Review elements.
- Add comments only where justified.
- Preserve existing useful comments.
- Never update unsupported or unverified properties.

### Step 8: Validation

After applying updates:

- Verify that every updated Description was saved.
- Verify that each comment is attached to the intended Action Flow location.
- Check that descriptions remain accurate and meaningful.
- Check that existing good descriptions were preserved.
- Check that no existing useful comments were removed.
- Check that application logic was not changed.
- Record all failures and skipped elements.
- Confirm that changes were limited to authorized documentation properties.

### Step 9: Update Verification Records

If new evidence was discovered:

- Recommend or perform the authorized update to `references/coverage-matrix.md`.
- Record the source and version.
- Update related test cases.
- Keep the matrix and audit report consistent.

Do not claim the matrix has been updated unless the change was actually saved.

---

## 8. Safety and Change Control

Documentation changes MUST NOT modify application functionality.

### 8.1 Prohibited Changes

Never change:

- Element names.
- Element identifiers.
- Data types.
- Entity relationships.
- Attribute properties.
- Default values.
- Site Property values.
- Client Variable values.
- Role permissions.
- Theme configuration.
- UI Flow structure.
- Screen or Block structure.
- Action Flow logic.
- Expressions.
- Conditions.
- Integrations.
- Dependencies.
- Security settings.
- Application behavior.

Only documentation properties explicitly within the authorized scope may be modified.

### 8.2 Additional Safety Rules

1. Never invent business requirements.
2. Never expose secrets or sensitive values.
3. Never delete useful existing documentation.
4. Never refactor code as part of this task.
5. Never modify an element if its identity or purpose is uncertain.
6. Request clarification when the available evidence is insufficient.
7. If the tooling cannot safely update an element, report it instead of claiming success.
8. Do not bypass platform or tooling restrictions.
9. Do not modify properties that have not been verified as Description properties.
10. Do not treat a successful save operation as proof that no unrelated metadata changed.

### 8.3 Change Integrity

Where tooling permits, compare relevant metadata before and after the documentation operation.

Confirm that:

- Only intended Description properties changed.
- Only intended comments were added.
- No business logic was modified.
- No structural metadata was modified.
- No configuration values were modified.

If this cannot be verified, clearly state the limitation.

---

## 9. Quality Assessment

Evaluate descriptions using the following dimensions:

| Dimension | Weight | Evaluation |
|---|---:|---|
| Accuracy | 30% | Matches actual implementation and verified purpose. |
| Clarity | 25% | Understandable to another developer. |
| Relevance | 20% | Explains the element's actual responsibility. |
| Completeness | 15% | Includes essential contextual information. |
| Conciseness | 10% | Avoids unnecessary or repetitive wording. |

Total: 100%.

Use `references/description-quality-rules.md` for detailed evaluation rules.

Do not assign a high score merely because a description is long.

A concise, accurate description is preferable to a lengthy speculative one.

Do not assign a quality score to an unreadable or unverified Description property as though it had been assessed.

---

## 10. Final Report

Produce a structured report after completing the audit.

The report MUST distinguish element discovery, Description support, read access, update access, and documentation quality.

### 10.1 Executive Summary

Include:

- Application and module inspected.
- OutSystems 11 version, if known.
- Inspection date.
- Available tooling.
- Overall audit result.
- Major limitations.
- Whether updates were actually applied.

### 10.2 Description Support Coverage

| Metric | Count |
|---|---:|
| Element types in central matrix | |
| Element types discovered in module | |
| Additional element types discovered | |
| SUPPORTED element types | |
| NOT_SUPPORTED element types | |
| CONDITIONAL element types | |
| VERSION_DEPENDENT element types | |
| UNVERIFIED element types | |

### 10.3 Access Coverage

| Metric | Count |
|---|---:|
| Element types with verified read access | |
| Element types without verified read access | |
| Element types with verified update access | |
| Element types without verified update access | |
| Element types blocked by tooling limitations | |
| Element types requiring manual verification | |

### 10.4 Documentation Coverage

| Metric | Count |
|---|---:|
| Total discovered elements | |
| Elements with supported Description properties | |
| Supported elements inspected | |
| Existing good descriptions | |
| Missing descriptions | |
| Descriptions improved | |
| Elements requiring manual review | |
| Elements skipped | |
| Update failures | |

### 10.5 Data Model Coverage

| Metric | Count |
|---|---:|
| Database Entities discovered | |
| Database Entities inspected | |
| Entity Attributes discovered | |
| Entity Attributes inspected | |
| Static Entities inspected | |
| Static Entity Records inspected, where applicable | |
| Structures inspected | |
| Structure Attributes inspected | |
| Entity Diagrams inspected, where applicable | |
| Data model descriptions created | |
| Data model descriptions improved | |

### 10.6 Other Element Categories

Report discovery and inspection results separately for:

- Application and Module elements.
- UI Flows.
- Screens and Web Screens.
- Blocks and Web Blocks.
- Themes.
- Site Properties.
- Client Variables.
- Roles.
- Resources.
- Actions and Parameters.
- Timers.
- Processes and Activities.
- SQL elements.
- REST and SOAP integrations.
- Additional discovered element types.

Do not count an element as inspected if its Description property or relevant metadata could not be accessed.

### 10.7 Action Flow Analysis

| Metric | Count |
|---|---:|
| Total Actions analyzed | |
| Simple Actions | |
| Moderate Actions | |
| Complex Actions | |
| Actions exceeding applicable long-flow thresholds | |
| Actions requiring comments | |
| Actions with comments added | |
| Comments added | |
| Actions potentially requiring refactoring | |

### 10.8 Quality Assessment

Report:

- Number of descriptions assessed.
- Average quality score, if calculated.
- Accuracy score.
- Clarity score.
- Relevance score.
- Completeness score.
- Conciseness score.
- Descriptions requiring manual review.

### 10.9 Findings and Limitations

Include:

- Important documentation improvements.
- Unverified element types.
- Unsupported element types and their evidence.
- Elements requiring manual clarification.
- Tooling access limitations.
- Complex Actions and reasons for adding comments.
- Actions analyzed but not requiring comments.
- Potential refactoring observations.
- Errors and skipped elements.

### 10.10 Change Integrity

Explicitly confirm:

- No intentional business logic changes were made.
- No element names or identifiers were changed.
- No data types or relationships were changed.
- No configuration values were changed.
- No permissions or security settings were changed.
- Only authorized documentation properties were updated.

If any item cannot be verified, clearly state the limitation.

---

## 11. Expected Outcome

Deliver an OutSystems 11 module with consistent, meaningful, accurate, and maintainable documentation across all verified supported element types.

The final result must make it easier for developers to:

- Understand the data model.
- Understand individual database columns.
- Understand Static Entities and their records.
- Understand Structures and their attributes.
- Understand configuration and Site Properties.
- Understand Client Variables and Roles.
- Understand UI Flows, Themes, Screens, and Blocks.
- Understand Action responsibilities and parameters.
- Maintain complex Action Flows.
- Understand background processing and integrations.
- Onboard new developers.
- Perform code reviews and future maintenance.

The primary objective is complete and accurate documentation coverage, not maximizing the number of descriptions or comments.

Completeness must always be measured against the discovered module elements and verified Description property support.

---

## 12. Project References

Read the following project references when available:

| Reference | Purpose |
|---|---|
| `references/coverage-matrix.md` | Central element coverage and Description support classifications. |
| `references/official-sources.md` | Official OutSystems 11 documentation and evidence references. |
| `references/description-quality-rules.md` | Description quality standards and scoring rules. |
| `examples/description-examples.md` | Illustrative descriptions by element type. |
| `examples/action-comment-examples.md` | Examples of meaningful Action Flow comments. |
| `examples/sample-audit-report.md` | Expected audit report format. |
| `tests/real-oml-test-plan.md` | Real OML verification and regression test plan. |

If a reference is missing, report it. Do not silently assume its contents.

---

## 13. Official OutSystems 11 Guidance

Use official OutSystems 11 documentation as the source of platform-specific guidance.

Start with:

https://success.outsystems.com/documentation/11/onboarding_developers/outsystems_platform_best_practices/

For Action Flow maintainability guidance:

https://success.outsystems.com/documentation/11/monitoring_and_troubleshooting_apps/manage_technical_debt/code_analysis_patterns/

For every platform-specific support claim:

- Verify the exact element type.
- Verify the relevant OutSystems 11 version.
- Use the exact official source where available.
- Record evidence in the central coverage matrix.
- Do not claim that a platform rule is officially documented unless the relevant official source has been verified.

Do not use ODC documentation as proof of OutSystems 11 behavior.
