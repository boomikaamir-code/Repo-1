Session 4 – Tool Calling & Model Context Protocol (MCP)

About This Project

This repository contains my hands-on practice notebook for Session 4, focusing on Tool Calling and Model Context Protocol (MCP).

The main objective is to understand how a Large Language Model (LLM) can access live information and external capabilities without being retrained.

In this session, we build an AcmeCloud customer-support assistant through three experiments.

Experiments

1. Direct Function Calling

- Register and execute Python functions.
- Understand how an LLM requests external operations.
- Retrieve customer and refund information.

2. MCP Without an LLM

- Discover tools through a standard protocol.
- Invoke external capabilities using MCP.
- Understand tool discovery and execution.

3. LLM + MCP

- Connect an LLM with MCP tools.
- Discover tools dynamically.
- Use external tools to answer customer questions.

Key Concepts

- Function Calling
- Tool Definitions and Schemas
- Model and Host Interaction
- MCP (Model Context Protocol)
- Tool Requests and Results
- Validation and Authorization

Technologies Used

- Python
- Google Colab / Jupyter Notebook
- MCP
- Hugging Face Transformers
- Qwen 2.5 1.5B Instruct
- GitHub

Learning Outcomes

- Understand the model/host boundary.
- Inspect tool requests and results.
- Discover MCP capabilities.
- Understand the difference between validation and authorization.
- Learn how LLMs interact with external functions.

Sample Use Case

An AcmeCloud customer-support assistant that retrieves refund and account status information using external functions.

How to Run

1. Open the notebook in Google Colab.
2. Install the required packages.
3. Run the code cells one by one.
4. Observe the outputs.
5. Explore the experiments.

