
# OutSystems 11 Element Description Matrix

## 1. Purpose

This matrix provides an element-by-element inventory of Description property support in OutSystems 11.

It is maintained separately from the general coverage summary in:

`references/coverage-matrix.md`

This file records:

- The element category.
- The exact element type.
- Description property support status.
- The exact property name when verified.
- Available OML evidence.
- The official documentation source.
- The required audit action.

## 2. Status Definitions

| Status | Meaning |
|---|---|
| `SUPPORTED` | Official OutSystems 11 documentation explicitly lists Description for the exact element type. |
| `NOT_SUPPORTED` | Reliable evidence confirms that the exact element type does not expose Description. |
| `CONDITIONAL` | Description support depends on a documented condition or context. |
| `VERSION_DEPENDENT` | Description support differs between documented OutSystems 11 versions. |
| `UNVERIFIED` | Available evidence is insufficient to establish support. |

A missing documentation reference does not establish `NOT_SUPPORTED`.

## 3. Evidence Rules

### 3.1 Official Documentation

Use official OutSystems 11 documentation as the primary source.

A reference is direct evidence only when it explicitly identifies the Description property for the exact element type.

Documentation for a parent element does not establish support for its children.

### 3.2 OML Evidence

OML read and update behavior must be verified separately.

The following are not interchangeable:

- Description property exists.
- Description property can be read through OML.
- Description property can be updated through OML.
- Updated Description can be saved and read back successfully.

No OML read or update result is claimed by this documentation matrix.

### 3.3 Property Naming

The exact documented property name is `Description`.

Do not treat the following as equivalent:

- Name
- Label
- Title
- Tooltip
- Annotation
- CSS properties
- Display text

These properties must not be treated as Description evidence.

## 4. Description Coverage Matrix

