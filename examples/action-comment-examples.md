# OutSystems 11 Action Flow Comment Examples

This document defines practical examples for adding meaningful comments inside OutSystems 11 Action Flows.

The objective is to explain non-obvious logic and important business decisions without creating unnecessary documentation noise.

## 1. Core Commenting Principles

A useful comment explains:

- Why a processing step exists.
- Why a particular business rule is applied.
- Why the execution order matters.
- Why a specific integration or transformation is required.
- What an important processing section is responsible for.

A comment should not simply repeat the name or behavior of the next node.

## 2. Example: Complex Business Rule

### Scenario

An Action calculates the eligibility of a customer using multiple conditions.

**Weak Comment:**

```text
Check customer eligibility.
```

**Better Comment:**

```text
Apply the eligibility rules before allowing the customer to proceed with the requested operation.
```

**Placement:**

Immediately before the decision or processing section that evaluates the eligibility rules.

## 3. Example: Data Transformation

### Scenario

An Action retrieves multiple records, transforms them into a different Structure, and prepares the result for an external operation.

**Weak Comment:**

```text
Loop through records.
```

**Better Comment:**

```text
Transform the retrieved records into the external service request format.
```

**Placement:**

Before the transformation section.

## 4. Example: Integration Call

### Scenario

An Action sends a request to an external service and processes its response.

**Weak Comment:**

```text
Call API.
```

**Better Comment:**

```text
Submit the prepared request to the external service and process its response before continuing.
```

**Placement:**

Before the integration call or the relevant processing section.

Only mention retry behavior, authentication, or error handling when confirmed by the implementation.

## 5. Example: Exception Handling

### Scenario

An Action catches an integration exception and applies a specific fallback process.

**Weak Comment:**

```text
Handle error.
```

**Better Comment:**

```text
Apply the fallback processing path when the external operation cannot be completed successfully.
```

**Placement:**

Before the exception-handling section.

## 6. Example: Order-Dependent Processing

### Scenario

An Action performs validation, updates a record, and then publishes an event. The order is important.

**Weak Comment:**

```text
Update record.
```

**Better Comment:**

```text
Complete the record update before publishing the event to ensure the event reflects the persisted state.
```

**Placement:**

Before the relevant processing sequence.

Use this wording only if the actual implementation guarantees the stated persistence behavior.

## 7. Example: Nested Conditions

### Scenario

An Action contains multiple nested decisions that determine the next processing path.

**Weak Comment:**

```text
Check conditions.
```

**Better Comment:**

```text
Determine the processing path based on the customer's current status and the operation eligibility rules.
```

**Placement:**

Before the nested decision section.

## 8. When NOT to Add Comments

Do not add comments for:

- Straightforward assignments.
- Simple variable initialization.
- Obvious record retrieval.
- Self-explanatory conditions.
- Simple loops with no special behavior.
- Nodes whose purpose is already clear from their names and context.

### Example

An Action contains:

1. Assign a default value.
2. Retrieve a record using its identifier.
3. Return the retrieved record.

If the implementation is straightforward, meaningful Action and parameter descriptions may be sufficient.

Additional flow comments are unnecessary.

## 9. Comment Density

Do not use a fixed number of comments per Action.

The number of comments must depend on the number of meaningful logical sections requiring explanation.

Prefer:

- One comment for one logical processing section.
- A comment before a complex decision group.
- A comment before a non-obvious transformation.
- A comment before an important integration or exception-handling section.

Avoid:

- One comment per node.
- Repeating the same explanation.
- Excessive comments around obvious operations.
- Comments that describe outdated or hypothetical behavior.

## 10. Comment Decision Checklist

Before adding a comment, ask:

1. Is the logic difficult to understand without additional context?
2. Does the section implement a non-obvious business rule?
3. Is there an important reason behind the execution order?
4. Is the purpose of the processing section unclear from its nodes?
5. Can the comment explain something that the node names cannot?

If none of these apply, do not add a comment.

## 11. Important Maintenance Rule

Comments must describe the current implementation, not the original intention of an outdated design.

When modifying existing documentation:

- Preserve useful comments.
- Correct comments that contradict the current implementation.
- Remove or replace outdated comments only when the actual behavior is verified.
- Never change application logic to make it match an existing comment.

## 12. Core Rule

Comments exist to reduce the effort required to understand complex logic.

The goal is not to maximize comment quantity.

The goal is to make important processing decisions understandable to the next developer.
