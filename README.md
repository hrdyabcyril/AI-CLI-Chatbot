# AI CLI Chatbot

A command-line chatbot built in Python that communicates with a Large Language Model (LLM) through a REST API.

## Features

- Accepts user questions
- Sends prompts to an LLM
- Displays AI responses
- Maintains conversation context
- Handles API errors gracefully
- Shows response time
- Uses environment variables for configuration

## Technologies Used

- Python
- Requests
- python-dotenv
- REST API
- LLM (Gemma 3:12B)

## Installation

1. Clone the repository:

```bash
git clone <repository-url>
```

2. Install the required packages:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root using `.env.example` as a reference.

Example:

```env
API_URL=http://YOUR_SERVER:PORT/api/generate
MODEL=gemma3:12b
```

## Run the Chatbot

```bash
python cli_chatbot.py
```

## Project Structure

```
AI-CLI-Chatbot/
│── cli_chatbot.py
│── requirements.txt
│── README.md
│── .env.example
│── .gitignore
```

## Author

**Hridya B Cyril**