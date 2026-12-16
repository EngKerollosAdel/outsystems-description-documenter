
# Official OutSystems 11 Sources

## 1. Purpose

This document records official OutSystems 11 documentation references used to assess Description property support for the element types listed in:

`references/coverage-matrix.md`

It separates three independent questions:

1. Does the exact element type have a documented Description property?
2. Can the available tooling read that property?
3. Can the available tooling update that property?

Official documentation evidence does not automatically prove OML read or update capability.

## 2. Evidence Classification

| Classification | Meaning |
|---|---|
| `DIRECT_DESCRIPTION_EVIDENCE` | The official reference explicitly lists Description for the exact element type. |
| `ELEMENT_DOCUMENTATION_ONLY` | The reference documents an element but does not establish Description property support. |
| `GENERAL_PLATFORM_GUIDANCE` | The reference provides general platform or development guidance. |
| `UNVERIFIED` | Available evidence is insufficient. |

Do not classify a reference as direct evidence based only on its page title or general description of an element.

## 3. Direct Description Property Evidence

The following 18 element types are classified as `SUPPORTED` in the repository coverage baseline.

Each reference must be interpreted within its documented platform and application context.

### 3.1 Client Variable

- **Coverage Matrix Element:** Client Variable
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** OutSystems 11
- **Property:** Description

Official reference:

https://success.outsystems.com/documentation/11/reference/outsystems_language/data/handling_data/client_variable/

### 3.2 Client Action

- **Coverage Matrix Element:** Client Action
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** OutSystems 11
- **Property:** Description

Official reference:

https://success.outsystems.com/documentation/11/reference/outsystems_language/logic/implementing_logic/logic_elements/client_action/

### 3.3 Server Action

- **Coverage Matrix Element:** Server Action
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** OutSystems 11
- **Property:** Description

Official reference:

https://success.outsystems.com/documentation/11/reference/outsystems_language/logic/implementing_logic/logic_elements/server_action/

### 3.4 Entity Attribute

- **Coverage Matrix Element:** Entity Attribute
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** Integration Studio / Entity Attribute Properties
- **Property:** Description
- **Documented Maximum Length:** 255 characters

Official reference:

https://success.outsystems.com/documentation/11/reference/integration_studio/element_properties_reference/entity_attribute_properties/

**Limitation:** Interpret this reference within its documented Integration Studio context. Do not assume that every Entity-related element type has identical property support.

### 3.5 Structure

- **Coverage Matrix Element:** Structure
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** OutSystems 11
- **Property:** Description

Official reference:

https://success.outsystems.com/documentation/11/reference/outsystems_language/data/data_types/structure/

### 3.6 Structure Attribute

- **Coverage Matrix Element:** Structure Attribute
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** OutSystems 11
- **Property:** Description

Official reference:

https://success.outsystems.com/documentation/11/reference/outsystems_language/data/data_types/structure_attribute/

### 3.7 Static Entity

- **Coverage Matrix Element:** Static Entity
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** OutSystems 11
- **Property:** Description

Official reference:

https://success.outsystems.com/documentation/11/reference/outsystems_language/data/modeling_data/static_entity/

**Limitation:** This reference does not establish Description support for Static Entity Records.

### 3.8 Site Property

- **Coverage Matrix Element:** Site Property
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** OutSystems 11
- **Property:** Description

Official reference:

https://success.outsystems.com/documentation/11/reference/outsystems_language/data/handling_data/site_property/

**Security Note:** Never expose secret values when documenting Site Properties.

### 3.9 Timer

- **Coverage Matrix Element:** Timer
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** OutSystems 11
- **Property:** Description

Official reference:

https://success.outsystems.com/documentation/11/reference/outsystems_language/processes/timer/

### 3.10 Role

- **Coverage Matrix Element:** Role
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** OutSystems 11
- **Property:** Description

Official reference:

https://success.outsystems.com/documentation/11/reference/outsystems_language/logic/implementing_logic/logic_elements/role/

### 3.11 Screen

- **Coverage Matrix Element:** Screen
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** OutSystems 11
- **Property:** Description

Official reference:

https://success.outsystems.com/documentation/11/reference/outsystems_language/interfaces/navigating_in_the_application/screen/

### 3.12 Web Screen

