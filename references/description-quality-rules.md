
# OutSystems 11 Description Quality Rules

## 1. Purpose

Define a consistent quality evaluation standard for descriptions generated, reviewed, or improved by the OutSystems Description Documenter Skill.

A non-empty description is not necessarily a good description.

Every description must be evaluated for accuracy, clarity, relevance, completeness, and conciseness.

These rules apply only to descriptions that can be inspected. They do not establish whether an element type supports the Description property.

## 2. Quality Dimensions

Evaluate each description using five dimensions.

| Dimension | Weight | Evaluation |
|---|---:|---|
| Accuracy | 30% | Supported by actual implementation and verified metadata. |
| Clarity | 25% | Easy to understand and unambiguous. |
| Relevance | 20% | Appropriate for the exact element type. |
| Completeness | 15% | Covers the important purpose and responsibility. |
| Conciseness | 10% | Avoids unnecessary wording and repetition. |
| **Total** | **100%** | |

## 3. Scoring

Score each dimension from 0 to 5.

Use the following guidance:

| Score | Meaning |
|---:|---|
| 0 | Missing, incorrect, or unusable. |
| 1 | Very poor; major deficiencies. |
| 2 | Weak; important information is missing. |
| 3 | Acceptable; communicates the basic purpose. |
| 4 | Good; clear and sufficiently complete. |
| 5 | Excellent; accurate, clear, relevant, and concise. |

Calculate the weighted score:

`Total Score = (Accuracy × 30 + Clarity × 25 + Relevance × 20 + Completeness × 15 + Conciseness × 10) / 5`

The resulting score is between 0 and 100.

Do not assign a score based on assumptions. If evidence is insufficient, record the assessment as `UNVERIFIED` rather than inventing a score.

## 4. Quality Classification

| Score | Classification | Required Action |
|---|---|---|
| 90–100 | Excellent | Preserve. |
| 80–89 | Good | Preserve. |
| 70–79 | Acceptable | Review improvement opportunities. |
| 50–69 | Weak | Improve using verified evidence. |
| 0–49 | Poor | Rewrite using verified evidence. |

A quality classification must not override the mandatory accuracy gate.

## 5. Mandatory Accuracy Gate

Accuracy is mandatory regardless of the total score.

If a description contains unsupported assumptions, fabricated business behavior, or contradictions with the implementation:

- Do not approve it.
- Mark it for improvement or manual review.
- Correct it only when sufficient evidence exists.
- Explain the evidence supporting the proposed correction.

A high score in other dimensions cannot compensate for inaccurate information.

If the implementation cannot be inspected sufficiently, do not claim that the description is verified.

## 6. Additional Quality Checks

Reject or flag descriptions that:

- Only repeat the element name.
- Contain generic wording without meaningful information.
- Describe the parent element instead of the individual element.
- Confuse an Entity with a Structure.
- Confuse an Attribute with a Parameter.
- Include unsupported business rules.
- Expose passwords, tokens, secrets, or other sensitive information.
- Contain unnecessary implementation details.
- Are copied unchanged across unrelated elements.
- Describe behavior that is not supported by available evidence.
- Use ambiguous abbreviations without context.

Do not expose sensitive configuration values when documenting Site Properties or other configuration elements.

## 7. Element-Specific Evaluation

Evaluate each description according to the exact element type and its actual responsibility.

### Data Model Elements

**Database Entities**

Explain the business concept represented by the entity and its purpose.

**Entity Attributes**

Explain the semantic meaning of the individual attribute, including its role where evidence is available.

**Static Entities**

Explain the purpose of the fixed-value entity.

**Static Entity Records**

Explain the meaning of the individual record only when sufficient evidence is available.

**Structures**

Explain the purpose of the data structure and the type of information it represents.

**Structure Attributes**

Explain the role of the individual field within the Structure.

**Entity Relationships**

Explain the relationship between the related entities only when the relationship is verified.

**Entity Diagrams**

Explain the purpose and scope of the diagram without assuming that it represents every relationship in the application.

### Application and Configuration Elements

**Applications and Modules**

Explain their responsibility and scope using available application metadata.

**UI Flows, Themes, and Resources**

Describe their actual UI or resource purpose.

**Site Properties**

Explain the configuration purpose without exposing sensitive values.

**Client Variables**

Explain the purpose of the client-side variable without exposing sensitive information.

**Roles**

Explain the access-control responsibility supported by available evidence.

### UI Elements

**Screens and Web Screens**

Explain the user-facing purpose and main responsibility.

**Blocks and Web Blocks**

Explain the reusable UI responsibility.

**Screen Preparations and Screen Actions**

Describe their actual responsibility and relevant interaction with the screen.

**UI Events and Event Parameters**

Explain the event purpose and the meaning of each parameter where verified.

### Logic and Action Elements

**Server Actions and Client Actions**

Explain the responsibility and important outcome.

**Action Input Parameters**

Explain the meaning and purpose of the individual input.

**Action Output Parameters**

Explain the meaning of the individual output.

**Local Variables**

Explain the purpose of the variable within its actual scope.

**SQL**

Explain the query's purpose and the relevant data operation without inventing business meaning.

### Background Processing and Integrations

**Timers and Processes**

Explain their actual background-processing responsibility.

**Process Entries and Execute Process Activities**

Describe their role in the process flow.

**Human Activities and Automatic Activities**

Explain the activity's responsibility only when supported by available process evidence.

**Consumed and Exposed REST API Methods**

Explain the method's integration purpose and actual responsibility.

**Consumed and Exposed SOAP Web Services**

Explain the service operation's purpose using verified integration metadata.

For element types not listed above, evaluate the description according to the actual element responsibility. Do not infer support or behavior from another element type.

## 8. Preservation Rules

- Preserve descriptions classified as Excellent or Good.
- Do not rewrite descriptions merely to change their wording.
- Review Acceptable descriptions only when a meaningful improvement is possible.
- Improve Weak descriptions using verified evidence.
- Rewrite Poor descriptions only when sufficient evidence exists.
- Flag uncertain descriptions for manual review.
- Never overwrite an accurate description with a less informative alternative.
- Never update a description unless the exact element type's Description support and update access are verified.

## 9. Evidence Requirements

Every proposed description change must be supported by available evidence.

Acceptable evidence may include:

- Element metadata.
- Action logic and flow structure.
- Entity and attribute definitions.
- Verified relationships.
- Screen and block definitions.
- Configuration metadata.
- Integration definitions.
- Relevant application documentation.

When evidence is incomplete:

- Record what is known.
- Identify what is missing.
- Avoid unsupported business interpretations.
- Mark the item for manual review when necessary.

Do not treat inability to read metadata as proof that the Description property does not exist.

## 10. Reporting

For each assessed description, record:

- Element name.
- Exact element type.
- Previous description.
- Proposed description, if applicable.
- Quality score, when assessable.
- Quality classification.
- Evidence used.
- Reason for the change or preservation.
- Review status.
- Whether an update was actually performed and verified.

Keep proposed changes separate from successfully saved changes.

Include aggregate quality statistics in the final audit report.

## 11. Core Principle

Documentation quality is measured by how accurately and efficiently it communicates the purpose of an element.

A longer description is not automatically better.

An unchanged description is a successful outcome when it is already accurate and useful.

Accuracy and evidence always take priority over wording improvements.
