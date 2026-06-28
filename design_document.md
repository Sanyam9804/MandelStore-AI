# MandelStore AI – Agentic Customer Support Assistant

## Software Design Document

---

# Project Information

| Field | Details |
|--------|---------|
| **Project Name** | MandelStore AI – Agentic Customer Support Assistant |
| **Author** | Sanyam Kothari |
| **Company** | Mandelbulb Technologies |
| **Role** | Agentic AI Engineer Assignment |
| **College** | Poornima Institute of Engineering and Technology |
| **Department** | B.Tech Computer Science Engineering |
| **Submission Date** | June 2026 |

---

# Table of Contents

1. Problem Statement
2. Objectives
3. System Architecture
4. Project Workflow
5. Tool Chaining
6. Folder Structure
7. Technology Stack
8. Design Decisions
9. Error Handling
10. Testing Strategy
11. Future Enhancements
12. Conclusion

---

# 1. Problem Statement

Modern e-commerce platforms receive thousands of customer support requests regarding order tracking, product information, product recommendations, and purchase decisions.

Traditional rule-based chatbots often fail to understand customer intent and cannot execute multiple backend operations required to answer complex customer queries.

The objective of this project is to build an intelligent AI Agent capable of selecting the correct tools, chaining multiple tool calls, and generating professional customer-friendly responses without fabricating information.

---

# 2. Objectives

The project is designed to:

- Understand customer intent.
- Automatically select the correct backend tool.
- Execute multiple tools whenever required.
- Generate customer-friendly responses using Gemini.
- Avoid hallucination by using only tool outputs.
- Handle invalid orders, products, and searches gracefully.

---

# 3. System Architecture

```text
                    User
                      │
                      ▼
          Streamlit Web Interface
                      │
                      ▼
             AI Agent (run_agent)
                      │
        ┌─────────────┼─────────────┐
        ▼             ▼             ▼
   get_order()   get_product()   search_products()
        │             │             │
        └─────────────┼─────────────┘
                      ▼
          Tool Chaining & Reasoning
                      ▼
      Google Gemini 2.5 Flash LLM
                      ▼
        Customer-Friendly Response
```

---

# 4. Project Workflow

### Step 1

The customer submits a question using the Streamlit interface.

Example:

```
Where is order ORD-1002?
```

---

### Step 2

The AI Agent identifies the user's intent.

Possible intents include:

- Order Tracking
- Product Details
- Product Search
- Cheaper Alternative

---

### Step 3

The agent selects the required backend tool.

Examples:

- get_order()
- get_product()
- search_products()

---

### Step 4

If the request is complex, multiple tools are chained automatically.

Example:

```
Order
   │
   ▼
Product
   │
   ▼
Search Similar Products
   │
   ▼
Generate Response
```

---

### Step 5

Gemini converts the structured tool output into a natural, professional customer response.

---

# 5. Tool Chaining

### Simple Query

```
User
 │
 ▼
get_order()
 │
 ▼
Response
```

### Complex Query

```
User
 │
 ▼
get_order()
 │
 ▼
get_product()
 │
 ▼
search_products()
 │
 ▼
Generate Response
```

The modular architecture enables the AI Agent to solve complex customer requests by combining multiple backend tools.

---

# 6. Folder Structure

```text
MandelStore-AI/
│
├── app.py
├── agent.py
├── tools.py
├── response.py
├── logger.py
├── config.py
│
├── data/
│   ├── orders.json
│   └── products.json
│
├── tests/
│   ├── test_agent.py
│   ├── test_tools.py
│   └── test_response.py
│
├── logs/
│
├── README.md
├── requirements.txt
└── design_document.md
```

---

# 7. Technology Stack

| Component | Technology |
|-----------|------------|
| Programming Language | Python 3 |
| Frontend | Streamlit |
| AI Model | Google Gemini 2.5 Flash |
| Data Storage | JSON |
| Testing | Pytest |
| Logging | Python Logging |
| Version Control | Git & GitHub |

---

# 8. Design Decisions

## Modular Architecture

The application is divided into multiple independent modules.

- app.py
- agent.py
- tools.py
- response.py
- logger.py
- config.py

Each module has a single responsibility, making the project easier to maintain and extend.

---

## Tool-Based Design

Instead of hardcoded responses, the AI Agent dynamically selects and executes backend tools depending on customer intent.

---

## JSON Database

JSON files are used to simulate an e-commerce database.

This makes the project lightweight and easy to replace with PostgreSQL or MongoDB in production.

---

## Gemini Integration

Google Gemini is used only for generating natural language responses after backend tools have collected the required information.

This reduces hallucinations and improves response quality.

---

# 9. Error Handling

The application handles:

- Invalid Order IDs
- Invalid Product IDs
- Empty Search Results
- Missing Product Information
- Gemini API Failures
- Unknown User Queries

Fallback responses ensure a smooth user experience.

---

# 10. Testing Strategy

Automated testing was implemented using **Pytest**.

The following components are covered:

- Order Retrieval
- Product Retrieval
- Product Search
- AI Agent Workflow
- Invalid Inputs
- Response Generation
- Error Handling

Unit tests improve reliability and maintainability of the application.

---

# 11. Future Enhancements

Possible future improvements include:

- PostgreSQL Integration
- MongoDB Support
- User Authentication
- Real-Time Order APIs
- Docker Deployment
- Kubernetes Deployment
- Retrieval-Augmented Generation (RAG)
- Vector Database Integration
- LangGraph Agent Workflow
- CrewAI Multi-Agent Collaboration
- Voice Assistant
- Multilingual Support

---

# 12. Conclusion

MandelStore AI demonstrates the implementation of an intelligent customer support assistant capable of selecting appropriate tools, chaining multiple backend operations, and generating professional customer-friendly responses.

The modular architecture, AI integration, automated testing, and Streamlit interface provide a scalable foundation for future development while successfully fulfilling the requirements of the Mandelbulb Technologies Agentic AI Engineer assignment.