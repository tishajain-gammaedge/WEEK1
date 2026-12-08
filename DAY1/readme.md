# AI RFP Evaluation Platform

A FastAPI backend for managing Requests for Proposals (RFPs). This project currently supports creating, viewing, updating, and deleting RFP records using a local SQLite database.

## Features

- Create an RFP
- List all RFPs
- Retrieve an RFP by ID
- Update an RFP
- Delete an RFP
- Interactive API documentation through Swagger UI
- SQLite database managed with SQLAlchemy

## Tech Stack

- Python
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite
- Pydantic

## Project Structure

```text
RFP-EVALUATION/
├── routers/
│   ├── __init__.py
│   └── rfps.py
├── venv/
├── main.py
├── db.py
├── models.py
├── schema.py
└── rfp.db
```

`rfp.db` is created locally when the application initializes the database tables.

## Setup

### 1. Create and activate a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
pip install fastapi uvicorn sqlalchemy
```

## Run the Application

From the project root, start the development server:

```powershell
python -m uvicorn main:app --reload
```

The API will be available at:

- API root: http://127.0.0.1:8000/
- Health check: http://127.0.0.1:8000/health
- Swagger UI: http://127.0.0.1:8000/docs

Keep the terminal running while using the API.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/rfps/` | Create an RFP |
| `GET` | `/rfps/` | List all RFPs |
| `GET` | `/rfps/{rfp_id}` | Get one RFP |
| `PUT` | `/rfps/{rfp_id}` | Update an RFP |
| `DELETE` | `/rfps/{rfp_id}` | Delete an RFP |

### Create an RFP

Send a `POST` request to `/rfps/` with a JSON body:

```json
{
  "title": "Website Development Project",
  "description": "Select a vendor to develop our company website",
  "budget": 500000
}
```

A successful request returns `201 Created` and the newly created RFP, including its generated ID, status, and creation timestamp.

### Update an RFP

Send a `PUT` request to `/rfps/{rfp_id}`. The request body must include all update fields:

```json
{
  "title": "Website Redesign Project",
  "description": "Select a vendor to redesign our company website",
  "budget": 600000,
  "status": "open"
}
```

The `status` value must be `open` or `closed`.

## Database

The application uses SQLite with the connection URL:

```text
sqlite:///./rfp.db
```

SQLAlchemy creates the `rfps` table when the application starts. The database file is stored in the project directory.

## Validation

- `title` must be between 3 and 200 characters.
- `description` must contain at least 10 characters.
- `budget` must be greater than zero.
- `status` must be `open` or `closed` when updating an RFP.

If an RFP ID does not exist, the API returns `404 Not Found`.

## Testing the API

Open Swagger UI at http://127.0.0.1:8000/docs to try the endpoints directly from your browser.

## Current Scope

This version provides RFP CRUD functionality. Vendor management and evaluation features are not included yet.
