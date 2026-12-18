# Week 02 - Multi-Model AI Chat Backend

## 1. Project Overview

The Multi-Model AI Chat Backend is a Python-based command-line chatbot that supports multiple AI providers through a common interface.

The application supports Mock, OpenAI, and Gemini providers. It provides a normalized response structure so that different providers can be accessed through a common application workflow.

## 2. Objectives

- Build an interactive command-line chatbot.
- Implement provider selection.
- Validate user prompts.
- Manage independent conversation histories.
- Limit conversation history to five turns.
- Handle empty responses and provider failures.
- Implement asynchronous streaming.
- Validate function calls.
- Estimate hypothetical token usage costs.

## 3. Technologies Used

- Python
- OpenAI Python SDK
- Google Gen AI SDK
- Python asyncio
- python-dotenv
- JSON
- unittest

## 4. Project Structure

```text
week-02/
├── main.py
├── providers.py
├── chat_manager.py
├── streaming.py
├── config.py
├── tests/
│   ├── test_providers.py
│   ├── test_conversations.py
│   └── test_streaming.py
├── fixtures/
│   └── responses.json
├── sample_outputs/
│   └── test_results.txt
├── evaluation.csv
├── requirements.txt
└── README.md
```

## 5. Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## 6. Execution

Run the application:

```bash
python main.py
```

Select Mock mode to run the application without API credentials.

OpenAI and Gemini modes require valid API credentials and supported model names.

## 7. System Architecture

The application follows a provider-based architecture. The client communicates with the application logic, which validates prompts, manages conversations, and sends requests to the selected AI provider.

### Architecture Diagram

```text
+-----------------------------+
|           CLIENT            |
|                             |
|    Python Command Line      |
|    User enters a prompt     |
+-------------+---------------+
              |
              | User Message
              v
+-----------------------------+
|     APPLICATION LOGIC       |
|                             |
|  1. Prompt Validation       |
|  2. Provider Selection      |
|  3. Conversation Management |
|  4. Response Normalization  |
|  5. Error Handling          |
|                             |
|  API Key Configuration      |
|  Environment Variables      |
+-------------+---------------+
              |
              | API Request
              v
+-----------------------------+
|      PROVIDER BOUNDARY      |
|                             |
|       Mock Provider         |
|       OpenAI API            |
|       Gemini API            |
+-------------+---------------+
              |
              | Generated Response
              v
+-----------------------------+
|      NORMALIZED OUTPUT      |
|                             |
|       Provider              |
|       Status                |
|       Response Text         |
+-----------------------------+
```

**Note:** The application currently runs locally as a Python command-line application. Application Logic represents the local application processing layer, not a separately deployed remote server.

### API Key Security

- API keys are stored in environment variables.
- The client does not directly access API credentials.
- The application reads the required credentials.
- The selected provider receives the API request.
- API keys are never stored directly in source code or committed to GitHub.

## 8. Project Features

1. Interactive command-line chatbot.
2. Mock, OpenAI, and Gemini provider selection.
3. Prompt validation and normalized responses.
4. Independent conversation histories.
5. Maximum five-turn conversation history.
6. Asynchronous streaming simulation.
7. Interrupted stream handling.
8. Function calling with tool validation.
9. API error classification.
10. Hypothetical token usage cost estimation.

## 9. Testing

Run all automated tests using:

```bash
python -m unittest discover -s tests -v
```

Run the streaming demonstration:

```bash
python streaming.py
```

The application was tested using Mock mode to verify provider behavior, conversation management, and streaming functionality without requiring external API access.

## 10. Test Results

- Total automated test cases: 18
- Passed: 18
- Failed: 0
- Execution mode: Mock
- Real API testing: Not performed

Refer to the following files for detailed test records:

- `evaluation.csv`
- `sample_outputs/test_results.txt`

## 11. Key Observations

1. Multiple providers can use a common response structure through response normalization.
2. Conversation objects maintain independent histories with a maximum of five turns.
3. Mock mode allows application testing without external API access.
4. Error handling helps identify provider failures and invalid requests.
5. Asynchronous generators demonstrate simulated response streaming.

## 12. Known Limitations

- Mock provider responses are simulated.
- Streaming is simulated using an asynchronous generator.
- Real API testing has not been performed.
- Token prices are hypothetical examples and do not represent live pricing.
- Conversation history is stored in memory and is not persistent after the application exits.
- Real API availability depends on valid credentials and provider access.

## 13. Security

- API keys must be configured through environment variables.
- Credentials must never be stored directly in source code.
- Never upload `.env`, API credentials, or private data to GitHub.
- Missing credentials should be handled with a clear local error before making an API request.
