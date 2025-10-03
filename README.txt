
EduAnalytics — Flask Backend Upgrade
What is included:
- Flask app (app.py) that serves index, provides API endpoints:
  - GET /api/branches -> list of available branches
  - GET /api/dataset/<branch> -> returns CSV rows as JSON
  - POST /upload -> upload CSV for a branch (form data: branch, file)
  - GET /datasets/<filename> -> download dataset CSV
- Templates and static files included
- Sample datasets for CSE, IT, ECE, ME, CE (15 students each)
How to run:
1. Create a virtualenv and install requirements: pip install -r requirements.txt
2. Run the server: python app.py
3. Open http://127.0.0.1:5000 in your browser.
Notes:
- This is a demo; change app.secret_key before production and add authentication for uploads.
