import os
from openai import AzureOpenAI
from dotenv import load_dotenv
# TODO: Complete this HR Policy Assistant application
# 
# Your task is to build a cloud-based HR Policy Assistant using Azure AI Foundry.
# Follow the instructions in README.md and HR_Policy_Assistant_Problem_Statement.md
#
# Steps to implement:
# 1. Load environment variables from .env file using python-dotenv
# 2. Initialize Azure OpenAI client with API version 2024-02-01
# 3. Create a chat completion request with extra_body parameter containing data_sources configuration for Azure AI Search
# 4. Extract and display the answer from response.choices[0].message.content
# 5. Extract and display citations from response.choices[0].message.context
#
# Add your implementation below:
