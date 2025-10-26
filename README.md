# AI Shop Assistant - Backend

## About
    Backend for AI driven assistant.

## Quick Start
### Clone & setup virtual environment
```bash
git clone git@github.com:fararr/ai-shop-assistant-backend.git
cd ai-shop-assistant-backend
bash setup_venv.sh
source .venv/bin/activate
```

### Install dependencies
```bash
pip install -r requirements.txt
```

### Environment
Create a .env file in the project root:
```dotenv
OPENAI_API_KEY=sk-xxxxxx
```
Or simply copy the example:
```bash
cp .env.example .env
```

### Run the server
```bash
uvicorn main:app --reload --port 8000
```
Server will run at → http://127.0.0.1:8000

## API Overview
| Endpoint   | Method | Description                       |
| ---------- | ------ | --------------------------------- |
| `/api/ask` | `GET`  | Query AI assistant about products |

### Parameters
| Name       | Type                  | Example                                                       |
| ---------- | --------------------- |---------------------------------------------------------------|
| `question` | string                | `Jaký byl nejlepší gramofon z období kolem roku 1990 a proč?` |
| `lang`     | string (`cs` or `en`) | `cs`                                                          |


### Example requests
| Response Language | Example URL                                                                                                                                                                                                                                       |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 🇨🇿 Czech        | [http://127.0.0.1:8000/api/ask?question=Sh%C3%A1n%C3%ADm%20tape%20deck%20a%20cd%20player,%20kter%C3%A9%20uspokoj%C3%AD%20n%C3%A1ro%C4%8Dn%C3%A9ho%20poslucha%C4%8De.%20Doporu%C4%8D%20mi%202%20varianty%20od%20ka%C5%BEd%C3%A9ho%20typu.&lang=cs) |
| 🇨🇿 Czech        | [http://127.0.0.1:8000/api/ask?question=Jak%C3%BD%20gramofon%20mi%20doporu%C4%8D%C3%AD%C5%A1%20pro%20klasickou%20v%C3%A1%C5%BEnou%20hudbu,%20a%20kter%C3%BD%20pro%20rockovou%20a%20heavy%20metal%20muziku?&lang=cs)                               |
| 🇬🇧 English      | [http://127.0.0.1:8000/api/ask?question=Kter%C3%BD%20zesilova%C4%8D%20m%C3%A1%20nejv%C4%9Bt%C5%A1%C3%AD%20v%C3%BDkon,%20a%20kter%C3%A1%20reprosoustava%20se%20k%20n%C4%9Bmu%20hod%C3%AD.&lang=en)                                                 |


## Dependencies
`requirements.txt`
```
fastapi>=0.111.0
uvicorn>=0.30.0
python-dotenv>=1.0.1
openai>=1.43.0
llama-index>=0.11.0
```

## Project structure
```
backend/
├── main.py               # FastAPI entrypoint
├── retriever.py          # LlamaIndex setup & query
├── data/products-sample.json
├── setup_venv.sh
├── .env.example
├── requirements.txt
└── README.md
```
