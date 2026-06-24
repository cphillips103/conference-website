# Google Cloud Tech Summit 2026 website

A premium, highly interactive, 1-day technical conference informational website built with **Python & Flask** on the backend, and **semantic HTML, vanilla CSS (glassmorphism design system), and vanilla JS** on the frontend. 

The conference theme centers on **Google Cloud Technologies**, featuring 8 tech talks spanning Serverless, AI/ML, Real-time Analytics, and Cloud Security.

---

## 🌟 Key Features

1. **Aesthetic Hero Hub**: Showcases the summit date, hybrid location, detailed summary, and an active live countdown timer.
2. **8 Google Cloud Technical Sessions**: Handcrafted schedule structure detailing talk numbers, titles, detailed descriptions, time slots, and tracks.
3. **Structured Speakers**: Individual talks support 1 or 2 speakers, each featuring speaker initials (avatar bubbles), full names, and deep-linked LinkedIn icons.
4. **Structured Breaks**: Features morning and afternoon breaks, plus a prominent **60-minute Networking Lunch Break** highlighted with warm ambient styling and specific iconography.
5. **Instant Client-Side Search**: Users can type in the search bar to filter session cards instantly by:
   - Talk Title
   - Speaker Names (First or Last)
   - Categories / Tracks
   - Detailed Description text
6. **Track Filters (Category Chips)**: Quick-select chips allow filtering schedules by specific cloud disciplines (e.g. Serverless & Containers, AI & Machine Learning, Data Analytics, Security & Governance) with active visual states.
7. **Premium Glassmorphism Style**: Implements modern dark-mode aesthetics using space-dark background gradients, blurred semi-transparent panels, colored track badges, micro-animations, and fluid hover-up effects.
8. **Responsive Layout**: Fluid CSS Grid and Flexbox system designed to support desktop monitors, tablets, and mobile screens.

---

## 📂 Project Structure

```text
conference-website/
├── static/
│   ├── css/
│   │   └── styles.css      # Core styles, glassmorphic system, and responsive rules
│   └── js/
│       └── main.js        # Instant filtering, search triggers, & countdown clock logic
├── templates/
│   └── index.html         # Main web template (SEO optimized, semantic structures)
├── app.py                 # Flask server, route configurations, & structured dummy data
├── requirements.txt       # Python project dependencies
└── README.md              # Technical documentation
```

---

## 🚀 Setup & Execution Guide

Follow these steps to run the application on your local machine:

### 1. Prerequisites
Ensure you have **Python 3.8 or later** installed. You can check your version by running:
```bash
python --version
```

### 2. Clone/Extract the Code base
Navigate into the project directory:
```bash
cd c:/Users/chris/agy2-projects/conference-website
```

### 3. Initialize a Python Virtual Environment
Creating a virtual environment ensures dependencies remain isolated.
* **On Windows (PowerShell):**
  ```powershell
  python -m venv venv
  .\venv\Scripts\Activate.ps1
  ```
* **On Linux / macOS:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### 4. Install Dependencies
Install the required packages using pip:
```bash
pip install -r requirements.txt
```

### 5. Launch the Server
Start the Flask development server:
```bash
python app.py
```
By default, Flask will run on **`http://127.0.0.1:5000`** (or another port if port 5000 is occupied, e.g. port 8080).

### 6. Access the Application
Open your web browser of choice and visit:
```text
http://127.0.0.1:5000
```

---

## 🛠️ Making Further Changes

### Adding or Modifying Sessions
The database is represented in-memory as a list of dicts in `app.py` under the `SCHEDULE` list variable.
To add a new talk or break, insert a dictionary containing the matching schema:

```python
# For a Technical Talk
{
    "type": "talk",
    "id": 9,
    "title": "Your New Google Cloud Talk",
    "time": "04:30 PM - 05:15 PM",
    "categories": ["Serverless & Containers"],
    "description": "Short explanation of session contents.",
    "speakers": [
        {"first_name": "Developer", "last_name": "One", "linkedin": "https://linkedin.com/..."}
    ]
}

# For a Break/Event
{
    "type": "break",
    "id": "closing-keynote",
    "title": "Closing Keynote & Prizes",
    "time": "05:15 PM - 05:45 PM",
    "duration_minutes": 30,
    "is_lunch": False
}
```

### Customizing Styles
To change background gradients, typography, hover colors, or responsiveness rules, edit [styles.css](file:///c:/Users/chris/agy2-projects/conference-website/static/css/styles.css).
- Accent colors and sizes are mapped to **CSS custom properties** inside `:root` (lines 2–35) for fast global theme changes.

### Customizing Frontend Filters
Interactive behaviors, search match indices, and the date countdown calculation can be adjusted in [main.js](file:///c:/Users/chris/agy2-projects/conference-website/static/js/main.js).
- Update the `data-date` attribute in `index.html` on the `#countdown-wrapper` element to change the target conference date.
