# ICT Service Portal - Project Documentation

## Table of Contents
1. [Project Overview](#project-overview)
2. [Technology Stack](#technology-stack)
3. [Project Structure](#project-structure)
4. [Features](#features)
5. [Database Models](#database-models)
6. [URL Configuration](#url-configuration)
7. [Views](#views)
8. [Templates](#templates)
9. [Static Files](#static-files)
10. [Installation & Setup](#installation--setup)
11. [Usage](#usage)
12. [Admin Interface](#admin-interface)
13. [Customization](#customization)
14. [Default Services](#default-services)

---

## Project Overview

The **ICT Service Portal** (also known as **ICT Digital Gateway**) is a Django-based web application designed to serve as a central access point for all ICT digital services at a university. It provides a modern, responsive interface where users can discover and access various university platforms and services.

### Key Objectives
- Centralize access to university ICT services
- Provide a modern, user-friendly interface
- Enable easy service management through admin interface
- Support dynamic service addition/removal

---

## Technology Stack

| Component | Technology | Version |
|-----------|------------|---------|
| Backend Framework | Django | 6.0.2 |
| Database | SQLite | 3.x |
| Python | Python | 3.x |
| Frontend | HTML5, CSS3, JavaScript | - |
| Fonts | Google Fonts (Inter, Poppins) | - |

---

## Project Structure

```
ict_service_portal/
├── manage.py                    # Django management script
├── db.sqlite3                   # SQLite database file
├── ict_service_portal/         # Main project directory
│   ├── __init__.py
│   ├── settings.py              # Django settings
│   ├── urls.py                  # Root URL configuration
│   ├── wsgi.py                  # WSGI application
│   └── asgi.py                  # ASGI application
├── services/                    # Services app (main functionality)
│   ├── __init__.py
│   ├── admin.py                 # Admin configuration
│   ├── apps.py                 # App configuration
│   ├── models.py               # Database models
│   ├── tests.py                # Unit tests
│   ├── urls.py                  # App URL patterns
│   ├── views.py                 # View functions
│   └── migrations/              # Database migrations
│       └── 0001_initial.py
├── templates/                   # HTML templates
│   └── portal/
│       └── home.html           # Main portal template
├── static/                      # Static files (development)
│   ├── css/
│   │   └── style.css          # Main stylesheet
│   └── images/
│       └── logo.png            # University logo
├── staticfiles/                 # Collected static files
│   ├── admin/                  # Django admin static files
│   ├── css/
│   └── images/
└── media/                       # User-uploaded files
    └── icons/                   # Service icons storage
```

---

## Features

### Implemented Features

1. **Service Catalog Display**
   - Grid-based layout showing all available ICT services
   - Service cards with icon, name, and description
   - Direct links to each service platform

2. **Real-time Search**
   - Client-side search functionality
   - Filters services by name as user types
   - Instant results without page reload

3. **Responsive Design**
   - Fully responsive layout (desktop, tablet, mobile)
   - Breakpoints: 1400px, 1024px, 768px
   - Optimized for all screen sizes

4. **Visual Effects**
   - Card hover animations with smooth transitions
   - Fade-in animation on page load
   - Gradient backgrounds and overlays
   - Animated hero section with pattern

5. **Dynamic Service Management**
   - Services stored in database
   - Can be added/edited/removed via admin interface
   - Supports custom icons per service
   - Active/inactive status toggle

6. **Default Services Fallback**
   - Displays 8 default services when database is empty
   - ICT FileFlow, E-Library, LMS, Student Portal
   - Webmail, Wi-Fi Access, IT Helpdesk, VPN

---

## Database Models

### Service Model

The `Service` model represents an ICT service accessible through the portal.

```python
class Service(models.Model):
    name = models.CharField(max_length=100)
    url = models.URLField()
    icon = models.ImageField(upload_to='icons/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
```

| Field | Type | Description |
|-------|------|-------------|
| `id` | AutoField | Primary key (auto-generated) |
| `name` | CharField(100) | Service name |
| `url` | URLField | External URL to the service |
| `icon` | ImageField | Optional icon image (stored in `media/icons/`) |
| `is_active` | BooleanField | Whether service is displayed (default: True) |
| `created_at` | DateTimeField | Auto-populated creation timestamp |

---

## URL Configuration

### Root URL Configuration (`ict_service_portal/urls.py`)

```python
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('services.urls')),
]
```

- `/admin/` - Django admin interface
- `/` - Services app portal home

### Services App URL Configuration (`services/urls.py`)

```python
urlpatterns = [
    path('', portal_home, name='portal_home'),
]
```

| URL Pattern | View | Name |
|-------------|------|------|
| `/` | `portal_home` | `portal_home` |

---

## Views

### Portal Home View (`services/views.py`)

```python
def portal_home(request):
    services = Service.objects.filter(is_active=True)
    return render(request, 'portal/home.html', {'services': services})
```

**Functionality:**
1. Queries all active services from database
2. Renders the home template with services context
3. If no services in database, template shows default services

---

## Templates

### Home Template (`templates/portal/home.html`)

The main template file containing:

- **Header**: University logo and portal title
- **Hero Section**: Welcome message with call-to-action
- **Services Section**: Search bar and services grid
- **Footer**: Contact info and copyright

#### Template Features:
- Django template language for dynamic content
- Static file loading for CSS and images
- JavaScript for search and animations
- SVG icons as fallback when no custom icon uploaded

#### Key Template Variables:
| Variable | Description |
|----------|-------------|
| `services` | QuerySet of active Service objects |
| `service.name` | Service name |
| `service.url` | Service URL |
| `service.icon` | Service icon image URL |

---

## Static Files

### CSS Stylesheet (`static/css/style.css`)

A comprehensive stylesheet with:

- **CSS Variables**: Theme colors, fonts, shadows
- **Reset & Base Styles**: Normalize browser defaults
- **Header Styles**: Sticky navigation
- **Hero Section**: Gradient background with pattern overlay
- **Services Section**: Grid layout with card animations
- **Footer Styles**: Three-column layout
- **Responsive Design**: Media queries for all devices

#### Color Scheme:
| Color | Hex Code | Usage |
|-------|----------|-------|
| Primary | `#0D2C54` | Headers, primary buttons |
| Secondary | `#1E4D8C` | Accents, links |
| Accent | `#2ECC71` | Call-to-action buttons |
| Background | `#f8f9fa` | Page background |
| White | `#FFFFFF` | Cards, header |

#### Typography:
- **Primary Font**: Poppins (headings)
- **Secondary Font**: Inter (body text)

### Images (`static/images/`)
- `logo.png` - University logo (203KB)

---

## Installation & Setup

### Prerequisites

- Python 3.8+
- Django 6.0.2

### Installation Steps

1. **Clone/Create the project**
   ```
   cd your_project_directory
   ```

2. **Create virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # OR
   source venv/bin/activate  # Linux/Mac
   ```

3. **Install Django**
   ```bash
   pip install django
   ```

4. **Run migrations**
   ```bash
   cd ict_service_portal
   python manage.py migrate
   ```

5. **Create admin user**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Portal: http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/admin/

---

## Usage

### Adding New Services

1. Navigate to `/admin/`
2. Login with superuser credentials
3. Click on "Services" → "Add Service"
4. Fill in the details:
   - **Name**: Service name (e.g., "E-Learning")
   - **URL**: Full URL (e.g., "https://elearning.ictuniversity.edu")
   - **Icon**: Upload an icon image (optional)
   - **Is active**: Check to make visible
5. Click "Save"

### Managing Services

- **Edit**: Click on service name in admin list
- **Delete**: Select service(s) and choose delete action
- **Toggle visibility**: Uncheck "Is active" to hide from portal

---

## Admin Interface

The Django admin is pre-configured to manage the `Service` model.

### Admin Features:
- List view with all services
- Search functionality
- Filtering by active status
- Add/Change/Delete operations
- Automatic timestamp display

### Access:
```
URL: /admin/
Required: Superuser account
```

---

## Customization

### Modifying Colors

Edit CSS variables in `static/css/style.css`:

```css
:root {
    --primary-color: #0D2C54;    /* Change header/primary */
    --secondary-color: #1E4D8C;  /* Change accents */
    --accent-color: #2ECC71;     /* Change CTA buttons */
}
```

### Adding New Services Programmatically

```python
# In Django shell
from services.models import Service

Service.objects.create(
    name="New Service",
    url="https://service.example.com",
    is_active=True
)
```

### Modifying Default Services

Edit the template `templates/portal/home.html` in the `{% else %}` block (lines 79-180).

---

## Default Services

When the database has no active services, the portal displays these default services:

| Service | Description |
|---------|-------------|
| ICT FileFlow | Document management and workflow system |
| E-Library | Digital library and research resources |
| LMS | Learning Management System |
| Student Portal | Student information and registration |
| Webmail | University email services |
| Wi-Fi Access | Campus wireless network |
| IT Helpdesk | Technical support and tickets |
| VPN | Remote access to university network |

---

## Development Commands

| Command | Description |
|---------|-------------|
| `python manage.py runserver` | Start development server |
| `python manage.py makemigrations` | Create database migrations |
| `python manage.py migrate` | Apply database migrations |
| `python manage.py createsuperuser` | Create admin user |
| `python manage.py collectstatic` | Collect static files |
| `python manage.py check` | Check for errors |

---

## License

Copyright © {% now "Y" %} ICT University. All rights reserved.

---

## Support

For technical support:
- **Email**: support@ictuniversity.edu
- **Location**: CISCOLAB, ICT University
