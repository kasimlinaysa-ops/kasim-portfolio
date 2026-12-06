# Linaysa P. Kasim — Personal Portfolio

An elegant, soft-editorial, fully responsive personal portfolio website for **Linaysa P. Kasim**, built with **Python**, **Django 5.0.4**, **SQLite**, **HTML5**, **CSS3**, and **Vanilla JavaScript**.

## Visual & Design Identity

- **Palette**: Soft Pink (`#F8C8DC`), Crisp White (`#FFFFFF`), and Mauve (`#A65D78`).
- **Typography**: `Playfair Display` for expressive editorial headings and `Poppins` for clean, readable body text.
- **Inspiration**: Inspired by [https://rence23.pythonanywhere.com/](https://rence23.pythonanywhere.com/) for layout rhythm, smooth transitions, and interactive polish—reimagined with an original feminine minimalist aesthetic.

## Features

- **Responsive Navigation Bar**: Smooth scrolling, active section scroll-spy indicator, and an animated mobile hamburger drawer (`Home`, `About`, `Work`, `Toolkit`, `Contact`).
- **Hero Section**: Prominent personal portrait of Linaysa P. Kasim, editorial typography, call-to-action buttons, and subtle floating accents.
- **Introduction & About Me**: Editorial layouts preserving Linaysa's personal story, student journey, and aspirations.
- **My Favorite Activities (Hobbies)**: Five uniform 4:3 image cards with hover zoom and smooth reveal animations.
- **Project Overview**: Highlights the portfolio goals, primary design reference, color system, and typography pairing.
- **Toolkit / My Skills**: Categorized into **Design Tools** (Figma, Photoshop, Video Editing) and **Development Tools** (Django, JavaScript, HTML, CSS) with recognizable SVG brand logos.
- **Functional Django Contact Form**: CSRF-protected form with server-side validation, AJAX progressive enhancement (plus native POST fallback), clear success/error feedback, SQLite persistence (`ContactMessage`), and Django Admin management.

## Project Structure

```text
linaysa-portfolio/
├── config/                         # Django project settings & root URLs
│   ├── settings.py
│   └── urls.py
├── portfolio/                      # Main portfolio application
│   ├── migrations/                 # Database migrations
│   ├── static/portfolio/
│   │   ├── css/style.css           # Editorial stylesheet
│   │   ├── js/main.js              # Vanilla JS interactions & form handler
│   │   └── images/                 # Organized portrait & hobby images
│   ├── templates/portfolio/
│   │   ├── base.html
│   │   ├── home.html
│   │   └── partials/
│   │       ├── navbar.html
│   │       ├── footer.html
│   │       └── tool_logo.html
│   ├── admin.py                    # ContactMessage admin registration
│   ├── forms.py                    # ContactForm validation
│   ├── models.py                   # ContactMessage SQLite model
│   ├── tests.py                    # Automated Django test suite
│   ├── urls.py
│   └── views.py
├── manage.py
├── requirements.txt
└── README.md
```

## Replacing Images Easily

All portfolio images are organized in `portfolio/static/portfolio/images/`:

- `linaysa-portrait.jpg` — Hero portrait
- `intro-editorial.jpg` — Introduction visual
- `about-student.jpg` — About Me study visual
- `hobby-gaming.jpg` — Playing Online Games
- `hobby-singing.jpg` — Singing
- `hobby-dancing.jpg` — Dancing
- `hobby-movies.jpg` — Watching Movies and Sleeping
- `hobby-wattpad.jpg` — Reading Wattpad

To replace any photo, simply swap the file in that directory keeping the same filename.

## Local Setup & Installation

> **Prerequisite**: Python 3.10+ (Django 5.0.4 requires Python 3.10 or newer).

1. **Navigate to the project directory**:
   ```bash
   cd linaysa-portfolio
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python3.12 -m venv .venv
   source .venv/bin/activate        # macOS / Linux
   # .venv\Scripts\activate         # Windows
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create an administrator account (to view submitted contact messages in Django Admin)**:
   ```bash
   python manage.py createsuperuser
   ```

6. **Launch the development server**:
   ```bash
   python manage.py runserver
   ```

7. **Open the website**:
   - Portfolio: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
   - Admin Panel: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

## Running Tests

```bash
python manage.py test portfolio
```
