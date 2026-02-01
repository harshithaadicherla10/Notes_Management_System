# Notes Management System

A full-stack Flask web application that allows users to create, manage, and organize personal notes with authentication and session management.

## Features
- User registration and login
- Forgot and reset password functionality
- Create, update, and delete notes
- View all notes and single note details
- Session-based authentication
- Responsive UI using HTML and CSS

## Project Structure

Notes_management_system/

├── app.py

├── requirements.txt

├── templates/

│ ├── about.html

│ ├── addnote.html

│ ├── base.html

│ ├── contact.html

│ ├── forgot_password.html

│ ├── login.html

│ ├── register.html

│ ├── reset_password.html

│ ├── singlenote.html

│ ├── updatenote.html

│ └── viewnotes.html

├── static/

  └── style.css


## Tech Stack
- Python
- Flask
- SQL / Database (SQLite/MySQL)
- HTML
- CSS

## How to Run Locally
1. Clone the repository  
   git clone https://github.com/yourusername/notes-management-system.git

2. Navigate to project directory  
   cd notes-management-system

3. Install dependencies  
   pip install -r requirements.txt

4. Run the application  
   python app.py

5. Open browser and visit  
   http://127.0.0.1:5000/

## Future Enhancements
- Note categorization and tags
- Search and pagination
- Email-based password reset
