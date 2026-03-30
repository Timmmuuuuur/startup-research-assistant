# Startup Intelligence Research Assistant

A FastAPI-based application that uses AI to research startup companies and provide analytical insights.

## Features

- **AI-Powered Research**: Automatically gathers information about startups using OpenAI API
- **Structured Data Storage**: Stores startup information in a database for easy access
- **Chat Interface**: Ask questions about startups and receive AI-generated analysis
- **Concurrent Processing**: Research multiple startups simultaneously with async functionality

## Tech Stack

- **FastAPI**: Modern, high-performance web framework for building APIs
- **SQLAlchemy**: SQL toolkit and ORM for database interactions
- **OpenAI API**: AI-powered text generation for startup research
- **SQLite**: Lightweight database for storing startup information

## Installation

1. Clone the repository
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Create a `.env` file in the root directory with your OpenAI API key:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

## Usage

1. Start the server:
   ```
   python run.py
   ```
2. Access the API documentation at `http://localhost:8000/docs`

### API Endpoints

- `POST /api/research`: Research multiple startups
- `GET /api/startups`: List all researched startups
- `GET /api/startups/{startup_id}`: Get details for a specific startup
- `POST /api/chat`: Ask questions about startups

## Data Model

The Startup model includes:
- name
- description
- founded_date
- location
- industry
- team_size
- social_media links

## Sample Usage

### Simply run the following to see both the key metrics being captured into the database as well as the chat with some sample queires to OPEN_AI: 
    python3 test_research.py     



## Example

Research startups:
```
POST /api/research
{
    "names": ["Stripe", "Airbnb", "Notion"]
}
```

Chat query:
```
POST /api/chat
{
    "query": "Compare the industries and founding dates of these startups."
}
```
    
##And for some specific queires:

### Research Startups
```bash
curl -X POST "http://localhost:8000/api/research" \
  -H "Content-Type: application/json" \
  -d '{"names": ["Stripe", "Airbnb", "SpaceX"]}'
```

### Query Information
```bash
curl -X POST "http://localhost:8000/api/chat" \
  -H "Content-Type: application/json" \
  -d '{"query": "What industries are these startups in?"}' 