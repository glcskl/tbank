# hackathontbankminsk — meal planning app

A meal planning application built for the T-Bank Hackathon on 22 and 23 March 2025. The app combines a recipe catalogue with ingredient tracking and meal planning, delivered as a mobile client backed by a separate service.

The whole solution lives in `vibecoders-solution-hackathon_tbank/`. The root of the repository only carries this file.

## Features

- Recipe catalogue: browse recipes, view ingredients and steps, add new recipes
- Ingredient management, including quantities and availability
- Meal planning across days of the week
- Shopping list derived from the planned meals
- Mobile client written as a React Native application
- Separate backend service with its own database schema
- One-command local startup through Docker Compose

## Tech stack

| Layer | Technology |
| --- | --- |
| Mobile client | React Native with Expo |
| Client libraries | expo, expo-image-picker, expo-asset, expo-status-bar, @expo/vector-icons |
| Language | TypeScript |
| Backend | FastAPI with Uvicorn |
| Validation | Pydantic 2 |
| ORM | SQLAlchemy 2 |
| Database | PostgreSQL |
| Configuration | python-dotenv |
| Local infrastructure | Docker and Docker Compose |

## Getting started

### Requirements

- Node.js 20 or newer, for the mobile client
- Python 3.11 or newer, for the backend
- Docker, for the database and service orchestration

### Environment variables

The backend reads its configuration from the environment:

| Variable | Required | Description |
| --- | --- | --- |
| `DATABASE_URL` | yes | PostgreSQL connection string |
| `SECRET_KEY` | yes | Secret used to sign tokens |
| `EXPO_PUBLIC_API_URL` | client | Base URL the client uses to reach the backend |

### Installation

```bash
git clone https://github.com/glcskl/hackathontbankminsk.git
cd hackathontbankminsk/vibecoders-solution-hackathon_tbank
npm install
```

### Running

Start the full stack, including the database, with one command:

```bash
npm run docker:up
```

Run the backend separately:

```bash
npm run backend:install
npm run backend:start
```

Run the mobile client:

```bash
npm run frontend:install
npm run frontend:start
```

From the client you can also launch directly on a device or emulator:

```bash
npm run frontend:ios
npm run frontend:android
npm run frontend:web
```

## Project structure

```
vibecoders-solution-hackathon_tbank/
  backend/
    main.py        FastAPI application
    models.py      SQLAlchemy models
    schemas.py     Pydantic schemas
    database.py    connection and session handling
    db_init.py     schema creation
    seed_data.py   demo data
    Dockerfile
  frontend/        Expo application
  docker-compose.yml
  Dockerfile
  package.json     orchestration scripts
```

## Available scripts

| Script | Purpose |
| --- | --- |
| `npm run docker:up` | starts the whole stack |
| `npm run docker:down` | stops the stack |
| `npm run docker:logs` | logs from every container |
| `npm run docker:logs:backend` | backend logs only |
| `npm run docker:logs:postgres` | database logs only |
| `npm run docker:logs:expo` | client logs only |

## Notes

This is a hackathon project. It was produced under a fixed deadline and is not intended for production use.