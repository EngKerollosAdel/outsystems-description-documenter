
# OutSystems 11 Description Examples

## 1. Purpose

This document provides illustrative examples of clear, meaningful, and maintainable descriptions for OutSystems 11 application elements.

These examples demonstrate documentation quality and element-specific writing style. They do not establish platform support.

Before creating or updating a Description:

1. Identify the exact element type.
2. Check its support status in `references/coverage-matrix.md`.
3. Verify that the Description property exists.
4. Verify read and update access independently.
5. Confirm the element's actual purpose using implementation evidence.
6. Adapt the example to the actual application.

Never copy an example blindly or invent business meaning.

## 2. Data Model Elements

### 2.1 Database Entity

**Example element:** `Customer`

> Stores customer records managed by the application, including identifying information and customer-related attributes.

**Example element:** `Invoice`

> Stores invoice records associated with the application's billing operations.

**Support status:** UNVERIFIED.

Do not assume Entity support from Entity Attribute support.

### 2.2 Entity Attribute

**Example element:** `Customer.Email`

> Stores the customer's email address used for communication.

**Example element:** `Invoice.TotalAmount`

> Stores the total monetary amount calculated for the invoice.

**Example element:** `Invoice.StatusId`

> References the current processing status assigned to the invoice.

**Support status:** SUPPORTED.

Describe the individual attribute, not the parent Entity.

### 2.3 Static Entity

**Example element:** `InvoiceStatus`

> Defines the predefined statuses used to represent the processing lifecycle of an invoice.

**Support status:** SUPPORTED.

### 2.4 Static Entity Record

**Example element:** `InvoiceStatus.Pending`

> Represents an invoice that has been registered but has not completed the required processing steps.

**Example element:** `InvoiceStatus.Approved`

> Represents an invoice that has completed the configured approval process.

**Support status:** UNVERIFIED.

Verify record-level support independently from Static Entity support.

### 2.5 Structure

**Example element:** `CustomerSummary`

> Represents customer summary information exchanged between application components, including customer identification and relevant contact details.

**Example element:** `InvoiceRequest`

> Defines the data structure used to provide the information required when submitting an invoice request.

**Support status:** SUPPORTED.

Do not assume every Structure is an API request or response.

### 2.6 Structure Attribute

**Example element:** `CustomerSummary.CustomerId`

> Identifies the customer represented by the CustomerSummary structure.

**Example element:** `InvoiceRequest.InvoiceDate`

> Contains the invoice date provided as part of the invoice request.

**Support status:** SUPPORTED.

Describe the individual field's semantic meaning.

### 2.7 Entity Diagram

**Example element:** `CustomerDataModel`

> Represents a visual data model view used to understand the relevant customer-related entities and their relationships.

**Support status:** UNVERIFIED.

Verify diagram-level Description support independently.

### 2.8 Entity Relationship

**Example element:** `Customer_Invoice`

> Represents the relationship between customer records and their associated invoice records.

**Support status:** UNVERIFIED.

Use only when the relationship is confirmed by the actual data model.

## 3. Application Elements

### 3.1 Application

**Example element:** `CustomerManagementApp`

> Provides the application functionality used to manage customer information and perform the configured customer-related operations.

**Support status:** UNVERIFIED.

### 3.2 Module

**Example element:** `CustomerManagement`

> Contains the application components responsible for customer management, including the relevant data model, business logic, and user interface elements.

**Support status:** UNVERIFIED.

Describe only responsibilities actually implemented by the module.

## 4. UI Elements

### 4.1 UI Flow

**Example element:** `BackOfficeFlow`

> Groups the user interface navigation and screens associated with the application's back-office functionality.

**Support status:** UNVERIFIED.

### 4.2 Theme

**Example element:** `CorporateTheme`

> Defines the shared visual presentation resources and styling applied to the application interface.

**Support status:** UNVERIFIED.

Do not infer Theme support from Screen or Block support.

### 4.3 Screen

