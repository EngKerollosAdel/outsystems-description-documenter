
# OutSystems 11 Description Coverage Matrix

## 1. Purpose

This matrix defines the element types considered by the OutSystems Description Documenter Skill.

It separates documented Description property support from actual OML read and update capabilities.

A documented Description property does not automatically prove that the Skill can read or update it through OML.

## 2. Classification Definitions

| Status | Meaning |
|---|---|
| `SUPPORTED` | Official OutSystems 11 documentation explicitly lists Description for the exact element type. |
| `NOT_SUPPORTED` | Reliable evidence confirms that the exact element type does not expose Description. |
| `CONDITIONAL` | Support depends on a documented condition or context. |
| `VERSION_DEPENDENT` | Support differs between OutSystems 11 versions or releases. |
| `UNVERIFIED` | Available evidence is insufficient to establish support. |

## 3. Coverage Matrix

| # | Element Type | Description Support | Evidence / Context |
|---:|---|---|---|
| 1 | Database Entity | `UNVERIFIED` | Entity modeling documentation alone does not prove Description property support. |
| 2 | Entity Attribute | `SUPPORTED` | Official Entity Attribute Properties reference explicitly lists Description. Integration Studio context; documented maximum length is 255 characters. |
| 3 | Static Entity | `SUPPORTED` | Official Static Entity properties reference explicitly lists Description. |
| 4 | Static Entity Record | `UNVERIFIED` | Record-level Description support has not been established. |
| 5 | Structure | `SUPPORTED` | Official Structure properties reference explicitly lists Description. |
| 6 | Structure Attribute | `SUPPORTED` | Official Structure Attribute properties reference explicitly lists Description. |
| 7 | Entity Diagram | `UNVERIFIED` | No direct Description property evidence recorded. |
| 8 | Entity Relationship | `UNVERIFIED` | No direct Description property evidence recorded. |
| 9 | Application | `UNVERIFIED` | No direct Description property evidence recorded. |
| 10 | Module | `UNVERIFIED` | No direct Description property evidence recorded. |
| 11 | UI Flow | `UNVERIFIED` | No direct Description property evidence recorded. |
| 12 | Theme | `UNVERIFIED` | No direct Description property evidence recorded. |
| 13 | Site Property | `SUPPORTED` | Official Site Property properties reference explicitly lists Description. |
| 14 | Client Variable | `SUPPORTED` | Official Client Variable properties reference explicitly lists Description. |
| 15 | Role | `SUPPORTED` | Official Role properties reference explicitly lists Description. |
| 16 | Resource | `UNVERIFIED` | No direct Description property evidence recorded. |
| 17 | Screen | `SUPPORTED` | Official Screen properties reference explicitly lists Description. |
| 18 | Web Screen | `SUPPORTED` | Official Traditional Web Screen properties reference explicitly lists Description. Traditional Web context only. |
| 19 | Block | `SUPPORTED` | Official Block properties reference explicitly lists Description. |
| 20 | Web Block | `SUPPORTED` | Official Traditional Web Block properties reference explicitly lists Description. Traditional Web context only. |
| 21 | Screen Preparation | `UNVERIFIED` | General Web Action documentation does not prove Description property support. |
| 22 | Screen Action | `UNVERIFIED` | General Web Action documentation does not prove Description property support. |
| 23 | Action Input Parameter | `UNVERIFIED` | Parameter-level Description support has not been established. |
| 24 | Action Output Parameter | `UNVERIFIED` | Parameter-level Description support has not been established. |
| 25 | Local Variable | `UNVERIFIED` | Local Variable Description support has not been established. |
| 26 | UI Event | `UNVERIFIED` | No direct Description property evidence recorded. |
| 27 | Event Parameter | `UNVERIFIED` | Parameter-level Description support has not been established. |
| 28 | Server Action | `SUPPORTED` | Official Server Action properties reference explicitly lists Description. |
| 29 | Client Action | `SUPPORTED` | Official Client Action properties reference explicitly lists Description. |
| 30 | Timer | `SUPPORTED` | Official Timer properties reference explicitly lists Description. |
| 31 | Process | `SUPPORTED` | Official Process properties reference explicitly lists Description. |
| 32 | Entry | `SUPPORTED` | Official Entry properties reference explicitly lists Description. Traditional Web context only. |
| 33 | Execute Process Activity | `SUPPORTED` | Official documentation page title is Execute Process; its properties list Description. |
| 34 | SQL | `SUPPORTED` | Official SQL query properties reference explicitly lists Description. |
| 35 | Human Activity | `UNVERIFIED` | Process documentation alone does not prove activity-level Description support. |
| 36 | Automatic Activity | `UNVERIFIED` | Process documentation alone does not prove activity-level Description support. |
| 37 | Consumed REST API Method | `UNVERIFIED` | Method-level Description support has not been established. |
| 38 | Exposed REST API Method | `UNVERIFIED` | Method-level Description support has not been established. |
| 39 | Consumed SOAP Web Service | `UNVERIFIED` | Service-level Description support has not been established. |
| 40 | Exposed SOAP Web Service | `UNVERIFIED` | Service-level Description support has not been established. |

