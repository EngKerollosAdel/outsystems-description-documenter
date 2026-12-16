# OutSystems Description Documenter

An AI Skill for auditing, generating, improving, and validating documentation in OutSystems 11 applications.

The Skill helps AI coding agents review element descriptions, discover application elements, assess documentation quality, and add meaningful Action Flow comments while preserving application behavior.

## Overview

OutSystems applications contain many element types, including data model elements, UI components, actions, configuration, background processes, queries, and integrations.

Accurate descriptions improve:

- Maintainability.
- Knowledge transfer.
- Code and architecture reviews.
- Developer onboarding.
- Application documentation.
- Long-term support.

The OutSystems Description Documenter provides a structured, evidence-based approach to documenting OutSystems 11 applications.

## Key Capabilities

### 1. Comprehensive Element Discovery

The Skill instructs the AI agent to discover accessible element types instead of relying exclusively on a predefined list.

The initial coverage baseline contains 40 element types:

| # | Element Type | Category |
|---:|---|---|
| 1 | Database Entity | Data Model |
| 2 | Entity Attribute | Data Model |
| 3 | Static Entity | Data Model |
| 4 | Static Entity Record | Data Model |
| 5 | Structure | Data Model |
| 6 | Structure Attribute | Data Model |
| 7 | Entity Diagram | Data Model |
| 8 | Entity Relationship | Data Model |
| 9 | Application | Application |
| 10 | Module | Application |
| 11 | UI Flow | UI |
| 12 | Theme | UI and Configuration |
| 13 | Site Property | Configuration |
| 14 | Client Variable | Configuration |
| 15 | Role | Security and Configuration |
| 16 | Resource | Application Resources |
| 17 | Screen | UI |
| 18 | Web Screen | UI |
| 19 | Block | UI |
| 20 | Web Block | UI |
| 21 | Screen Preparation | UI Logic |
| 22 | Screen Action | UI Logic |
| 23 | Action Input Parameter | Action Metadata |
| 24 | Action Output Parameter | Action Metadata |
| 25 | Local Variable | Action Metadata |
| 26 | UI Event | UI Logic |
| 27 | Event Parameter | UI Logic |
| 28 | Server Action | Logic |
| 29 | Client Action | Logic |
| 30 | Timer | Background Processing |
| 31 | Process | Background Processing |
| 32 | Entry | Process Element |
| 33 | Execute Process Activity | Process Element |
| 34 | SQL | Query |
| 35 | Human Activity | Process Element |
| 36 | Automatic Activity | Process Element |
| 37 | Consumed REST API Method | Integration |
| 38 | Exposed REST API Method | Integration |
| 39 | Consumed SOAP Web Service | Integration |
| 40 | Exposed SOAP Web Service | Integration |

This is an initial baseline, not a limit. Additional element types discovered during inspection should also be recorded.

`Public` is a visibility property, not an independent element type.

### 2. Description Property Verification

The Skill does not assume that every OutSystems element supports a Description property.

Each exact element type must be assessed independently using available evidence.

The current coverage matrix records:

| Classification | Count | Meaning |
|---|---:|---|
| SUPPORTED | 18 | Official OutSystems 11 documentation explicitly lists Description for the exact element type. |
| NOT_SUPPORTED | 0 | Reliable evidence confirms that the exact element type does not expose Description. |
| CONDITIONAL | 0 | Support depends on a documented condition or context. |
| VERSION_DEPENDENT | 0 | Support differs between OutSystems 11 versions or releases. |
| UNVERIFIED | 22 | Available evidence is insufficient to establish support. |
| **Total** | **40** | |

These classifications represent documentation evidence, not actual OML read or update test results.

The Skill evaluates these separately:

- Property existence.
- Property read access.
- Property update access.

A tooling limitation must never be treated as proof that the OutSystems platform does not support a property.

See:

- `references/coverage-matrix.md`
- `references/official-sources.md`

### 3. Description Auditing and Improvement

The Skill can:

- Identify missing descriptions.
- Detect vague or generic descriptions.
- Review existing descriptions.
- Preserve accurate descriptions.
- Generate evidence-based descriptions.
- Improve clarity and technical accuracy.
- Avoid unsupported business assumptions.
- Identify items requiring manual review.

Descriptions must explain the actual responsibility of an element. The Skill must not invent business rules or undocumented behavior.

### 4. Data Model Documentation

The Skill covers:

- Database Entities.
- Entity Attributes.
- Static Entities.
- Static Entity Records.
- Structures.
- Structure Attributes.
- Entity Relationships.
- Entity Diagrams.

Parent and child elements must be evaluated independently. Description support for an Entity does not automatically establish support for its Attributes.

### 5. UI and Configuration Documentation

The Skill includes inspection of:

- UI Flows.
- Themes.
- Screens.
- Web Screens.
- Blocks.
- Web Blocks.
- Screen Preparations.
- Screen Actions.
- UI Events.
- Event Parameters.
- Site Properties.
- Client Variables.
- Roles.
- Resources.

Support must be verified for each exact element type before attempting to read or update its Description.

### 6. Action Flow Analysis and Comments

The Skill identifies potentially complex Action Flows using node counts and logical complexity.

