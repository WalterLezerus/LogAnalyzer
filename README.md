# Log Analyzer

A web app that parses `.txt` log files and surfaces key stats: total logs, error count, most common log type, and unique users. Built with a Flask backend and plain HTML/CSS/JS frontend.

---

## Project Structure

```
LogAnalyzer/
├── RestApiHandler.py   # Flask API and static file serving
├── processer.py        # Log parsing logic
├── frontend/
│   ├── index.html
│   └── script.js
└── logs/
    └── *.txt           # Drop log files here
```

---

## Requirements

- Python 3.x
- Flask

Install Flask:
```bash
pip install flask
```

---

## Running the App

```bash
python RestApiHandler.py
```

Then open `http://localhost:5000` in your browser.

---

## API

### `GET /logs`
Returns a list of log files found in the `logs/` folder.

```json
{ "files": ["app.txt", "errors.txt"] }
```

### `POST /analyze`
Parses a log file and returns stats.

Request:
```json
{ "log_name": "app.txt" }
```

Response:
```json
{
  "total_logs": 86,
  "error_logs": 10,
  "most_common_log": "INFO Response sent",
  "unique_users": ["42", "87", "15"]
}
```

---

## Log Format

The parser expects lines in this format:

```
2025-02-01 10:01:22 INFO User login successful userId=42
```

Fields by position:
- `[0]` Date
- `[1]` Time
- `[2]` Level (`INFO` or `ERROR`)
- `[3]` `[4]` First two words of the message (used for categorization)

User IDs are extracted from any `userId=` key in the line.

---

## Adding Log Files

Drop `.txt` files into the `logs/` folder and they'll appear in the file select dropdown automatically.
