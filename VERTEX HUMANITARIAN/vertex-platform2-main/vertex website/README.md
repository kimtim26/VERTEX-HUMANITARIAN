# Vertex Humanitarian & Development Consultancy Website

A professional Django website foundation for Vertex Humanitarian & Development Consultancy.

## Local development

1. Create and activate a virtual environment:
   - Windows: `py -m venv .venv`
   - Windows PowerShell: `.venv\Scripts\Activate.ps1`

2. Install dependencies:
   `pip install -r requirements.txt`

3. Create the database:
   `python manage.py migrate`

4. Start the development server:
   `python manage.py runserver`

5. Open:
   `http://127.0.0.1:8000/`

## GitHub

Initialize Git, commit the project, create a GitHub repository, then add the GitHub remote and push.

Do not commit `.env`, passwords, API keys, production secrets, or private company documents.

## Production

Production settings and Namecheap deployment will be configured after the client's hosting plan is confirmed.