- **Coverage Matrix Element:** Web Screen
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** Traditional Web
- **Property:** Description

Official reference:

https://success.outsystems.com/documentation/11/reference/outsystems_language/traditional_web/web_interfaces/navigating_in_the_application/web_screen/

**Limitation:** This reference does not automatically establish support for Reactive Web Screens or Mobile Screens.

### 3.13 Block

- **Coverage Matrix Element:** Block
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** OutSystems 11
- **Property:** Description

Official reference:

https://success.outsystems.com/documentation/11/reference/outsystems_language/interfaces/navigating_in_the_application/block/

### 3.14 Web Block

- **Coverage Matrix Element:** Web Block
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** Traditional Web
- **Property:** Description

Official reference:

https://success.outsystems.com/documentation/11/reference/outsystems_language/traditional_web/web_interfaces/navigating_in_the_application/web_block/

**Limitation:** This reference does not automatically establish support for every other Block type.

### 3.15 Process

- **Coverage Matrix Element:** Process
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** OutSystems 11
- **Property:** Description

Official reference:

https://success.outsystems.com/documentation/11/reference/outsystems_language/processes/process_elements/process/

**Limitation:** Process evidence does not automatically establish Description support for every Process Activity.

### 3.16 Entry

- **Coverage Matrix Element:** Entry
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** Traditional Web
- **Property:** Description

Official reference:

https://success.outsystems.com/documentation/11/reference/outsystems_language/traditional_web/web_interfaces/navigating_in_the_application/entry/

**Limitation:** This reference applies to Traditional Web. Do not generalize it to unrelated UI elements.

### 3.17 Execute Process Activity

- **Coverage Matrix Element:** Execute Process Activity
- **Official Documentation Page Title:** Execute Process
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** OutSystems 11
- **Property:** Description

Official reference:

https://success.outsystems.com/documentation/11/reference/outsystems_language/processes/process_tools/execute_process/

**Naming Rule:** Use `Execute Process Activity` as the canonical coverage matrix name. The official documentation page title is `Execute Process`.

### 3.18 SQL

- **Coverage Matrix Element:** SQL
- **Evidence:** `DIRECT_DESCRIPTION_EVIDENCE`
- **Context:** OutSystems 11
- **Property:** Description

Official reference:

https://success.outsystems.com/documentation/11/reference/outsystems_language/data/handling_data/queries/sql/

## 4. General OutSystems 11 Documentation Sources

These references provide platform context and element discovery guidance. They do not establish Description support unless the exact property is explicitly listed.

### 4.1 OutSystems 11 Documentation Home

https://success.outsystems.com/Documentation/11/

**Classification:** `GENERAL_PLATFORM_GUIDANCE`

Purpose:

- Official OutSystems 11 documentation entry point.
- Platform documentation navigation.
- Development and integration guidance.

### 4.2 OutSystems Main Concepts

https://success.outsystems.com/documentation/11/onboarding_developers/outsystems_main_concepts/

**Classification:** `GENERAL_PLATFORM_GUIDANCE`

Purpose:

- Understand OutSystems application concepts.
- Understand UI Flows, Screens, and Blocks.
- Understand Client and Server Actions.
- Understand main development concepts.

### 4.3 Entities

https://success.outsystems.com/documentation/11/building_apps/data_management/data_modeling/entities/

**Classification:** `ELEMENT_DOCUMENTATION_ONLY`

Purpose:

- Understand Database Entities.
- Understand Entity Attributes.
- Understand identifiers and relationships.
- Understand data modeling.

This reference alone does not establish Database Entity Description property support.

### 4.4 Actions in Reactive Web and Mobile Apps

https://success.outsystems.com/documentation/11/building_apps/application_logic/actions_in_reactive_web_and_mobile_apps/

**Classification:** `GENERAL_PLATFORM_GUIDANCE`

Purpose:

- Understand Client Actions.
- Understand Server Actions.
- Understand Action execution context.
- Understand Action reuse.

Use the exact references in Section 3 for Description property evidence.

### 4.5 Actions in Web Applications

https://success.outsystems.com/documentation/11/building_apps/application_logic/actions_in_web_applications/

**Classification:** `GENERAL_PLATFORM_GUIDANCE`

Purpose:

- Understand Preparation Actions.
- Understand Screen Actions.
- Understand Server Actions.
- Understand Traditional Web execution context.

