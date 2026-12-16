# Flask & MongoDB Atlas DevOps Assignment

A modular Flask web application built with **Python 3.12.16**, featuring a RESTful JSON API route (`/api`) backed by a local JSON file (`data.json`) and a frontend registration form (`/`) connected to MongoDB Atlas with redirect-on-success (`/success`) and same-page error handling.

## Project Structure

```text
Flask_and_MongoDB_ShyamojjwalShit/
├── app.py
├── config.py
├── data.json
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
└── templates/
    ├── index.html
    └── success.html
```

## Environment Configuration (`.env`)

Create a `.env` file in the root project directory (`Flask_and_MongoDB_ShyamojjwalShit/.env`) with the following variables:

```env
MONGO_URI=mongodb+srv://<username>:<password>@<cluster-url>/?retryWrites=true&w=majority
CLUSTER_URL=
MONGO_USERNAME=
MONGO_PASSWORD=
SECRET_KEY=
```

### How `config.py` Resolves the Connection

* **Option A (Individual Credentials):** Leave `MONGO_URI` with its template placeholder (or blank) and fill in `CLUSTER_URL`, `MONGO_USERNAME`, and `MONGO_PASSWORD`. `config.py` automatically URL-encodes special characters in your username/password using `urllib.parse.quote_plus` and builds the `mongodb+srv://` URI.
* **Option B (Direct URI):** Replace `<username>`, `<password>`, and `<cluster-url>` directly inside `MONGO_URI` and leave the individual fields blank.

## Prerequisites & MongoDB Atlas Setup

1. **Python Version:** Python **3.12.16** installed on your system (`python3 --version`).
2. Create a free cluster on [MongoDB Atlas](https://cloud.mongodb.com/).
3. Under **Security → Database Access**, create a database user with read/write permissions.
4. Under **Security → Network Access**, whitelist your current IP address (or `0.0.0.0/0` for dynamic IPs) so TLS handshakes on port `27017` succeed.

## Local Installation & Execution

1. **Clone the repository and navigate to the folder:**
   ```bash
   git clone https://github.com/<your-username>/Flask_and_MongoDB_ShyamojjwalShit.git
   cd Flask_and_MongoDB_ShyamojjwalShit
   ```

2. **Create and activate a Python 3.12.16 virtual environment:**
   ```bash
   python3.12 -m venv venv
   source venv/bin/activate
   python --version  # Should output Python 3.12.16
   ```

3. **Install required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your `.env` file** using the template above.

5. **Start the Flask application:**
   ```bash
   python app.py
   ```
   The server runs at `http://127.0.0.1:5000`.

## Application Routes

| Route | Method(s) | Description |
| :--- | :--- | :--- |
| `/api` | `GET` | Reads `data.json` from the backend and returns the JSON list (`200 OK`). |
| `/` | `GET`, `POST` | Renders the frontend form and inserts submitted records into MongoDB Atlas. Redirects to `/success` on success, or displays an error banner on the same page without redirection on failure. |
| `/success` | `GET` | Displays the `"Data submitted successfully"` confirmation message. |