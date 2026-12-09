# Job Portal

A full stack web application built with **Python (Django)** that connects job seekers and recruiters on a single platform.

## Features

**Recruiter**
- Register and login with role-based access
- Post, edit and delete job listings
- Dashboard showing all posted jobs with applicant counts
- View applicants, open their resumes and update status (Applied / Shortlisted / Rejected)

**Job Seeker**
- Search and filter jobs by title, company and location
- Apply with PDF resume upload (PDF only, max 2MB)
- Duplicate application prevention
- "My Applications" page to track application status

**General**
- Custom User model with roles
- Pagination, success and error messages
- Responsive UI with Bootstrap 5 and custom CSS
- Active link highlighting in navbar

## Tech Stack

- **Backend:** Python, Django
- **Frontend:** HTML, CSS, JavaScript, Bootstrap 5
- **Database:** SQLite
- **Tools:** Git, GitHub, VS Code

## Screenshots

### Public Pages

| Home | Jobs |
|------|------|
| ![Home](screenshots/home.png) | ![Jobs](screenshots/jobs.png) |

### Authentication

| Login | Register |
|-------|----------|
| ![Login](screenshots/login.png) | ![Register](screenshots/register.png) |

### Job Seeker

| Apply for a Job | My Applications |
|-----------------|-----------------|
| ![Apply](screenshots/apply.png) | ![My Applications](screenshots/my-applications.png) |

### Recruiter

| Dashboard | Applicants |
|-----------|------------|
| ![Dashboard](screenshots/dashboard.png) | ![Applicants](screenshots/applicants.png) |

## Setup

1. Clone the repository
   ```bash
   git clone https://github.com/surya310310/jobportal.git
   cd jobportal
   ```
2. Create and activate a virtual environment
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```
4. Apply migrations
   ```bash
   python manage.py migrate
   ```
5. Create an admin user
   ```bash
   python manage.py createsuperuser
   ```
6. Run the server
   ```bash
   python manage.py runserver
   ```
7. Open `http://127.0.0.1:8000/`

## Project Structure

```
jobportal/
├── accounts/     # custom user, register, login, role decorators
├── jobs/         # jobs, applications, dashboard
├── config/       # project settings and urls
├── templates/    # HTML templates
├── static/       # CSS
└── manage.py
```

## Future Improvements

- AI-based resume match score
- Applicant profile page
- Email notifications
- Deployment

## Author

**Sivasuriyan K**
- GitHub: [surya310310](https://github.com/surya310310)
- Built as part of my Python Full Stack Development learning