**Example element:** `CustomerDetails`

> Displays the selected customer's details, including available identifying and contact information.

**Example element:** `InvoiceList`

> Displays invoice records available to the current user and provides the configured browsing and filtering functionality.

**Support status:** SUPPORTED.

Describe the screen's user-facing purpose.

### 4.4 Web Screen

**Example element:** `CustomerManagement`

> Provides the web interface used to manage customer records and access the available customer-related operations.

**Support status:** SUPPORTED.

Apply this example only to the actual Web Screen element type. Preserve the Traditional Web context.

### 4.5 Block

**Example element:** `CustomerHeader`

> Displays customer identification information shared across the relevant application screens.

**Example element:** `StatusBadge`

> Presents the current status of a record using the visual representation configured by the application.

**Support status:** SUPPORTED.

Explain the Block's reusable UI responsibility.

### 4.6 Web Block

**Example element:** `CustomerSummaryBlock`

> Provides a reusable web interface component for presenting the main information associated with a customer record.

**Support status:** SUPPORTED.

Preserve the Traditional Web context.

## 5. Configuration and Security Elements

### 5.1 Site Property

**Example element:** `MaxRetryCount`

> Defines the maximum number of retry attempts allowed when the application performs the configured processing operation.

**Example element:** `ExternalServiceTimeout`

> Defines the timeout limit used when communicating with the configured external service.

**Support status:** SUPPORTED.

Never include sensitive configured values.

### 5.2 Client Variable

**Example element:** `SelectedCustomerId`

> Stores the identifier of the customer currently selected by the user during the active client-side interaction.

**Example element:** `IsFilterPanelExpanded`

> Tracks whether the filter panel is currently expanded in the user interface.

**Support status:** SUPPORTED.

Describe the state represented by the variable. Do not expose sensitive runtime values.

### 5.3 Role

**Example element:** `CustomerService`

> Represents the application role assigned to users who perform customer service operations, subject to the permissions configured for this role.

**Example element:** `Approver`

> Represents the application role associated with users authorized to perform the approval operations configured for this role.

**Support status:** SUPPORTED.

A Role name alone does not establish its permissions. Inspect the actual security configuration. Do not modify Role permissions.

### 5.4 Resource

**Example element:** `CompanyLogo`

> Provides the company logo asset used by the application interface.

**Example element:** `CountryCodes`

> Provides the country reference data resource consumed by the application.

**Support status:** UNVERIFIED.

Verify the actual Resource type and purpose before applying a description.

## 6. UI Logic and Action Metadata

### 6.1 Screen Preparation

**Example element:** `CustomerDetails.Preparation`

> Retrieves and prepares the customer information required before the Customer Details screen is displayed.

**Support status:** UNVERIFIED.

Do not claim authorization or validation behavior unless the actual flow confirms it.

### 6.2 Screen Action

**Example element:** `SaveCustomer`

> Processes the customer information submitted from the screen and performs the configured save operation.

**Example element:** `ApplyFilters`

> Applies the selected filtering criteria to refresh the records displayed on the screen.

**Support status:** UNVERIFIED.

### 6.3 Action Input Parameter

**Example element:** `CustomerId`

> Identifies the customer record to be processed by the action.

**Example element:** `SearchKeyword`

> Contains the search text used to filter the requested records.

**Support status:** UNVERIFIED.

Verify input parameter support independently.

### 6.4 Action Output Parameter

**Example element:** `Customer`

> Returns the customer record retrieved by the action.

**Example element:** `IsSuccessful`

> Indicates whether the requested operation completed successfully according to the action's result handling.

**Example element:** `ErrorMessage`

> Returns the error message produced when the operation cannot be completed successfully.

**Support status:** UNVERIFIED.

Verify output parameter support independently from input parameter support.

### 6.5 Local Variable

**Example element:** `TotalAmount`

> Holds the calculated total amount used during the current action execution.

**Example element:** `RetryCounter`

