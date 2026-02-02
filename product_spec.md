# Torus Data Platform - MVP Product Specification

## 1. Product Overview
**Goal**: Create a unified, simplified data portal for non-technical clients. The platform abstracts away complex data engineering concepts (medallion architecture, schemas, transformations) and provides a "single source of truth" for data consumption, governance, and management.

**Target Audience**: Business stakeholders, managers, and operational users who need access to data without needing to write SQL or understand data pipelines.

## 2. Technical Architecture (High-Level)
- **Data Backend**: Databricks (Data Lakehouse).
- **Governance Layer**: Azure Purview or OpenMetadata (Metadata, Lineage, Catalog).
- **Frontend (MVP)**: Streamlit.
- **Visualizations**: PowerBI Embedded.
- **AI/LLM**: Chatbot for Text-to-SQL and Q&A (integrated with the Glossary).

## 3. Core Features & Functional Requirements

### 3.1. Ingestion Hub (Sources)
**Objective**: Allow users to monitor data health at a glance and easily add new sources with a premium UI.

*   **Active Sources List (Card/Table Layout)**:
    *   **Visual Status**: Each source displays a prominent status indicator (Green/Red) and a "Sparkline" or simple bar visualization of the last 5 ingestion runs (Success/Fail) for immediate trend context.
    *   **Quick Actions**: "Report Issue" or "Retry" buttons directly on the card for failed sources.
    *   **Detail View**: A "Details" button opens a side-panel or modal showing the full description, schema, and detailed history. This keeps the main view clean.
*   **Add New Source (Visual Wizard)**:
    *   **UI Style**: A modal/pop-up window featuring a grid of "Cards" for each connector key.
    *   **Visuals**: Each card includes the official logo (e.g., Stripe, HubSpot) and a brief description.
    *   **Process**: Selecting a card launches a simple configuration form (API Key input) within the modal.
    *   **Connectors**:
        1.  Google Analytics
        2.  Salesforce
        3.  Stripe
        4.  Shopify
        5.  HubSpot

### 3.2. Data Explorer (Chat & Query)
**Objective**: Enable self-serve data retrieval without SQL knowledge.

*   **AI Data Assistant (Chatbot)**:
    *   Primary interface for querying data.
    *   User asks natural language questions (e.g., "What were the total sales in Spain last week?").
    *   Bot returns: Summary answer + Data Table + Simple Chart (Bar/Line) if applicable.
    *   Bot explains *how* it got the answer (transparency score).
*   **SQL Editor (Advanced Mode)**:
    *   Hidden or accessible via toggle for technical users.
    *   Read-only access to the curated data layer (Gold/Consumption).

### 3.3. Knowledge Base (Glossary & Business Rules)
**Objective**: Integrate governance directly into the consumption workflow.

*   **Contextual Definitions**:
    *   When a user hovers over a metric (e.g., "Churn Rate") in the Chat or Dashboard, show the approved business definition.
*   **Searchable Glossary**:
    *   Dedicated page to search for terms, metrics, and KPIs.
*   **Business Rules**:
    *   Display rules relevant to data quality (e.g., "Customer must have a valid email").

### 3.4. User Management & Security (Self-Service)
**Objective**: Empower clients to manage their own users and access levels, reducing support overhead.

*   **Entra ID (Azure AD) Integration**:
    *   Single Sign-On (SSO) for all users.
    *   Automatic syncing of users and groups from the client's Entra ID tenant if applicable.
*   **Role-Based Access Control (RBAC)**:
    *   **Admin**: Can add/remove sources, manage users, configure settings.
    *   **Editor**: Can create custom views or reports (if feature enabled).
    *   **Viewer**: Read-only access to dashboards and chat.
*   **Group Management**:
    *   UI to create and manage user groups (e.g., "Marketing Team", "Finance").
    *   Assign data access permissions at the group level (e.g., "Finance" sees "Revenue" tables).
    *   Audit logs of who added/removed users.

### 3.5. Integrated Dashboards
**Objective**: Single pane of glass for all reporting.

*   **Flexible Visualization**:
    *   Dashboards can be implemented using any technology (e.g., Native Streamlit, PowerBI Embedded, Custom Web Components).
    *   **Key Requirement**: Seamless integration into the application interface (no noticeable context switching).
    *   Organized by category/department within the Torus navigation.
    *   Unified authentication (SSO).

## 4. User Experience Principles
*   **Simplicity**: No technical jargon (e.g., no "Delta Tables", "Schema Evolution"). Use terms like "My Data", "Sources", "Reports".
*   **Trust**: Prominently display "Last Updated" and "Data Status" everywhere to build confidence.
*   **Actionable**: If a source fails, provide a clear "Report Issue" or "Retry" button (if applicable).

## 5. Development Roadmap (MVP)
1.  **Skeleton & Nav**: Set up Streamlit with auth placeholder.
2.  **Sources Module**: Mock backend for sources -> Connect to actual Databricks jobs API.
3.  **Chat Interface**: Implement basic Text-to-SQL on top of a sample Gold table.
4.  **Dashboard Integration**: Embed a sample PowerBI iframe.
5.  **Glossary**: standalone page + tooltip integration in Chat.
