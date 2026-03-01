# TechPulse: AI Tools & Global Tech News Portal

## Overview
TechPulse is a Django-based web application that serves as an intelligence portal for AI tools and global tech news. The project helps users explore different AI tools, track trending solutions, and read the latest tech news related to these modules.

## Features
- **AI Tools Directory:** View, explore, and add new AI tools.
- **Tech News:** Stay updated with the latest news articles linked to specific AI tools.
- **Relational Data:** News articles are associated with specific AI tools using Foreign Keys in Django models.
- **Database Integration:** Utilizes a MySQL database (`techpulse`) for robust persistent data storage.
- **Minimalist "Beginner" UI:** Refactored interface focusing on fundamental HTML/CSS layouts that avoid heavy modern styling (fully cross-browser compatible, including aggressive ad-blockers like Brave).
- **Demo Data:** Includes a built-in generic population script to immediately demo functionality without manual entry.

## Project Structure
- **`TechPulse/`**: Main Django project configuration (settings, routing).
- **`ai_tools/`**: Django app managing the catalog of AI tools (Models: `AITool`).
- **`tech_news/`**: Django app handling news articles associated with AI tools (Models: `NewsArticle`).

## Prerequisites
- Python 3.8+
- MySQL Server
- `pip` (Python package installer)

## Setup Instructions

### 1. Clone the Repository (or navigate to the project directory)
```bash
git clone <repository_url>
cd assignment3
```

### 2. Create a Virtual Environment
```bash
python -m venv venv
```

### 3. Activate the Virtual Environment
- **Windows:**
  ```cmd
  venv\Scripts\activate
  ```
- **macOS/Linux:**
  ```bash
  source venv/bin/activate
  ```

### 4. Install Dependencies
Make sure you have Django and PyMySQL installed. **Important**: Always ensure you are installing and running commands using your virtual environment's Python executable. If you encounter `ModuleNotFoundError: No module named 'django'`, you should explicitly use the `python` executable inside your `venv`:

- **Windows:**
  ```bash
  .\venv\Scripts\python.exe -m pip install django pymysql
  ```
- **macOS/Linux:**
  ```bash
  ./venv/bin/python -m pip install django pymysql
  ```
*(Note: If a `requirements.txt` file is generated later, you can also run `.\venv\Scripts\python.exe -m pip install -r requirements.txt`).*

### 5. Configure the Database
The project refers to a MySQL database named `techpulse`.
1. Ensure your MySQL service is running.
2. Log in to your MySQL terminal (e.g., using XAMPP, WAMP, or standalone MySQL Server):
   ```bash
   mysql -u root -p
   ```
3. Create the database:
   ```sql
   CREATE DATABASE techpulse;
   ```
*(Note: By default, `settings.py` expects the MySQL user `root` with a password `181488` on `localhost` port `3306`. If your credentials differ, update the `DATABASES` configuration inside `TechPulse/settings.py`).*

### 6. Apply Migrations
Generate and apply the database schema based on the application models using the virtual environment:
```bash
.\venv\Scripts\python.exe manage.py makemigrations ai_tools tech_news
.\venv\Scripts\python.exe manage.py migrate
```

### 7. Create a Superuser (Optional but Recommended)
To access and manage your data via the Django Admin interface:
```bash
.\venv\Scripts\python.exe manage.py createsuperuser
```
Follow the prompts to set up your admin username, email, and password.

### 8. Populate Initial Demo Data (Optional)
To instantly populate the database with a few AI Tools (ChatGPT, Midjourney, GitHub Copilot) and corresponding tech news:
```bash
.\venv\Scripts\python.exe populate_db.py
```

### 9. Run the Development Server
Start the local server:
```bash
.\venv\Scripts\python.exe manage.py runserver
```

### 10. Access the Application
Open your web browser and navigate to:
- **Home / AI Tools:** [http://127.0.0.1:8000/tools/](http://127.0.0.1:8000/tools/)
- **Tech News:** [http://127.0.0.1:8000/news/](http://127.0.0.1:8000/news/)
- **Admin Panel:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

## Usage & Testing
1. Ensure your virtual environment is active and running the Django server (`python manage.py runserver`).
2. Login to the **Admin Panel** (`/admin/`) to verify AI Tools and News Articles.
3. Access the frontend to view the cleanly refactored minimal Web UI.
4. Use the built-in form at `/tools/add/` to insert new data securely.

## License
This project is for educational purposes.