> Tracks the number of retry attempts performed during the current processing operation.

**Support status:** UNVERIFIED.

Do not infer Local Variable support from Action Parameter support.

### 6.6 UI Event

**Example element:** `OnCustomerSelected`

> Signals that a customer has been selected so that the consuming component can respond to the selection.

**Example element:** `OnFilterChanged`

> Notifies the consuming component that the filtering criteria have changed.

**Support status:** UNVERIFIED.

Do not invent event subscribers or execution behavior.

### 6.7 Event Parameter

**Example element:** `SelectedCustomerId`

> Provides the identifier of the customer associated with the selection event.

**Example element:** `SelectedStatusId`

> Provides the status identifier associated with the filter change event.

**Support status:** UNVERIFIED.

Verify Event Parameter support independently from UI Event support.

## 7. Logic Elements

### 7.1 Server Action

**Example element:** `GetCustomerById`

> Retrieves the customer record matching the supplied identifier and returns the available customer information.

**Example element:** `CreateInvoice`

> Creates an invoice using the supplied invoice information and returns the result of the configured creation operation.

**Example element:** `ValidateCustomer`

> Validates the supplied customer information against the validation rules implemented by the action.

**Support status:** SUPPORTED.

Describe the Action's actual responsibility, important inputs, expected output, and significant business rules only when verified.

### 7.2 Client Action

**Example element:** `RefreshCustomerList`

> Refreshes the customer list displayed by the client interface using the current selection and filtering context.

**Example element:** `ResetFilters`

> Clears the current filter selections and restores the default filtering state.

**Support status:** SUPPORTED.

### 7.3 Timer

**Example element:** `SyncExternalInvoices`

> Executes the configured background synchronization operation to retrieve and process invoice information from the external system.

**Example element:** `CleanupExpiredSessions`

> Performs the configured cleanup operation for expired session records.

**Support status:** SUPPORTED.

Describe the Timer's processing responsibility. Document its schedule only when verified.

### 7.4 Process

**Example element:** `InvoiceApprovalProcess`

> Coordinates the invoice approval process according to the configured activities and processing rules.

**Support status:** SUPPORTED.

Explain the overall process responsibility without inventing workflow stages.

## 8. Process Elements

### 8.1 Entry

**Example element:** `InvoiceProcessEntry`

> Represents the entry point through which the configured process execution begins.

**Support status:** SUPPORTED.

Preserve the documented Traditional Web context.

### 8.2 Execute Process Activity

**Example element:** `StartInvoiceApproval`

> Starts the configured invoice approval process using the supplied process information.

**Support status:** SUPPORTED.

Describe the actual process execution responsibility.

### 8.3 Human Activity

**Example element:** `ReviewInvoice`

> Represents the human review task in which the assigned user evaluates invoice information and performs the configured review decision.

**Support status:** UNVERIFIED.

Do not assume the assigned user, approval hierarchy, or decision options without inspecting the process configuration.

### 8.4 Automatic Activity

**Example element:** `CalculateInvoiceTotal`

> Executes the automated processing required to calculate the invoice total using the configured calculation logic.

**Example element:** `SynchronizeInvoiceStatus`

> Performs the configured automated status synchronization for the invoice record.

**Support status:** UNVERIFIED.

Explain the actual automated responsibility and outcome.

## 9. Query Elements

### 9.1 SQL

**Example element:** `GetCustomerInvoices`

> Retrieves invoice records associated with the specified customer according to the query's filtering conditions.

**Example element:** `GetPendingInvoices`

> Retrieves invoice records that match the configured pending-status criteria.

**Support status:** SUPPORTED.

Describe the query's actual data retrieval purpose. Do not expose sensitive data or invent filtering conditions.

## 10. Integration Elements

### 10.1 Consumed REST API Method

**Example element:** `GetCustomer`

> Invokes the configured external REST API method to retrieve customer information using the supplied request parameters.

**Example element:** `SubmitInvoice`