The following thresholds are used as maintainability indicators:

| Flow Type | Threshold |
|---|---:|
| Preparation | More than 20 nodes |
| Screen Action | More than 20 nodes |
| Other Actions | More than 40 nodes |

These thresholds indicate when further inspection may be useful. They are not automatic instructions to add comments.

Comments should be added selectively when they explain:

- Important business rules.
- Complex transformations.
- Integration behavior.
- Exception handling.
- Order-sensitive operations.
- Non-obvious calculations.
- Important decisions and branching.

The Skill avoids redundant comments that simply repeat an action or node name.

### 7. Quality Assessment

Descriptions can be evaluated using these dimensions:

| Dimension | Weight |
|---|---:|
| Accuracy | 30% |
| Clarity | 25% |
| Relevance | 20% |
| Completeness | 15% |
| Conciseness | 10% |
| **Total** | **100%** |

### 8. Audit Reporting

The Skill produces structured reports covering:

- Element discovery coverage.
- Description support classifications.
- Property read-access results.
- Property update-access results.
- Missing descriptions.
- Description quality findings.
- Action Flow complexity findings.
- Documentation changes.
- Metadata integrity findings.
- Tooling limitations.
- Manual review items.

Reports must distinguish verified findings from unverified assumptions.

## Installation

The repository provides a portable Skill for supported AI coding agents.

### Prerequisites

- Git.
- An installed and configured AI coding agent.
- Access to this GitHub repository.
- An OutSystems 11 project or OML file for actual module inspection.

Repository:

https://github.com/EngKerollosAdel/outsystems-description-documenter

### Codex CLI Installation

#### Option A: User-Level Installation

Makes the Skill available across your Codex projects.

**Windows PowerShell:**

```powershell
$skillPath = "$HOME\.agents\skills\outsystems-description-documenter"

New-Item -ItemType Directory -Force -Path "$HOME\.agents\skills" | Out-Null

git clone https://github.com/EngKerollosAdel/outsystems-description-documenter.git $skillPath

Test-Path "$skillPath\SKILL.md"
```

Expected result:

```text
True
```

**macOS / Linux:**

```bash
mkdir -p ~/.agents/skills

git clone https://github.com/EngKerollosAdel/outsystems-description-documenter.git \
  ~/.agents/skills/outsystems-description-documenter
```

#### Option B: Project-Level Installation

Makes the Skill available only within a specific project.

From the project root:

**Windows PowerShell:**

```powershell
New-Item -ItemType Directory -Force -Path ".agents\skills" | Out-Null

git clone https://github.com/EngKerollosAdel/outsystems-description-documenter.git `
  ".agents\skills\outsystems-description-documenter"
```

**macOS / Linux:**

```bash
mkdir -p .agents/skills

git clone https://github.com/EngKerollosAdel/outsystems-description-documenter.git \
  .agents/skills/outsystems-description-documenter
```

Start Codex and use:

```text
/skills
```

Check whether `outsystems-description-documenter` is available.

### Claude Code Installation

#### Option A: User-Level Installation

Makes the Skill available across your Claude Code projects.

**Windows PowerShell:**

```powershell
$skillPath = "$HOME\.claude\skills\outsystems-description-documenter"

New-Item -ItemType Directory -Force -Path "$HOME\.claude\skills" | Out-Null

git clone https://github.com/EngKerollosAdel/outsystems-description-documenter.git $skillPath

Test-Path "$skillPath\SKILL.md"
```

Expected result:

```text
True
```

**macOS / Linux:**

```bash
mkdir -p ~/.claude/skills

git clone https://github.com/EngKerollosAdel/outsystems-description-documenter.git \
  ~/.claude/skills/outsystems-description-documenter
```

#### Option B: Project-Level Installation

Makes the Skill available only within a specific project.

From the project root:

**Windows PowerShell:**

```powershell
New-Item -ItemType Directory -Force -Path ".claude\skills" | Out-Null

git clone https://github.com/EngKerollosAdel/outsystems-description-documenter.git `
  ".claude\skills\outsystems-description-documenter"
```

**macOS / Linux:**

```bash
mkdir -p .claude/skills

git clone https://github.com/EngKerollosAdel/outsystems-description-documenter.git \
  .claude/skills/outsystems-description-documenter
```

Open Claude Code and verify that the Skill is discovered and available.

For either agent, if the Skill is not discovered:

1. Verify the installation directory.
2. Verify that `SKILL.md` exists.
3. Verify that the Skill frontmatter is valid.
4. Restart the agent if necessary.

Refer to the official agent documentation for current Skill discovery behavior and supported installation paths.

## Using the Skill

After installation, invoke the Skill through your AI coding agent.

### Example 1: Full Module Documentation Audit

```text
Use the outsystems-description-documenter Skill to audit this OutSystems 11 module.

Discover all available element types.

For each exact element type:
- Verify whether Description is supported.
- Record supporting evidence.
- Verify read access independently.
- Verify update access independently.
- Identify missing or weak descriptions.

Do not modify application behavior.

Produce a complete audit report.
```

### Example 2: Data Model Documentation

```text
Use the outsystems-description-documenter Skill.

