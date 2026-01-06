# Demo Camera (FastAPI)

A simple demo application for learning:
- HTTP file upload
- WebSockets (real-time updates)
- Serving static HTML pages with FastAPI


---

## What the application does

- Open **tree.html** on a desktop browser to view the tree.
- Open **cam.html** on a mobile device to take a photo.
- The photo is uploaded to the backend.
- The tree view updates instantly via WebSocket.

---

## Project structure

```
democam/
  backend/
    main.py
    requirements.txt
  public/
    cam.html
    tree.html
    styles.css
    tree.css
    ...
  uploads/
```

---

## Prerequisites

- Python **3.10 or newer**
- A modern web browser (Chrome, Edge, Firefox)

Check Python version:

```bash
python --version
```

---

## Running the application locally

### 1. Create and activate a virtual environment

From the project root:

```bash
cd backend
python -m venv .venv
```

Activate the virtual environment:

**Windows (PowerShell)**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Start the backend server

Run the server on port **3002**:

```bash
uvicorn main:app --reload --port 3002
```

You should see output similar to:

```
Uvicorn running on http://127.0.0.1:3002
```

---

## Using the application

Open these pages in your browser:

- **Tree view**  
  http://localhost:3002/tree.html

- **Camera view**  
  http://localhost:3002/cam.html  
  (alternative versions: `cam-zoom.html`, `cam-basic.html`)

Take a photo on the camera page.  
The image appears immediately on the tree page without reloading.

---

## Technical notes

- Uploaded images are stored in the `uploads/` folder.
- The WebSocket endpoint used by the frontend is `/ws`.
- The backend also serves all static HTML and CSS files.

---

## Intended learning goals

This demo introduces:
- HTTP POST file uploads
- WebSocket-based real-time communication
- A minimal FastAPI backend
- Serving legacy HTML without a frontend framework

---

## License

MIT
