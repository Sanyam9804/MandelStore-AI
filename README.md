# 🛍️ MandelStore AI

> Agentic Customer Support Assistant powered by Google Gemini, Python, and Streamlit.

![Demo](screenshots/demo.png)

---

## 📌 Project Overview

MandelStore AI is an intelligent customer support assistant for an online retail store.

Instead of hardcoding responses, the agent analyzes customer queries, determines the required action, executes one or more tools, and generates natural, customer-friendly responses using Google's Gemini LLM.

This project was developed as part of the Mandelbulb Technologies Agentic AI Engineer Assignment.

---

# 🚀 Features

✅ Order Tracking

✅ Product Search

✅ Product Details

✅ Cheaper Alternative Recommendation

✅ Multi-Step Tool Chaining

✅ Smart Keyword Search

✅ Gemini AI Response Generation

✅ ChatGPT-style Streamlit Interface

✅ Logging

✅ Unit Testing

✅ Modular Architecture

---

# 🏗 System Architecture

```
                   User
                     │
                     ▼
           Streamlit Chat UI
                     │
                     ▼
              AI Agent (agent.py)
                     │
          Intent Detection (Python)
                     │
     ┌───────────────┼───────────────┐
     ▼               ▼               ▼
 get_order()   get_product()   search_products()
     │               │               │
     └───────────────┼───────────────┘
                     ▼
          Tool Chaining & Aggregation
                     ▼
      Gemini 2.5 Flash Response Generator
                     ▼
          Customer-Friendly Response
```

---

# 📂 Project Structure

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
│   └── agent.log
│
├── README.md
├── requirements.txt
└── design_document.pdf
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/MandelStore-AI.git

cd MandelStore-AI
```

Create Virtual Environment

```bash
python -m venv .venv
```

Activate

### macOS / Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file

```text
GEMINI_API_KEY=YOUR_API_KEY
```

---

# ▶️ Run Application

```bash
streamlit run app.py
```

---

# 🧪 Run Unit Tests

```bash
pytest
```

Coverage

```bash
pytest --cov=. --cov-report=term-missing
```

---

# 💬 Example Questions

## Order Tracking

```
Where is order ORD-1002?
```

---

## Product Details

```
Tell me about product P101
```

---

## Product Search

```
Show Nike shoes
```

```
Show laptops
```

```
Books under 600
```

---

## Cheaper Alternative

```
Is there a cheaper alternative to order ORD-1002?
```

---

# 🛠 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend |
| Streamlit | Web Interface |
| Google Gemini 2.5 Flash | AI Response Generation |
| JSON | Mock Database |
| Pytest | Unit Testing |
| Logging | Application Logs |
| Git | Version Control |

---

# 📷 Screenshots

## Home

![Home](screenshots/home.png)

---

## Order Tracking

![Order Tracking](screenshots/order_tracking.png)

---

## Product Search

![Product Search](screenshots/product_search.png)

---

## Cheaper Alternative

![Cheaper Alternative](screenshots/cheaper_alternative.png)

# 🧠 AI Workflow

1. User submits a query.
2. Agent detects the user's intent.
3. Appropriate tool(s) are selected.
4. Tools fetch relevant data.
5. Tool chaining is performed if required.
6. Gemini generates a customer-friendly response.
7. Response is displayed in the Streamlit interface.

---

# 🔒 Error Handling

- Invalid Order ID
- Invalid Product ID
- Empty Product Search
- Missing Data
- Gemini API Failure (Fallback Response)
- Unknown User Query

---

# 📈 Future Improvements

- Real Database (PostgreSQL / MongoDB)
- User Authentication
- Order Cancellation
- Return & Refund Support
- Voice Assistant
- Multilingual Support
- Recommendation Engine
- RAG-based Product Knowledge
- LangGraph / CrewAI Integration
- Docker Deployment

---

# 👨‍💻 Author

**Sanyam Kothari**

B.Tech Computer Science Engineering

Poornima Institute of Engineering and Technology

Jaipur, Rajasthan

---

# 📄 License

This project was developed for educational and placement assessment purposes.