# Chapter 6. Conduct Market Research with Advanced AI and Agentic Workflows

## Overview

This chapter applies large language models and agentic workflows to automate market research tasks that traditionally require hours of manual effort. You will build an AI equity research analyst that queries financial statements, automate stock price analysis with code-writing agents, run comparative analysis workflows across multiple companies, generate multi-agent equity research reports, and convert trading strategy PDFs into executable Python code.

## Python Libraries

| Library | Role in This Chapter |
|---------|---------------------|
| `langchain` | Framework for building RAG-based agents — loads PDFs, creates vector stores, and orchestrates retriever tools for financial document Q&A |
| `langchain_chroma` | ChromaDB vector store integration for embedding and retrieving chunks from annual reports |
| `langchain_anthropic` | Connects LangChain agents to Anthropic's Claude models for financial analysis reasoning |
| `llama_index` | Agent workflow framework for building multi-agent systems — code generation, research, writing, and review agents |
| `llama_cloud_services` | LlamaExtract service for structured data extraction from financial PDFs |
| `pydantic` | Data validation and structured output definitions for extracted financial metrics |

## Recipes

1. **Build Your Own AI Equity Research Analyst to Analyze Financial Statements**
   [Notebook](./06a_ai_equity_research_analyst.ipynb)
   Load an annual report PDF into a vector store, create a retriever-augmented agent, and query it for revenue breakdowns, segment growth, and operating margins.

2. **Write Python Code to Analyze Stock Price Performance Automatically with AI**
   [Notebook](./06b_stock_price_analysis_with_ai.ipynb)
   Build an agent that writes and executes Python code to fetch price data, compute technical indicators, and generate performance analysis — all from natural language prompts.

3. **Use AI Agentic Workflows to Automate Comparative Analysis**
   [Notebook](./06c_comparative_analysis_workflows.ipynb)
   Extract financial data from multiple company decks using structured extraction, then run a multi-step workflow that builds financial models and generates a comparative equity research memo.

4. **Automate Equity Research Reports with AI**
   [Notebook](./06d_automated_equity_research_reports.ipynb)
   Orchestrate a multi-agent workflow where a research agent gathers web data, a writing agent drafts the report, and a review agent validates the output.

5. **Convert Trading Strategy Research Papers into Code with LlamaIndex**
   [Notebook](./06e_pdf_to_code_with_llamaindex.ipynb)
   Load a pairs trading strategy PDF, query it for implementation details, and generate a complete Python implementation using a code-writing agent.

---

**Jason Strimpel** has spent 20+ years inside real trading environments building, trading, and managing risk across the U.S., Europe, and Asia.
He started on a Chicago hedge fund desk, went on to become a **Risk Manager at JPMorgan**, and later worked as a **derivatives trader and risk quant**. In London, he led **production risk technology** for an energy derivatives firm. In Singapore, he stepped into executive leadership as **APAC CIO**, and built the **data science function for a global metals trading firm**.
Jason runs **[PyQuant News](https://www.pyquantnews.com/)** — a publication focused on **practical, real-world algorithmic trading with Python**.
Today, he shares the exact frameworks, tooling, and workflows used in professional environments through:
- The **[PyQuant Newsletter](https://substack.com/@pyquantnews)**
- His course, **[Getting Started With Python for Quant Finance](https://www.pyquantnews.com/getting-started-with-python-for-quant-finance)** *(1,700+ students)*