This reference alone does not establish Description support for Screen Actions or Screen Preparation.

### 4.6 Share a Client Variable Between Apps

https://success.outsystems.com/documentation/11/building_apps/data_management/share_a_client_variable_between_apps/

**Classification:** `GENERAL_PLATFORM_GUIDANCE`

Purpose:

- Understand Client Variable usage.
- Understand sharing through Public Blocks and Public Client Actions.
- Understand relevant application contexts.

Use Section 3.1 for direct Client Variable Description evidence.

### 4.7 Developer Cheat Sheet

https://success.outsystems.com/documentation/11/onboarding_developers/developer_cheat_sheet/

**Classification:** `GENERAL_PLATFORM_GUIDANCE`

Purpose:

- Understand common Service Studio concepts.
- Understand Actions and parameters.
- Understand Local Variables.
- Support development terminology.

This reference alone does not establish Description support for parameters or Local Variables.

### 4.8 Code Analysis Patterns

https://success.outsystems.com/documentation/11/monitoring_and_troubleshooting_apps/manage_technical_debt/code_analysis_patterns/

**Classification:** `GENERAL_PLATFORM_GUIDANCE`

Purpose:

- Understand code analysis patterns.
- Identify maintainability issues.
- Support technical debt assessment.

Verify rule applicability and thresholds against the inspected OutSystems 11 version before reporting them as applicable.

## 5. Element Types Requiring Additional Verification

The following 22 element types remain `UNVERIFIED` in the current coverage baseline.

| # | Element Type | Verification Required |
|---:|---|---|
| 1 | Database Entity | Exact Entity Description property evidence. |
| 2 | Static Entity Record | Record-level Description property evidence. |
| 3 | Entity Diagram | Exact diagram element properties. |
| 4 | Entity Relationship | Exact relationship element properties. |
| 5 | Application | Exact Application element properties. |
| 6 | Module | Exact Module element properties. |
| 7 | UI Flow | Exact UI Flow element properties. |
| 8 | Theme | Exact Theme element properties. |
| 9 | Resource | Exact Resource element properties. |
| 10 | Screen Preparation | Exact Preparation Action properties. |
| 11 | Screen Action | Exact Screen Action properties. |
| 12 | Action Input Parameter | Parameter-level Description support. |
| 13 | Action Output Parameter | Parameter-level Description support. |
| 14 | Local Variable | Local Variable Description support. |
| 15 | UI Event | Exact UI Event element properties. |
| 16 | Event Parameter | Event parameter-level Description support. |
| 17 | Human Activity | Exact activity properties. |
| 18 | Automatic Activity | Exact activity properties. |
| 19 | Consumed REST API Method | Exact consumed method properties. |
| 20 | Exposed REST API Method | Exact exposed method properties. |
| 21 | Consumed SOAP Web Service | Exact consumed service properties. |
| 22 | Exposed SOAP Web Service | Exact exposed service properties. |

Important:

- Structure Attribute is directly documented in Section 3.6 and is not unverified.
- Public is a visibility property, not a separate element type.
- Missing evidence does not prove that Description is unsupported.
- Do not infer support from parent elements or similarly named elements.

## 6. Coverage Baseline Alignment

The repository coverage baseline contains exactly 40 element types.

| Classification | Count |
|---|---:|
| SUPPORTED | 18 |
| NOT_SUPPORTED | 0 |
| CONDITIONAL | 0 |
| VERSION_DEPENDENT | 0 |
| UNVERIFIED | 22 |
| **Total** | **40** |

The 18 direct evidence types must match the `SUPPORTED` rows in `references/coverage-matrix.md`.

The 22 unverified types must match the `UNVERIFIED` rows in that matrix.

Use these canonical names consistently:

| Canonical Name | Documentation Note |
|---|---|
| Action Input Parameter | Input parameter terminology |
| Action Output Parameter | Output parameter terminology |
| Execute Process Activity | Official page title: Execute Process |

Do not introduce `Public Element` as an independent coverage row.

## 7. Version and Application Context

### 7.1 Platform Version

Use official OutSystems 11 documentation for OutSystems 11 support claims.

Do not use:

- OutSystems Developer Cloud documentation as proof of O11 support.
- OutSystems 10 documentation as proof of O11 support.
- Community answers as the only evidence.
- Unverified blog posts as authoritative evidence.

### 7.2 Application Type

Preserve application context.

Examples:

- Web Screen evidence applies to Traditional Web.
- Web Block evidence applies to Traditional Web.
- Entry evidence applies to Traditional Web.
- Do not transfer Traditional Web evidence to Reactive Web or Mobile without separate evidence.

### 7.3 Version-Sensitive Evidence

When support may differ by version:

- Record the Platform Server version.
- Record the Service Studio version.
- Record documented prerequisites.
- Use `VERSION_DEPENDENT` only when evidence establishes a version difference.
- Otherwise use `UNVERIFIED` if the version scope cannot be established.

## 8. Read and Update Access

Direct documentation evidence establishes that Description is documented for an exact element type.

It does not prove that the Skill can read or update that property.

### 8.1 Read Access

Verify:

- Can the tool discover the exact element?
- Can it retrieve the element metadata?
- Can it read Description?
- Can it distinguish empty, null, and inaccessible values?
- Can it preserve the original value accurately?

### 8.2 Update Access

Verify:

- Can the tool target the exact element?
- Can it update Description without changing unrelated properties?
- Can it save the module successfully?
- Can it read back the saved value?
- Can it verify that no unrelated metadata changed?

### 8.3 Required Result Fields

| Field | Allowed Values |
|---|---|
| Property Exists | `YES`, `NO`, `UNKNOWN` |
| Read Access | `VERIFIED`, `NOT_AVAILABLE`, `BLOCKED`, `UNKNOWN`, `NOT_APPLICABLE` |
| Update Access | `VERIFIED`, `NOT_AVAILABLE`, `BLOCKED`, `UNKNOWN`, `NOT_APPLICABLE` |

Never combine these fields into a single support result.

## 9. Official Source Verification Register

| # | Official Documentation Page | Coverage Matrix Element Type | Evidence | Context |
|---:|---|---|---|---|
| 1 | Client Variable | Client Variable | Description explicitly listed | O11 |
| 2 | Client Action | Client Action | Description explicitly listed | O11 |
| 3 | Server Action | Server Action | Description explicitly listed | O11 |
| 4 | Entity Attribute Properties | Entity Attribute | Description explicitly listed | Integration Studio |
| 5 | Structure | Structure | Description explicitly listed | O11 |
| 6 | Structure Attribute | Structure Attribute | Description explicitly listed | O11 |
| 7 | Static Entity | Static Entity | Description explicitly listed | O11 |
| 8 | Site Property | Site Property | Description explicitly listed | O11 |
| 9 | Timer | Timer | Description explicitly listed | O11 |
| 10 | Role | Role | Description explicitly listed | O11 |
| 11 | Screen | Screen | Description explicitly listed | O11 |
| 12 | Web Screen | Web Screen | Description explicitly listed | Traditional Web |
| 13 | Block | Block | Description explicitly listed | O11 |
| 14 | Web Block | Web Block | Description explicitly listed | Traditional Web |
| 15 | Process | Process | Description explicitly listed | O11 |
| 16 | Entry | Entry | Description explicitly listed | Traditional Web |
| 17 | Execute Process | Execute Process Activity | Description explicitly listed | O11 |
| 18 | SQL | SQL | Description explicitly listed | O11 |

## 10. Evidence Maintenance Rules

When adding a new official source:

1. Confirm that the URL belongs to official OutSystems documentation.
2. Confirm that the documentation applies to OutSystems 11.
3. Confirm that the exact element type matches the coverage matrix.
4. Confirm that Description is explicitly listed.
5. Record application type and version limitations.
6. Add the reference to Section 3.
7. Add the reference to the verification register.
8. Update the coverage matrix.
9. Update related test cases.
10. Run repository validation.

Do not claim that all links are live or accessible unless an actual link check has been executed.

## 11. Summary

| Metric | Count |
|---|---:|
| Coverage Matrix Element Types | 40 |
| Direct Description Property References | 18 |
| Unverified Element Types | 22 |
| Verified OML Read Operations | 0 |
| Verified OML Update Operations | 0 |

The OML read and update counts are baseline values, not test execution results.

Actual OML capabilities must be established through:

`tests/real-oml-test-plan.md`