> Sends invoice information to the configured external REST API method and processes the returned response.

**Support status:** UNVERIFIED.

Do not expose authentication credentials, tokens, or sensitive endpoint information.

### 10.2 Exposed REST API Method

**Example element:** `GetCustomerDetails`

> Exposes a REST API operation that returns customer details available through the configured application endpoint.

**Example element:** `CreateInvoice`

> Exposes a REST API operation that accepts invoice information and executes the configured invoice creation operation.

**Support status:** UNVERIFIED.

Do not claim that an endpoint is publicly accessible unless its exposure and security configuration confirm this.

### 10.3 Consumed SOAP Web Service

**Example element:** `CustomerService`

> Represents the external SOAP web service consumed by the application to access the configured customer-related operations.

**Support status:** UNVERIFIED.

Describe the service's actual integration purpose.

### 10.4 Exposed SOAP Web Service

**Example element:** `CustomerManagementService`

> Exposes the configured SOAP web service operations used by external consumers to interact with the application's customer management functionality.

**Support status:** UNVERIFIED.

Verify actual service exposure and security configuration.

## 11. Examples of Weak Descriptions

The following descriptions are insufficient and should normally be improved.

| Element | Weak Description | Problem |
|---|---|---|
| Entity | Stores data. | Does not explain the business concept. |
| Attribute | Customer name. | Does not explain the field's role. |
| Structure | Customer structure. | Repeats the element name. |
| Structure Attribute | Identifier. | Does not clarify what is identified. |
| Site Property | Configuration value. | Does not explain the setting's purpose. |
| Client Variable | Variable used by the client. | Does not explain the represented state. |
| Role | User role. | Does not explain the responsibility. |
| UI Flow | Main flow. | Does not explain the navigation responsibility. |
| Theme | Application theme. | Does not explain the presentation responsibility. |
| Action | Performs processing. | Does not explain the Action's responsibility. |
| Timer | Runs periodically. | Does not explain what it processes. |
| Process | Handles workflow. | Does not explain the process purpose. |
| Integration | Calls an API. | Does not explain the external interaction. |
| Resource | File resource. | Does not explain the asset's purpose. |

## 12. Quality Checklist

Before accepting any description, evaluate the following:

| Check | Requirement |
|---|---|
| Accuracy | Does the description match the actual element and implementation? |
| Clarity | Can another developer understand the purpose? |
| Relevance | Does it explain this specific element? |
| Completeness | Does it include the essential context? |
| Conciseness | Does it avoid unnecessary wording? |
| Evidence | Is the description supported by actual evidence? |
| Element specificity | Does it reflect the element type? |
| Consistency | Does it use terminology consistently with related elements? |
| Security | Does it avoid exposing secrets or sensitive values? |

### Quality Scoring

Use the following weights:

| Dimension | Weight |
|---|---:|
| Accuracy | 30% |
| Clarity | 25% |
| Relevance | 20% |
| Completeness | 15% |
| Conciseness | 10% |
| **Total** | **100%** |

Refer to `references/description-quality-rules.md` for detailed scoring rules.

## 13. Core Rules

1. These examples demonstrate documentation style, not OutSystems platform support.
2. `references/coverage-matrix.md` is the source of truth for element types and support classifications.
3. Verify the exact element type before accessing its Description property.
4. Verify property existence separately from read and update access.
5. Never infer support from a parent, child, or similar element.
6. Never use ODC documentation as proof of OutSystems 11 behavior.
7. Never invent business meaning.
8. Never expose secrets or sensitive configuration values.
9. Preserve accurate existing descriptions.
10. Use implementation evidence before creating or improving descriptions.
11. Do not modify application logic or configuration as part of documentation work.
12. If the element's purpose is unclear, request manual review instead of guessing.
13. Do not add descriptions to elements whose Description property is unsupported or unverified.
14. Keep descriptions concise, meaningful, and specific to the element.
15. Report incomplete coverage and tooling limitations honestly.
