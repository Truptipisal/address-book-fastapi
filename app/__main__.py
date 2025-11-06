try:
    import uvicorn
except ModuleNotFoundError as e:
    raise ModuleNotFoundError(
        "Uvicorn is not installed in the current interpreter. Activate the project venv and install requirements:\n"
        ".\\.venv\\Scripts\\Activate.ps1 && pip install -r requirements.txt\n"
        "Or run with the venv interpreter directly:\n"
        ".\\.venv\\Scripts\\python.exe -m app"
    ) from e

if __name__ == "__main__":
    # Allows: python -m app
    uvicorn.run("app.main:app", host="127.0.0.1", port=8002, reload=True)
