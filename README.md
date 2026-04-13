# ai-chat

A simple AI chat application powered by [Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/overview).

## Prerequisites

- Python 3.10+
- An [Azure OpenAI](https://azure.microsoft.com/products/ai-services/openai-service) resource with a chat model deployed (e.g. `gpt-4o` or `gpt-35-turbo`)

## Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/jmayorga94/ai-chat.git
   cd ai-chat
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**

   Copy `.env.example` to `.env` and fill in your Azure OpenAI values:

   ```bash
   cp .env.example .env
   ```

   | Variable | Description |
   |---|---|
   | `AZURE_OPENAI_ENDPOINT` | Your Azure OpenAI endpoint URL |
   | `AZURE_OPENAI_API_KEY` | Your Azure OpenAI API key |
   | `AZURE_OPENAI_DEPLOYMENT` | Deployment name for the chat model |
   | `AZURE_OPENAI_API_VERSION` | API version (default: `2024-02-01`) |

## Usage

```bash
python app.py
```

Type your message and press **Enter**. Type `quit` or `exit` to stop the chat.

```
AI Chat — type 'quit' or 'exit' to stop.

You: Hello!
AI: Hello! How can I assist you today?

You: exit
Goodbye!
```
