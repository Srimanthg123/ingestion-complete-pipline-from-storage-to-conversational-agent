## Project Context

BrightWave Technologies, a rapidly growing company with 800+ employees across 5 cities, is facing an operational challenge. The HR department spends a large portion of its time answering repetitive employee queries regarding company policies such as leave rules, work-from-home (WFH) policies, medical insurance benefits, travel reimbursement, and attendance guidelines.

Employees currently search through lengthy PDF policy documents, which leads to frustration and delays. The company wants to automate this process using AI.

In this practice, you will build a **cloud-based HR Policy Assistant** using Azure AI Foundry. This assistant will use RAG (Retrieval-Augmented Generation) to answer employee questions with accurate citations from HR policy documents, ensuring all answers are grounded in the uploaded documents with no hallucination.

By the end, your application will be able to answer HR policy questions with source citations, demonstrating how to build an enterprise-grade RAG chatbot using Azure Blob Storage, Azure OpenAI, Azure AI Search, and Azure AI Studio.

---

## Problem Statement

You are hired as an **AI Engineer** to build a **cloud-based HR Policy Assistant** using Azure AI Foundry.  
The assistant must:

1. Read and understand the HR Policy document.
2. Store it securely in Azure Blob Storage.
3. Convert document text into embeddings using Azure OpenAI.
4. Create a searchable vector index using Azure AI Search.
5. Connect the index with GPT-4o-mini in Azure AI Studio.
6. Answer employee questions with **accurate citations** from the document.
7. Ground every answer strictly on the uploaded policy document (no hallucination).

You will complete **two main tasks**:

---

### **Task 1 — Create RAG-Based System in Azure Portal**

#### Goal  
Set up the complete RAG infrastructure in Azure Portal, including document storage, embeddings, vector index, and model deployment.

#### Requirements  
1. Upload HR Policy documents (BrightWave_HR_Policy.pdf present in the project directory) to Azure Blob Storage.

2. Create an Azure AI Search resource and configure a search index.

3. Set up Azure OpenAI resource with a deployed model (e.g., gpt-4o-mini).

4. Configure the data source connection in Azure AI Studio to connect Blob Storage, Azure AI Search, and Azure OpenAI.

5. Create the vector index in Azure AI Search with embeddings from Azure OpenAI.

---

### **Task 2 — Connect RAG System to Python Application**

#### Goal  
Build a Python application that queries the Azure OpenAI RAG chatbot using the "on your data" feature to retrieve relevant HR policy documents and generate grounded responses with citations.

#### Requirements  
1. Load environment variables from `.env` file using `python-dotenv`.

2. Initialize Azure OpenAI client with API version `2024-02-01`.

3. Create a chat completion request with `extra_body` parameter containing `data_sources` configuration for Azure AI Search.

4. Extract and display the answer from `response.choices[0].message.content`.

5. Extract and display citations from `response.choices[0].message.context`.

---

## Evaluation Criteria

Ensure you evaluate your solution against the below criteria:

1. **Environment Configuration**: Ensure all environment variables are correctly loaded and the Azure OpenAI client is properly initialized.

2. **RAG Integration**: Make sure the `extra_body` parameter with `data_sources` is correctly configured to connect to Azure AI Search.

3. **Citation Display**: Verify that citations are properly extracted from the response context and displayed with source document information.

4. **Answer Quality**: Test with multiple HR policy questions and ensure all answers are grounded in the uploaded documents with accurate citations.
