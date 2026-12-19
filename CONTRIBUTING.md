# Contributing

## Development setup
1. Install Python 3.10+.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`.
4. Run tests: `pytest`.
5. Start the server: `uvicorn app.main:app --reload`.

## Guidelines
- Keep physics calculations independent from FastAPI.
- State assumptions and SI units in docstrings and documentation.
- Validate inputs at the API boundary.
- Add tests for analytical limits, conservation laws, and invalid inputs.
- Explain numerical methods and expected sources of error.

Pull requests should describe the physical model, equations, assumptions, and tests.