| Category | Element Type | Description Supported | Exact Property | OML Evidence | Official Source | Audit Action |
|---|---|---|---|---|---|---|
| Data Model | Database Entity | `UNVERIFIED` | Unknown | Not independently verified | [Entity documentation](https://success.outsystems.com/documentation/11/building_apps/data_management/data_modeling/entities/) | Inspect exact Entity metadata; do not assume support. |
| Data Model | Entity Attribute | `SUPPORTED` | `Description` | Not independently verified | [Entity Attribute Properties](https://success.outsystems.com/documentation/11/reference/integration_studio/element_properties_reference/entity_attribute_properties/) | Inspect each Attribute individually; verify read and update access separately. |
| Data Model | Static Entity | `SUPPORTED` | `Description` | Not independently verified | [Static Entity](https://success.outsystems.com/documentation/11/reference/outsystems_language/data/modeling_data/static_entity/) | Inspect the Static Entity; do not infer Record support. |
| Data Model | Static Entity Record | `UNVERIFIED` | Unknown | Not independently verified | No direct evidence recorded | Inspect each Record independently; do not create descriptions without verification. |
| Data Model | Structure | `SUPPORTED` | `Description` | Not independently verified | [Structure](https://success.outsystems.com/documentation/11/reference/outsystems_language/data/data_types/structure/) | Inspect each Structure independently. |
| Data Model | Structure Attribute | `SUPPORTED` | `Description` | Not independently verified | [Structure Attribute](https://success.outsystems.com/documentation/11/reference/outsystems_language/data/data_types/structure_attribute/) | Inspect each Attribute individually. |
| Data Model | Entity Diagram | `UNVERIFIED` | Unknown | Not independently verified | No direct evidence recorded | Inspect diagram metadata separately from Entities and Relationships. |
| Data Model | Entity Relationship | `UNVERIFIED` | Unknown | Not independently verified | No direct evidence recorded | Inspect relationship metadata independently. |
| Application | Application | `UNVERIFIED` | Unknown | Not independently verified | No direct evidence recorded | Inspect exact Application properties. |
| Application | Module | `UNVERIFIED` | Unknown | Not independently verified | No direct evidence recorded | Inspect module metadata and properties. |
| UI | UI Flow | `UNVERIFIED` | Unknown | Not independently verified | No direct evidence recorded | Verify UI Flow properties independently. |
| UI | Theme | `UNVERIFIED` | Unknown | Not independently verified | No direct evidence recorded | Inspect Theme properties; do not infer support from CSS or styling metadata. |
| Configuration | Site Property | `SUPPORTED` | `Description` | Not independently verified | [Site Property](https://success.outsystems.com/documentation/11/reference/outsystems_language/data/handling_data/site_property/) | Inspect every Site Property; never expose secret values. |
| Configuration | Client Variable | `SUPPORTED` | `Description` | Not independently verified | [Client Variable](https://success.outsystems.com/documentation/11/reference/outsystems_language/data/handling_data/client_variable/) | Inspect every Client Variable individually. |
| Security | Role | `SUPPORTED` | `Description` | Not independently verified | [Role](https://success.outsystems.com/documentation/11/reference/outsystems_language/logic/implementing_logic/logic_elements/role/) | Inspect each Role independently. |
| Application Resources | Resource | `UNVERIFIED` | Unknown | Not independently verified | No direct evidence recorded | Inspect Resource metadata; do not treat resource names as descriptions. |
| UI | Screen | `SUPPORTED` | `Description` | Not independently verified | [Screen](https://success.outsystems.com/documentation/11/reference/outsystems_language/interfaces/navigating_in_the_application/screen/) | Inspect each Screen individually. |
| UI | Web Screen | `SUPPORTED` | `Description` | Not independently verified | [Web Screen](https://success.outsystems.com/documentation/11/reference/outsystems_language/traditional_web/web_interfaces/navigating_in_the_application/web_screen/) | Inspect Traditional Web Screens; do not generalize to Reactive or Mobile. |
| UI | Block | `SUPPORTED` | `Description` | Not independently verified | [Block](https://success.outsystems.com/documentation/11/reference/outsystems_language/interfaces/navigating_in_the_application/block/) | Inspect each Block individually. |
| UI | Web Block | `SUPPORTED` | `Description` | Not independently verified | [Web Block](https://success.outsystems.com/documentation/11/reference/outsystems_language/traditional_web/web_interfaces/navigating_in_the_application/web_block/) | Inspect Traditional Web Blocks; preserve application context. |
| UI Logic | Screen Preparation | `UNVERIFIED` | Unknown | Not independently verified | [Actions in Web Applications](https://success.outsystems.com/documentation/11/building_apps/application_logic/actions_in_web_applications/) | Verify Preparation Action properties independently. |
| UI Logic | Screen Action | `UNVERIFIED` | Unknown | Not independently verified | [Actions in Web Applications](https://success.outsystems.com/documentation/11/building_apps/application_logic/actions_in_web_applications/) | Verify Screen Action properties independently. |
| Action Metadata | Action Input Parameter | `UNVERIFIED` | Unknown | Not independently verified | [Developer Cheat Sheet](https://success.outsystems.com/documentation/11/onboarding_developers/developer_cheat_sheet/) | Inspect each input parameter; do not infer support from its Action. |
| Action Metadata | Action Output Parameter | `UNVERIFIED` | Unknown | Not independently verified | [Developer Cheat Sheet](https://success.outsystems.com/documentation/11/onboarding_developers/developer_cheat_sheet/) | Inspect each output parameter independently. |
| Action Metadata | Local Variable | `UNVERIFIED` | Unknown | Not independently verified | [Developer Cheat Sheet](https://success.outsystems.com/documentation/11/onboarding_developers/developer_cheat_sheet/) | Inspect variable metadata independently. |
| UI Logic | UI Event | `UNVERIFIED` | Unknown | Not independently verified | No direct evidence recorded | Inspect event metadata independently. |
| UI Logic | Event Parameter | `UNVERIFIED` | Unknown | Not independently verified | No direct evidence recorded | Inspect each event parameter independently. |
| Logic | Server Action | `SUPPORTED` | `Description` | Not independently verified | [Server Action](https://success.outsystems.com/documentation/11/reference/outsystems_language/logic/implementing_logic/logic_elements/server_action/) | Inspect each Server Action individually. |
| Logic | Client Action | `SUPPORTED` | `Description` | Not independently verified | [Client Action](https://success.outsystems.com/documentation/11/reference/outsystems_language/logic/implementing_logic/logic_elements/client_action/) | Inspect each Client Action individually. |
| Background Processing | Timer | `SUPPORTED` | `Description` | Not independently verified | [Timer](https://success.outsystems.com/documentation/11/reference/outsystems_language/processes/timer/) | Inspect each Timer individually; verify associated Actions separately. |
| Background Processing | Process | `SUPPORTED` | `Description` | Not independently verified | [Process](https://success.outsystems.com/documentation/11/reference/outsystems_language/processes/process_elements/process/) | Inspect each Process; do not infer Activity support. |
| Process Element | Entry | `SUPPORTED` | `Description` | Not independently verified | [Entry](https://success.outsystems.com/documentation/11/reference/outsystems_language/traditional_web/web_interfaces/navigating_in_the_application/entry/) | Inspect Traditional Web Entry elements; preserve context. |
| Process Element | Execute Process Activity | `SUPPORTED` | `Description` | Not independently verified | [Execute Process](https://success.outsystems.com/documentation/11/reference/outsystems_language/processes/process_tools/execute_process/) | Inspect each Execute Process Activity independently. |
| Query | SQL | `SUPPORTED` | `Description` | Not independently verified | [SQL](https://success.outsystems.com/documentation/11/reference/outsystems_language/data/handling_data/queries/sql/) | Inspect each SQL element independently. |
| Process Element | Human Activity | `UNVERIFIED` | Unknown | Not independently verified | No direct evidence recorded | Inspect exact Activity properties. |
| Process Element | Automatic Activity | `UNVERIFIED` | Unknown | Not independently verified | No direct evidence recorded | Inspect exact Activity properties. |
| Integration | Consumed REST API Method | `UNVERIFIED` | Unknown | Not independently verified | No direct evidence recorded | Inspect each consumed method independently. |
| Integration | Exposed REST API Method | `UNVERIFIED` | Unknown | Not independently verified | No direct evidence recorded | Inspect each exposed method independently. |
| Integration | Consumed SOAP Web Service | `UNVERIFIED` | Unknown | Not independently verified | No direct evidence recorded | Inspect each consumed service independently. |
| Integration | Exposed SOAP Web Service | `UNVERIFIED` | Unknown | Not independently verified | No direct evidence recorded | Inspect each exposed service independently. |

## 5. Coverage Summary

| Status | Count |
|---|---:|
| `SUPPORTED` | 18 |
| `NOT_SUPPORTED` | 0 |
| `CONDITIONAL` | 0 |
| `VERSION_DEPENDENT` | 0 |
| `UNVERIFIED` | 22 |
| **Total** | **40** |

These counts represent the current documentation evidence baseline. They are not OML test results.

## 6. Supported Element Types

The following 18 element types have direct official Description property evidence:

1. Entity Attribute
2. Static Entity
3. Structure
4. Structure Attribute
5. Site Property
6. Client Variable
7. Role
8. Screen
9. Web Screen
10. Block
11. Web Block
12. Server Action
13. Client Action
14. Timer
15. Process
16. Entry
17. Execute Process Activity
18. SQL

Preserve the documented application context, especially for Traditional Web elements.

## 7. Unverified Element Types

The following 22 element types require additional evidence:

1. Database Entity
2. Static Entity Record
3. Entity Diagram
4. Entity Relationship
5. Application
6. Module
7. UI Flow
8. Theme
9. Resource
10. Screen Preparation
11. Screen Action
12. Action Input Parameter
13. Action Output Parameter
14. Local Variable
15. UI Event
16. Event Parameter
17. Human Activity
18. Automatic Activity
19. Consumed REST API Method
20. Exposed REST API Method
21. Consumed SOAP Web Service
22. Exposed SOAP Web Service

`UNVERIFIED` does not mean `NOT_SUPPORTED`.

## 8. Audit Rules

### 8.1 Supported Elements

For every discovered instance:

1. Identify the exact element type.
2. Confirm that the element belongs to the documented context.
3. Check whether Description is populated.
4. Assess the existing description using `references/description-quality-rules.md`.
5. Preserve accurate descriptions.
6. Propose improvements only when evidence supports them.
7. Verify read and update access independently before making changes.
8. Read back and verify any saved update.

### 8.2 Unverified Elements

For every discovered instance:

1. Record its existence and exact element type.
2. Do not assume a Description property exists.
3. Do not count it as having a missing Description.
4. Record evidence gaps and inspection limitations.
5. Do not write a Description unless support and update access are independently verified.

### 8.3 Unsupported Elements

If reliable negative evidence is later established:

1. Record the evidence and its source.
2. Update the status to `NOT_SUPPORTED`.
3. Do not count the element as having a missing Description.
4. Skip Description updates.
5. Keep the evidence specific to the exact element type and platform context.

## 9. Read and Update Access

Track property existence and tooling access separately.

| Field | Allowed Values |
|---|---|
| Property Exists | `YES`, `NO`, `UNKNOWN` |
| Read Access | `VERIFIED`, `NOT_AVAILABLE`, `BLOCKED`, `UNKNOWN`, `NOT_APPLICABLE` |
| Update Access | `VERIFIED`, `NOT_AVAILABLE`, `BLOCKED`, `UNKNOWN`, `NOT_APPLICABLE` |

A failed OML read or update operation does not prove that the platform lacks the Description property.

No read or update operation is considered verified merely because an official documentation page lists Description.

## 10. Reporting Requirements

For each element type, report:

- Total discovered.
- Description-supported count.
- Description-not-supported count.
- Existing descriptions.
- Missing descriptions.
- Weak descriptions.
- Preserved descriptions.
- Recommended improvements.
- Unverified or inaccessible elements.
- Inspection errors.

Apply these rules:

- Do not count unsupported elements as missing descriptions.
- Do not count unverified elements as successfully audited.
- Do not count inaccessible elements as inspected.
- Do not report a proposed change as a saved change.
- Keep property support separate from read and update access.

## 11. Naming and Scope Rules

- `Execute Process Activity` is the canonical name used in this repository. The official documentation page title is `Execute Process`.
- `Action Input Parameter` and `Action Output Parameter` are separate element types.
- `Public` is a visibility property, not an independent element type.
- Do not introduce `Public Element` as a coverage row.
- Do not infer child element support from a parent.
- Do not infer support from a similarly named element.
- Do not transfer Traditional Web evidence to Reactive Web or Mobile.
- Do not use OutSystems Developer Cloud documentation as proof of OutSystems 11 support.

## 12. Related Repository Files

Keep this matrix aligned with:

- `SKILL.md`
- `README.md`
- `references/coverage-matrix.md`
- `references/official-sources.md`
- `references/description-quality-rules.md`
- `tests/real-oml-test-plan.md`
- `scripts/validate_repo.py`

Any change to the element inventory or support classification must be reflected in all applicable files and repository validation rules.

## 13. Verification Limitations

This matrix records the evidence currently documented in the repository.

It does not claim:

- That all OutSystems 11 element types have been discovered.
- That every official documentation URL has been live-checked.
- That OML metadata paths have been verified.
- That Description can be read or updated through a particular tool.
- That the current inventory represents the complete OutSystems 11 metamodel.

Additional element types may be added only after they are identified and assessed using reliable evidence.