## 4. Coverage Summary

| Status | Count |
|---|---:|
| `SUPPORTED` | 18 |
| `NOT_SUPPORTED` | 0 |
| `CONDITIONAL` | 0 |
| `VERSION_DEPENDENT` | 0 |
| `UNVERIFIED` | 22 |
| **Total** | **40** |

These figures represent the current documentation evidence baseline. They are not OML read or update test results.

## 5. Supported Element Types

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

Application-type limitations must be preserved. In particular, Web Screen, Web Block, and Entry evidence applies to Traditional Web.

## 6. Unverified Element Types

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

`UNVERIFIED` does not mean `NOT_SUPPORTED`. It means that sufficient evidence has not yet been recorded.

## 7. Naming and Scope Rules

- `Execute Process Activity` is the canonical name used in this matrix. The official documentation page title is `Execute Process`.
- `Action Input Parameter` and `Action Output Parameter` are separate element types.
- `Public` is a visibility property, not an independent element type.
- Do not add `Public Element` as a matrix row.
- Do not infer child element support from a parent element.
- Do not infer support from a similarly named element.
- Do not transfer Traditional Web evidence to Reactive Web or Mobile.
- Do not use OutSystems Developer Cloud documentation as proof of OutSystems 11 support.

## 8. Property Support vs Tooling Access

The support classification answers whether the exact element type exposes a Description property.

It does not establish whether a specific tool can read or update that property.

Track these separately:

| Field | Allowed Values |
|---|---|
| Property Exists | `YES`, `NO`, `UNKNOWN` |
| Read Access | `VERIFIED`, `NOT_AVAILABLE`, `BLOCKED`, `UNKNOWN`, `NOT_APPLICABLE` |
| Update Access | `VERIFIED`, `NOT_AVAILABLE`, `BLOCKED`, `UNKNOWN`, `NOT_APPLICABLE` |

A failed read or update operation must not be treated as proof that the platform does not support the property.

## 9. Verification Requirements

For every element type, record:

- Exact element type.
- OutSystems 11 version.
- Evidence source.
- Exact reference or test case.
- Property existence result.
- Read access result.
- Update access result.
- Verification date.
- Tester.
- Limitations and context.

Only change `UNVERIFIED` when reliable evidence supports a different classification.

Only classify an element as `NOT_SUPPORTED` when reliable negative evidence exists.

## 10. Related Repository Files

Keep this matrix aligned with:

- `references/official-sources.md`
- `references/description-examples.md`
- `tests/real-oml-test-plan.md`
- `scripts/validate_repo.py`
- `SKILL.md`

Any change to the 40-element baseline must be reflected consistently in all applicable files and validation rules.
