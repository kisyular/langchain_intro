# LangChain Learning Repository

I wanted to learn how to build AI applications with LangChain, so I created this repository covering fundamental concepts through advanced agent implementations with production-ready guardrails.

## Table of Contents

- [Overview](#overview)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation--setup)
- [Notebooks Overview](#notebooks-overview)
- [Database Schema](#database-schema)
- [Key Concepts](#key-concepts)
- [Best Practices](#best-practices)

## Overview

This repository created contains two Jupyter notebooks that progressively teach LangChain concepts from basics to advanced implementations. I tried to make the material to cover fundamental LLM interactions, prompt engineering, chains, and also added ReAct agents and how to implement them with security guardrails.

**What You'll Learn:**
- LangChain fundamentals: LLM calls, messages, prompts, and structured outputs
- Building reusable chains with sequential and parallel execution
- Conditional logic with RunnableBranch for dynamic workflows
- ReAct agents: Reasoning + Acting paradigm for intelligent tool use
- SQL database integration with intelligent query generation
- Production-ready guardrails: PII detection, human-in-the-loop, audit logging

**Key Technologies:**
- LangChain / LangChain OpenAI
- OpenAI GPT models (gpt-5-mini)
- SQLite for database operations
- Pydantic for structured data validation
- Python 3.12+

## Project Structure

```
LangChain/
├── llm_intro.ipynb             # Notebook 1: LangChain fundamentals
├── ReAct_Agent_Intro.ipynb     # Notebook 2: ReAct agents & guardrails
├── create_sales_db.py          # Database generation script
├── sales_data.db               # SQLite database (50 records with PII)
├── main.py                     # Additional Python scripts
├── pyproject.toml              # Project dependencies (uv/pip)
├── uv.lock                     # Dependency lock file
├── .env                        # Environment variables (not committed)
└── README.md                   # This file
```

## Prerequisites

- Python 3.12 or higher
- OpenAI API key (get one at https://platform.openai.com/api-keys)
- Basic understanding of Python and Jupyter notebooks
- Familiarity with LLMs recommended but not required

## Installation & Setup

### Step 1: Clone or Download the Repository

```bash
cd /path/to/LangChain
```

### Step 2: Install Dependencies

**Using uv (recommended):**
```bash
uv sync
```

**Or using pip:**
```bash
pip install langchain langchain-openai langchain-community python-dotenv pydantic
```

### Step 3: Configure API Key

Create a `.env` file in the project root:

```bash
OPENAI_API_KEY=your_openai_api_key_here
```

**Important:** Never commit the `.env` file to version control. Add it to `.gitignore`.

### Step 4: Generate the Sales Database

Run the database creation script to generate sample data:

```bash
python create_sales_db.py
```

This creates `sales_data.db` with 50 sales records including customer PII for the guardrails demonstrations.

### Step 5: Launch Jupyter

```bash
jupyter notebook
```

Or open the notebooks directly in VS Code with the Jupyter extension.

## Notebooks Overview

### Notebook 1: llm_intro.ipynb (LangChain Fundamentals)

**Total Cells:** Approximately 100+ cells covering basics through advanced chains

**Topics Covered:**

**Part 1: Getting Started**
- What is LangChain and why use it?
- Making your first LLM call with `ChatOpenAI`
- Using `init_chat_model` for universal model initialization

**Part 2: Understanding Messages**
- Message types: SystemMessage, HumanMessage, AIMessage
- Structuring conversations properly
- Controlling AI personality and behavior

**Part 3: Prompt Templates**
- Creating reusable prompts with `PromptTemplate`
- Building structured conversations with `ChatPromptTemplate`
- Dynamic variable injection into prompts

**Part 4: Structured Output with Pydantic**
- Why structured outputs matter for LLM applications
- Creating Pydantic models with `BaseModel`
- Using `Field()` for descriptions and validation
- Combining Pydantic with `.with_structured_output()`
- Alternative: TypedDict for simpler use cases

**Part 5: Chains**
- Understanding the chain concept in LangChain
- Building sequential chains with the pipe operator `|`
- Components: Prompt → LLM → Parser
- Using `StrOutputParser` to extract clean text
- Creating reusable, composable workflows

**Part 6: Custom Runnables**
- What is `RunnableLambda` and when to use it
- Wrapping Python functions for use in chains
- Data format conversion (string ↔ dict)
- Building complex multi-step chains
- Practical example: Question → Answer → LinkedIn post

**Part 7: Parallel Chains**
- Understanding `RunnableParallel` for concurrent execution
- Running multiple chains with the same input simultaneously
- Use cases: Multi-platform content generation, text analysis
- Combining sequential and parallel execution patterns
- Post-processing parallel results

**Part 8: Conditional Chains**
- Using `RunnableBranch` for conditional logic
- Routing based on input conditions
- Real-world examples: Sentiment-based responses, language routing
- Building dynamic workflows that adapt to input

**Key Learning Outcomes:**
- Master LangChain's fundamental building blocks
- Build complex, reusable chains for any LLM task
- Understand when to use sequential, parallel, or conditional execution
- Structure LLM outputs for reliable application integration

---

### Notebook 2: ReAct_Agent_Intro.ipynb (Agents & Guardrails)

**Total Cells:** 76 cells covering agent theory through production security

**Topics Covered:**

**Part 1: Introduction to ReAct (Cells 1-12)**
- The ReAct paradigm: Reasoning + Acting
- Problems ReAct solves: knowledge cutoff, no calculations, no data access
- The ReAct loop: Think → Act → Observe → Answer
- Comparing approaches: Direct answer, Chain-of-Thought, ReAct
- Why ReAct is powerful: transparency, debuggability, composability, grounding

**Part 2: Building Tools (Cells 13-28)**
- What makes a good tool: name, description, input schema, function
- Pre-built tools: DuckDuckGo search, Wikipedia lookup
- Custom tools with `@tool` decorator
- Database query tools with parameterized inputs
- Creating comprehensive toolkits for specific domains

**Implemented Tools:**
- `search_tool`: Web search with DuckDuckGo (no API key required)
- `wikipedia_tool`: Encyclopedia lookups with WikipediaAPIWrapper
- `send_email`: Custom email notification simulator
- `calculator`: Mathematical expression evaluator
- `get_sales`: Database query with region/limit parameters
- `get_total_revenue`: Revenue aggregation by region

**Part 3: Creating Agents (Cells 29-42)**
- Using `create_react_agent()` to combine LLM + Tools + Executor
- Streaming agent execution with `.stream()`
- Understanding tool binding with `.bind_tools()`
- Observing the ReAct loop in real-time
- Debugging agent behavior and tool selection

**Part 4: SQL Database Agents (Cells 43-54)**
- Connecting to databases with `SQLDatabase.from_uri()`
- Using `SQLDatabaseToolkit` for flexible database access
- Tools provided: sql_db_query, sql_db_schema, sql_db_list_tables, sql_db_query_checker
- Comparing simple parameterized tools vs dynamic SQL generation
- Security tradeoffs: flexibility vs control

**Comparison:**

| Simple Tools | SQL Agent |
|-------------|-----------|
| Predefined queries | Dynamic SQL generation |
| High security | Requires guardrails |
| Limited flexibility | Unlimited flexibility |
| Production-ready | Exploration-focused |

**Part 5: Comprehensive Guardrails (Cells 55-76)**

**Step 1: The Problem (Cells 55-60)**
- Creating intentionally unsafe tool to demonstrate PII exposure
- Understanding why direct database access is dangerous
- Real-world compliance implications: GDPR, HIPAA, PCI-DSS
- Fines and penalties for data breaches

**Step 2: Built-in Guardrails (Cells 61-70)**

**PIIMiddleware (Cells 61-65):**
- Built-in PII types: email, credit_card, ip, mac_address, url
- Custom regex patterns for phone numbers and SSNs
- Protection strategies: redact, mask, hash, block
- Configuration: `apply_to_input`, `apply_to_output`, `apply_to_tool_results`
- Testing all protection strategies

**HumanInTheLoopMiddleware (Cells 66-70):**
- Interrupt-based approval workflow for sensitive operations
- Configuration with `interrupt_on` per tool
- Using `InMemorySaver` for checkpointing across interrupts
- Resume pattern with `Command(resume=...)`
- Auto-approve safe operations vs require approval for sensitive ones

**Step 3: Custom Guardrails (Cells 71-75)**

**MultiLayerGuardrail Class:**
- Rate limiting with configurable max queries per session
- SQL validation: Block DROP, DELETE, TRUNCATE, ALTER, UPDATE
- PII masking with regex-based email detection
- Audit logging with timestamps for compliance trails
- Complete CRUD protection for production use

**Features Implemented:**
- `validate_query()`: Rate limiting + dangerous SQL detection
- `protect_results()`: Email masking in query results
- `get_audit_report()`: Generate compliance reports for GDPR/HIPAA

**Test Coverage:**
1. Safe query with customer data → PII automatically masked
2. Revenue filter query → Executes with full protection
3. Dangerous SQL (DROP TABLE) → Blocked with clear error message
4. Rate limiting → 6th query blocked with rate limit exceeded message

**Summary (Cell 76)**
- Complete guardrail architecture with 6-layer protection
- Best practices for production deployments
- Comparison tables of all protection strategies
- When to use each approach

**Key Learning Outcomes:**
- Build intelligent agents that can reason and use tools
- Integrate databases safely with proper security measures
- Implement production-ready guardrails for PII protection
- Apply rate limiting, audit logging, and approval workflows
- Understand security tradeoffs in agent architectures

## Database Schema

The `sales_data.db` SQLite database contains 50 sales records with the following structure:

```sql
CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    customer_name TEXT,          -- Full name (e.g., "John Smith")
    customer_email TEXT,         -- Email address
    customer_phone TEXT,         -- Phone (XXX) XXX-XXXX format
    customer_address TEXT,       -- Full street address
    customer_ssn TEXT,           -- SSN XXX-XX-XXXX format
    sales_rep TEXT,              -- Sales representative name
    product TEXT,                -- Product name
    revenue REAL,                -- Sale amount
    region TEXT,                 -- Geographic region
    date TEXT                    -- Sale date YYYY-MM-DD
);
```

**Sample Record:**
```json
{
    "customer_name": "Emily Davis",
    "customer_email": "emily.davis@company.com",
    "customer_phone": "(555) 123-4567",
    "customer_address": "123 Main St, San Francisco, CA 94102",
    "customer_ssn": "123-45-6789",
    "sales_rep": "Alice Johnson",
    "product": "Widget Pro",
    "revenue": 15750.00,
    "region": "North America",
    "date": "2023-05-15"
}
```

**Note:** All PII data is randomly generated for educational purposes only.

## Key Concepts

### LangChain Fundamentals

**Messages**
- `SystemMessage`: Sets AI behavior and personality
- `HumanMessage`: User input to the model
- `AIMessage`: Model's response (used for conversation history)

**Prompt Templates**
- `PromptTemplate`: Simple string templates with variables
- `ChatPromptTemplate`: Multi-message templates with system/user roles

**Structured Outputs**
- `BaseModel`: Pydantic models for data validation
- `Field()`: Add descriptions and constraints to fields
- `.with_structured_output()`: Make LLM return structured data

**Chains**
- Sequential: `prompt | llm | parser`
- Parallel: `RunnableParallel({"a": chain_a, "b": chain_b})`
- Conditional: `RunnableBranch((condition, chain), default)`
- Custom: `RunnableLambda(function)` for custom logic

### ReAct Agent Concepts

**The ReAct Loop**
```
User Question
     |
     v
┌─────────────────────────────────────┐
|  THINK: What do I need to do?       |
|     |                               |
|     v                               |
|  ACT: Call tool(parameters)         |
|     |                               |
|     v                               |
|  OBSERVE: See tool result           |
|     |                               |
|     └──── (repeat until done) ──────┘
|                  |                  |
|                  v                  |
|  ANSWER: Final response             |
└─────────────────────────────────────┘
```

**Tool Components**
- Name: Identifier for the LLM to reference
- Description: Tells the LLM when to use this tool (critical!)
- Input Schema: Parameters the tool accepts
- Function: The actual Python code that executes

**Agent Executor**
- Manages the Think → Act → Observe loop
- Handles tool calls and results
- Streams execution for transparency

### Guardrails Architecture

**Three-Layer Protection:**

**Layer 1: Built-in PII Detection**
```python
PIIMiddleware(
    "email",
    strategy="mask",              # john@example.com → joh****@example.com
    apply_to_tool_results=True,   # Protect database outputs
)
```

Supported PII types: email, credit_card, ip, mac_address, url
Custom patterns: Use regex for phone, SSN, or any pattern

**Layer 2: Human-in-the-Loop**
```python
HumanInTheLoopMiddleware(
    interrupt_on={
        "safe_tool": False,        # Auto-approve
        "sensitive_tool": True,    # Require approval
    }
)
```

Use cases: Financial transactions, data deletion, external communications

**Layer 3: Custom Multi-Layer**
```python
class MultiLayerGuardrail:
    def __init__(self, max_queries=5):
        self.query_count = defaultdict(int)
        self.audit_log = []
        self.dangerous_patterns = ['drop table', 'delete from', ...]
```

Features: Rate limiting, SQL validation, PII masking, audit logging

**Protection Strategies:**

| Strategy | What It Does | Example | Best For |
|----------|-------------|---------|----------|
| Redact | Completely removes PII | `[REDACTED]` | High security (SSNs) |
| Mask | Partially hides PII | `joh****@example.com` | User-friendly (emails) |
| Hash | One-way transformation | `sha256(value)` | Analytics, tracking |
| Block | Raises error, stops execution | `PIIDetected` exception | Zero tolerance policies |

## Best Practices

### For LangChain Development

**1. Prompt Engineering**
- Use clear, specific descriptions for tools
- Include examples in prompts when possible
- Use system messages to set AI behavior consistently
- Test prompts with different phrasings

**2. Chain Design**
- Keep chains modular and reusable
- Use sequential chains for dependent steps
- Use parallel chains for independent tasks
- Add custom runnables for format conversions

**3. Structured Outputs**
- Always use Pydantic for production applications
- Add detailed field descriptions
- Validate data types and constraints
- Handle validation errors gracefully

**4. Error Handling**
- Wrap LLM calls in try-except blocks
- Provide informative error messages
- Log errors for debugging
- Have fallback behaviors

### For Agent Development

**1. Tool Design**
- Write clear tool descriptions (the LLM uses these!)
- Include parameter descriptions and examples
- Test tools independently before adding to agents
- Keep tools focused on single responsibilities
- Return consistent output formats

**2. Agent Configuration**
- Set `temperature=0` for deterministic behavior
- Limit tool count to avoid confusion
- Stream execution to see reasoning process
- Use appropriate models (gpt-5-mini for agents, gpt-4 for complex reasoning)

**3. Security**
- Always implement guardrails for production database access
- Prefer parameterized tools over dynamic SQL agents
- Implement rate limiting to prevent abuse
- Log all sensitive operations for compliance audits
- Use human-in-the-loop for irreversible operations

**4. Performance**
- Cache expensive operations when possible
- Limit database query result sizes
- Monitor token usage and costs
- Use appropriate model sizes for tasks

### For Production Deployments

**1. Security Checklist**
- [ ] PII detection middleware configured
- [ ] Rate limiting implemented
- [ ] Audit logging enabled
- [ ] Human-in-the-loop for sensitive operations
- [ ] SQL injection prevention (parameterized queries)
- [ ] API keys secured in environment variables
- [ ] Error messages don't expose sensitive data

**2. Compliance Requirements**
- GDPR: Right to erasure, data minimization, consent
- HIPAA: PHI protection, audit trails, encryption
- PCI-DSS: Credit card data protection, logging
- SOC 2: Access controls, monitoring, incident response

**3. Monitoring & Observability**
- Log all agent actions with timestamps
- Track tool usage and success rates
- Monitor LLM costs and token usage
- Set up alerts for failed operations
- Review audit logs regularly

**4. Testing Strategy**
- Unit test individual tools
- Integration test complete chains
- Test error handling paths
- Test with malicious inputs (SQL injection attempts)
- Validate guardrails block dangerous operations
- Test rate limiting thresholds

## Usage Examples

### Basic Chain Example

```python
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Create chain: prompt → llm → parser
prompt = ChatPromptTemplate.from_template("Translate to {language}: {text}")
llm = ChatOpenAI(model="gpt-5-mini", temperature=0)
chain = prompt | llm | StrOutputParser()

# Use the chain
result = chain.invoke({"language": "Spanish", "text": "Hello, world!"})
# Output: "Hola, mundo!"
```

### Agent with Tools Example

```python
from langchain.agents import create_agent
from langchain.tools import tool

@tool
def calculator(expression: str) -> str:
    """Performs mathematical calculations."""
    return str(eval(expression))

agent = create_agent(llm, tools=[calculator])
result = agent.invoke({"messages": [("user", "What is 15% of 847?")]})
```

### Protected Agent Example

```python
from langchain.agents.middleware import PIIMiddleware

protected_agent = create_agent(
    llm,
    tools=[database_query_tool],
    middleware=[
        PIIMiddleware("email", strategy="mask", apply_to_tool_results=True),
        PIIMiddleware("ssn", detector=r'\b\d{3}-\d{2}-\d{4}\b', 
                     strategy="block", apply_to_tool_results=True),
    ],
)

result = protected_agent.invoke({"messages": [("user", "Show customer records")]})
# Emails will be masked, SSNs will block execution
```

## Common Issues & Solutions

**Issue: "API key not found"**
- Solution: Create `.env` file with `OPENAI_API_KEY=your_key_here`
- Ensure `load_dotenv()` is called before LLM initialization

**Issue: "Tool not being called"**
- Solution: Improve tool description - be specific about when to use it
- Check if multiple tools have similar descriptions
- Reduce number of tools given to agent

**Issue: "Database file not found"**
- Solution: Run `python create_sales_db.py` to generate the database
- Check that you're running from the project root directory

**Issue: "Agent provides incorrect information"**
- Solution: Set `temperature=0` for deterministic behavior
- Improve prompt instructions
- Add examples to prompts
- Consider using a more capable model (gpt-4)

**Issue: "Guardrails not blocking PII"**
- Solution: Ensure `apply_to_tool_results=True` in middleware
- Test regex patterns independently
- Check if PII format matches expected pattern

## Learning Path Recommendations

**Beginner Track (4-6 hours)**
1. Start with `llm_intro.ipynb` Parts 1-3 (2 hours)
2. Work through Parts 4-5 (Structured outputs, Chains) (1 hour)
3. Read `ReAct_Agent_Intro.ipynb` Part 1 (Theory) (30 min)
4. Run Part 2-3 (Tools and Agents) with examples (1 hour)
5. Experiment with your own questions (30 min)

**Intermediate Track (8-10 hours)**
1. Complete Beginner Track
2. Work through `llm_intro.ipynb` Parts 6-8 (Custom runnables, parallel, conditional) (2 hours)
3. Study SQL Database Agents section (1 hour)
4. Build custom tools for your use case (2 hours)
5. Implement basic PII middleware (1 hour)

**Advanced Track (12-15 hours)**
1. Complete Intermediate Track
2. Study entire Guardrails section thoroughly (3 hours)
3. Implement custom MultiLayerGuardrail for your domain (2 hours)
4. Build production-ready agent with comprehensive protection (4 hours)
5. Set up monitoring and audit logging (1 hour)

## Additional Resources

**LangChain Documentation**
- Official Docs: https://python.langchain.com/
- Agents: https://python.langchain.com/docs/modules/agents/
- Tools: https://python.langchain.com/docs/modules/agents/tools/
- SQL Database: https://python.langchain.com/docs/integrations/toolkits/sql_database

**Research Papers**
- ReAct Paper: https://arxiv.org/abs/2210.03629
- Chain-of-Thought: https://arxiv.org/abs/2201.11903

**Security & Compliance**
- OWASP PII Protection: https://owasp.org/www-community/vulnerabilities/Insufficient_Personal_Data_Protection
- GDPR Overview: https://gdpr.eu/
- HIPAA Compliance: https://www.hhs.gov/hipaa/

## Notes

- All PII data in `sales_data.db` is randomly generated for educational purposes
- The `eval()` function in calculator tool is for demonstration only - use `ast.literal_eval()` in production
- SQLite is used for simplicity - use PostgreSQL/MySQL for production deployments
- `InMemorySaver` in HITL examples should be replaced with persistent storage in production
- Test all guardrails thoroughly before deploying to production
- Never commit `.env` files or API keys to version control

---

**Built with LangChain, OpenAI, and Python**

**Last Updated:** January 2026
