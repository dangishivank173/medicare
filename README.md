# Online Doctor Appointment System

An enterprise-grade, SaaS-level healthcare platform for booking doctor appointments online.

## Features

*   **User Roles:** Patient, Doctor, Admin.
*   **Authentication:** Secure registration and login with role-based access control.
*   **Patient Portal:** Book appointments, view history, cancel appointments.
*   **Doctor Portal:** View upcoming schedule, approve/complete appointments.
*   **Admin Dashboard:** Overview analytics, manage users.
*   **UI/UX:** Premium, fully responsive, modern design with animations.

## Tech Stack

*   **Frontend:** HTML5, CSS3 (Modular), Vanilla JS
*   **Backend:** Python Flask
*   **Database:** SQLite (Default for portability) / MySQL (Production ready)

## Installation

1.  **Clone the repository** (or navigate to the project folder).
2.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```
3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Running the Application

1.  **Run the app**:
    ```bash
    python app.py
    ```
2.  **Access the application**:
    Open your browser and go to `http://127.0.0.1:5000`.

## Database Setup

*   The application uses **SQLite** by default for immediate testing. It will automatically create `site.db` and seed it with an Admin user and sample Doctors on the first run.
*   **Admin Credentials**:
    *   Email: `admin@medicare.com`
    *   Password: `admin123`
*   **Doctor Credentials** (Sample):
    *   Email: `sarah@medicare.com`
    *   Password: `doctor123`

### Using MySQL

To use MySQL:

1.  Create a MySQL database (e.g., `medicare_db`).
2.  Update the `.env` file:
    ```
    DATABASE_URI=mysql+pymysql://username:password@localhost/medicare_db
    ```
3.  Install the MySQL driver if not already present (included in requirements implicitly via Flask-SQLAlchemy but `pymysql` might be needed):
    ```bash
    pip install pymysql
    ```

## Project Structure

```
/online_doctor_system
    /static         # CSS, JS, Images
    /templates      # HTML Templates
    /models         # Database Models
    /routes         # Flask Blueprints
    /config         # Configuration
    app.py          # Entry Point
    extensions.py   # Flask Extensions (DB, Auth)
```