Audit the data model documentation.

Include:
- Database Entities
- Entity Attributes
- Static Entities
- Static Entity Records
- Structures
- Structure Attributes
- Entity Relationships
- Entity Diagrams

Verify Description support independently for each element type.

Do not modify schema, data types, relationships, or application logic.
```

### Example 3: UI and Configuration Documentation

```text
Use the outsystems-description-documenter Skill.

Audit UI and configuration elements, including:
- UI Flows
- Themes
- Screens
- Web Screens
- Blocks
- Web Blocks
- Screen Preparations
- Screen Actions
- Site Properties
- Client Variables
- Roles
- Resources
- UI Events
- Event Parameters

Discover additional element types where possible.

Verify Description support and access before making any updates.
```

### Example 4: Action Flow Documentation

```text
Use the outsystems-description-documenter Skill.

Inspect Action Flows for:
- Node count
- Logical complexity
- Non-obvious business rules
- Complex transformations
- Integration behavior
- Exception handling
- Order-sensitive operations

Recommend comments only where they add meaningful information.

Do not refactor or change application behavior.
```

### Example 5: Documentation-Only Update

```text
Use the outsystems-description-documenter Skill.

Improve missing and weak descriptions only where:
- The exact element type supports Description.
- Read and update access are verified.
- The description is supported by available evidence.

Preserve accurate existing descriptions.

Do not change application logic, data structures, integrations, permissions, or configuration values.

After updating, verify the saved descriptions and compare metadata against the original module.
```

## Repository Structure

```text
outsystems-description-documenter/
├── SKILL.md
├── README.md
├── LICENSE
├── references/
│   ├── official-sources.md
│   ├── description-quality-rules.md
│   ├── coverage-matrix.md
│   └── outsystems-element-description-matrix.md
├── examples/
│   ├── description-examples.md
│   ├── action-comment-examples.md
│   └── sample-audit-report.md
├── scripts/
│   └── validate_repo.py
├── tests/
│   └── real-oml-test-plan.md
└── .github/
    └── workflows/
        └── validate.yml
```

Only `.github/workflows/validate.yml` is the active GitHub Actions workflow location. A directory named `github/workflows` without the leading dot is not recognized by GitHub Actions.

## Updating the Skill

If installed using Git, update the repository from its installation directory.

**Codex CLI — User-Level:**

```powershell
cd "$HOME\.agents\skills\outsystems-description-documenter"
git pull origin main
```

**Codex CLI — Project-Level:**

```powershell
cd ".agents\skills\outsystems-description-documenter"
git pull origin main
```

**Claude Code — User-Level:**

```powershell
cd "$HOME\.claude\skills\outsystems-description-documenter"
git pull origin main
```

**Claude Code — Project-Level:**

```powershell
cd ".claude\skills\outsystems-description-documenter"
git pull origin main
```

If the repository's default branch is not `main`, use the actual default branch.

## Validation and Testing

The repository includes a validation script and a GitHub Actions workflow.

Run the repository validator from the repository root:

```bash
python scripts/validate_repo.py --root .
```

Check whitespace and patch errors:

```bash
git diff --check
```

Review changed files:

```bash
git status --short
```

The repository validator checks documentation and structural consistency. It does not prove that every OutSystems element supports Description, nor does it execute real OML read/write operations.

Use `tests/real-oml-test-plan.md` for controlled validation against actual OutSystems 11 modules.

## Important Limitations

This Skill provides instructions and documentation standards for AI coding agents.

It does not independently provide:

- An OutSystems OML parser.
- A Service Studio automation engine.
- A direct connection to an OutSystems environment.
- Guaranteed read or write access to module metadata.
- Proof of Description property support for every element type.
- Automatic validation of application behavior.
- Permission to modify application logic.

Actual capabilities depend on the installed AI agent, available tools, module access, and the OutSystems 11 version.

A property must not be classified as unsupported merely because the available tool cannot inspect or update it.

## Documentation and References

The Skill uses OutSystems 11 documentation as its primary platform reference.

Repository references:

- `references/official-sources.md`
- `references/description-quality-rules.md`
- `references/coverage-matrix.md`
- `references/outsystems-element-description-matrix.md`
- `examples/description-examples.md`
- `examples/action-comment-examples.md`
- `examples/sample-audit-report.md`
- `tests/real-oml-test-plan.md`

Official OutSystems documentation:

https://success.outsystems.com/documentation/11/

Official Codex documentation:

https://developers.openai.com/codex/

Official Claude Code documentation:

https://docs.anthropic.com/en/docs/claude-code/overview

## Contributing

Contributions are welcome.

When adding support for a new element type:

1. Identify the exact OutSystems 11 element type.
2. Verify Description property support.
3. Record official or reproducible evidence.
4. Verify read and update access separately.
5. Add the element to `references/coverage-matrix.md`.
6. Update the relevant Skill instructions.
7. Add representative examples where appropriate.
8. Add test cases to `tests/real-oml-test-plan.md`.
9. Update validation rules if required.
10. Run repository validation.

Do not introduce unsupported platform claims.

## License

See the `LICENSE` file for license terms.
