# Address Book FastAPI

## Setup

- Create and activate a virtual environment
```
python -m venv .venv
.venv\\Scripts\\activate
```

- Install dependencies
```
pip install -r requirements.txt
```

- Run the API
```
uvicorn app.main:app --reload
```

- Open docs
```
http://127.0.0.1:8000/docs
```

## API Summary

- Create address: POST /addresses
- Get address by id: GET /addresses/{id}
- List addresses: GET /addresses
- Update address: PUT /addresses/{id}
- Delete address: DELETE /addresses/{id}
- Nearby search: GET /addresses/nearby?lat=..&lon=..&distance_km=..

The app uses SQLite stored at address_book.db in the project root. Tables are auto-created on startup.
# address-book-fastapi
