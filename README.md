# Unified Event Planning Platform

A comprehensive Django-based web application for managing events, vendors, guests, and budgets — designed primarily for Indian weddings, parties, and corporate events.

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Technology Stack](#2-technology-stack)
3. [Features](#3-features)
4. [Project Structure](#4-project-structure)
5. [Database Schema](#5-database-schema)
6. [Installation & Setup](#6-installation--setup)
7. [Key Modules](#7-key-modules)
8. [User Guide](#8-user-guide)
9. [Future Improvements](#9-future-improvements)
10. [Challenges & Solutions](#10-challenges--solutions)
11. [Application URLs](#11-application-urls)
12. [Key Design Decisions](#12-key-design-decisions)
13. [Viva Preparation Points](#13-viva-preparation-points)

---

## 1. Project Overview

### Purpose
A unified platform to manage all aspects of event planning:
- Create and manage multiple events
- Browse and book vendors
- Track guest lists with QR-based attendance
- Monitor budgets and expenses

### Target Users
- Event planners and coordinators
- Families organizing weddings
- Corporate event managers
- Individual party hosts

### Core Functionality
The system provides a complete lifecycle from event creation to post-event analysis, with automated features like budget prediction and QR code generation for seamless guest management.

---

## 2. Technology Stack

### Backend
| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.12+ | Primary language |
| Django | 6.0.3 | Web framework |
| SQLite | 3 | Database |

### Frontend
| Technology | Version | Purpose |
|------------|---------|---------|
| HTML5 | - | Page structure |
| Bootstrap | 5.3.0 | Responsive UI framework |
| Chart.js | - | Data visualization |
| Vanilla JavaScript | - | Client-side interactivity |

### Libraries & Dependencies
| Library | Purpose |
|---------|---------|
| Pillow | Image processing for QR codes |
| qrcode | QR code generation |

### Development Tools
| Tool | Purpose |
|------|---------|
| Git | Version control |
| SQLite | Local database |
| VS Code / PyCharm | IDE |

---

## 3. Features

### 3.1 Event Management
- **Create Events**: Name, date, time, venue, guest count
- **Edit/Delete Events**: Full CRUD operations
- **Event Dashboard**: Overview of each event's status
- **Auto Budget Prediction**: Automatically calculates suggested budget based on guest count (`guest_count × 800`)

### 3.2 Vendor Management
- **Vendor Listing**: Browse vendors by category (catering, photography, decoration, music)
- **Vendor Details**: Name, category, price, rating, approval status
- **Booking System**: Select event and book vendor directly
- **Auto Expense Creation**: Booking a vendor automatically creates an expense entry

### 3.3 Guest Management
- **Guest List**: Add guests with name, phone, email
- **RSVP Tracking**: Pending, Confirmed, Declined status
- **QR Code Generation**: Auto-generated unique QR code for each guest
- **Attendance Scanner**: Scan QR codes to mark guest attendance
- **Attendance Reports**: Track present vs absent guests

### 3.4 Budget & Expense Tracking
- **Expense Categories**: Venue, Catering, Decoration, Photography, Music, Misc
- **Expense Entry**: Amount, category, date, notes
- **Budget Monitoring**: Compare planned vs actual spending
- **Cost Summary**: View total expenses per event

### 3.5 Analytics Dashboard
- **Overview Statistics**: Total events, budgets, expenses
- **Expense Breakdown**: Pie chart by category
- **Attendance Analytics**: Pie chart showing present vs absent
- **Visual Reports**: Interactive charts for better insights

### 3.6 User Authentication
- **User Registration**: Create new accounts
- **Login/Logout**: Secure session management
- **User-specific Data**: Each user sees only their own events

---

## 4. Project Structure

```
event_manager/
│
├── unified_event_platform/     # Main Django Project
│   ├── __init__.py
│   ├── settings.py             # Django configuration
│   ├── urls.py                 # Root URL routing
│   ├── wsgi.py                 # WSGI entry point
│   └── asgi.py                 # ASGI entry point
│
├── events/                     # Event Management App
│   ├── __init__.py
│   ├── admin.py               # Admin interface config
│   ├── apps.py
│   ├── models.py              # Event model
│   ├── views.py               # Event CRUD views
│   ├── forms.py               # Event forms
│   ├── urls.py                # Event routes
│   └── migrations/
│
├── vendors/                    # Vendor Management App
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py              # Vendor, Booking models
│   ├── views.py               # Vendor & booking views
│   ├── forms.py               # Vendor forms
│   ├── urls.py                # Vendor routes
│   └── migrations/
│
├── guests/                     # Guest Management App
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py              # Guest model with QR
│   ├── views.py               # Guest & scanner views
│   ├── forms.py               # Guest forms
│   ├── urls.py                # Guest routes
│   └── migrations/
│
├── budget/                    # Budget Tracking App
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py              # Expense model
│   ├── views.py               # Expense views
│   ├── forms.py               # Expense forms
│   ├── urls.py                # Budget routes
│   └── migrations/
│
├── dashboard/                 # Analytics App
│   ├── __init__.py
│   ├── apps.py
│   ├── views.py               # Statistics aggregation
│   └── urls.py                # Dashboard routes
│
├── users/                     # User Authentication App
│   ├── __init__.py
│   ├── apps.py
│   ├── views.py               # Registration views
│   └── urls.py                # User routes
│
├── templates/                 # HTML Templates
│   ├── base.html              # Master layout
│   ├── events/                # Event templates
│   ├── vendors/               # Vendor templates
│   ├── guests/                # Guest templates
│   ├── budget/                # Budget templates
│   ├── dashboard/             # Dashboard template
│   ├── users/                 # User templates
│   └── registration/          # Auth templates
│
├── static/                    # Static Files
│   └── css/style.css          # Custom styles
│
├── media/                     # User Uploads
│   └── qr_codes/              # Generated QR codes
│
├── manage.py                  # Django CLI
├── requirements.txt           # Dependencies
└── db.sqlite3                 # SQLite Database
```

---

## 5. Database Schema

### Models Relationship Diagram

```
┌─────────────────────┐
│        User         │
│   (Django Auth)     │
│─────────────────────│
│ - username          │
│ - password          │
│ - email             │
└─────────┬───────────┘
          │
          │ 1:N
          ▼
┌─────────────────────┐      1:N      ┌─────────────────────┐
│        Event        │───────────────│       Guest         │
│─────────────────────│              │─────────────────────│
│ - id                │              │ - id                │
│ - name              │              │ - event (FK)        │
│ - date              │              │ - name              │
│ - time              │              │ - phone             │
│ - venue             │              │ - email             │
│ - budget            │              │ - rsvp_status       │
│ - predicted_budget  │              │ - attendance         │
│ - user (FK)         │              │ - qr_code           │
└─────────┬───────────┘              └─────────────────────┘
          │
          │ 1:N
          ▼
┌─────────────────────┐
│       Booking       │
│─────────────────────│
│ - id                │
│ - event (FK)        │
│ - vendor (FK)       │
│ - booking_date      │
│ - status            │
└─────────┬───────────┘
          │
          │ 1:1
          ▼
┌─────────────────────┐
│      Expense        │
│─────────────────────│
│ - id                │
│ - event (FK)        │
│ - category          │
│ - amount            │
│ - date              │
│ - notes             │
└─────────────────────┘

┌─────────────────────┐
│       Vendor        │
│─────────────────────│
│ - id                │
│ - name              │
│ - category          │
│ - price             │
│ - rating            │
│ - is_approved       │
│ - contact_info      │
└─────────────────────┘
```

### Model Details

#### Event Model
```python
- user: ForeignKey (User)
- name: CharField (max 200)
- date: DateField
- time: TimeField
- venue: CharField (max 255)
- budget: DecimalField (max_digits=12, decimal_places=2)
- guest_count: PositiveIntegerField
- predicted_budget: DecimalField (max_digits=12, decimal_places=2, null=True, blank=True; calculated as guest_count × 800 via save())
- created_at: DateTimeField (auto_now_add)
```

#### Vendor Model
```python
- name: CharField (max 200)
- category: CharField (choices)
- price: DecimalField
- rating: DecimalField (0-5)
- is_approved: BooleanField
- contact_info: TextField
```

#### Guest Model
```python
- event: ForeignKey (Event)
- name: CharField (max 200)
- phone: CharField (max 15)
- email: EmailField
- rsvp_status: CharField (choices)
- attendance: CharField (choices)
- qr_code: ImageField (auto-generated)
```

#### Expense Model
```python
- event: ForeignKey (Event)
- amount: DecimalField (max_digits=12, decimal_places=2)
- category: CharField (max_length=100)
- date: DateField
```

---

## 6. Installation & Setup

### Prerequisites
- Python 3.12 or higher
- pip (Python package manager)

### Steps

1. **Clone the repository**
```bash
git clone <repository-url>
cd event_manager
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run migrations**
```bash
python manage.py migrate
```

5. **Create superuser (admin access)**
```bash
python manage.py createsuperuser
```

6. **Run development server**
```bash
python manage.py runserver
```

7. **Access the application**
- Main app: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/

### Requirements.txt Contents
```
# Core Framework
Django>=5.0,<6.1

# QR Code Generation (for guest tickets)
qrcode[pil]>=7.4.0
Pillow>=10.2.0

# Django Internal Dependencies
sqlparse>=0.5.0
asgiref>=3.8.0
tzdata>=2025.1
```

---

## 7. Key Modules

### 7.1 Event Module (`events/`)
**Purpose:** Core event management

**Views:**
- `event_list` - List all events for user
- `event_create` - Create new event
- `event_detail` - View event details
- `event_delete` - Delete event

> **Note:** An edit/update view (`EventUpdateView`) is not yet implemented. Events can only be created and deleted from the UI.

**Forms:**
- `EventForm` - Event creation/editing form with validation

### 7.2 Vendor Module (`vendors/`)
**Purpose:** Vendor management and booking

**Views:**
- `VendorListView` - Browse all vendors
- `book_vendor` - Create booking and expense

**Models:**
- `Vendor` - Service provider details
- `Booking` - Event-Vendor association

**Key Feature:** Auto-creates expense when vendor is booked

### 7.3 Guest Module (`guests/`)
**Purpose:** Guest management and attendance tracking

**Views:**
- `GuestListView` - List guests for an event
- `add_guest` - Add new guest
- `qr_scanner` - Scan QR for attendance

**Key Feature:** Auto-generates QR code on guest creation

**QR Code Content:**
```
guest_id:X, event_id:Y
```

### 7.4 Budget Module (`budget/`)
**Purpose:** Expense tracking and budget monitoring

**Views:**
- `ExpenseListView` - List expenses for event
- `add_expense` - Add new expense
- `edit_expense` - Edit expense
- `delete_expense` - Delete expense

**Expense Categories:**
- Venue
- Catering
- Decoration
- Photography
- Music
- Miscellaneous

### 7.5 Dashboard Module (`dashboard/`)
**Purpose:** Analytics and visualizations

**Views:**
- `dashboard` - Main analytics view

**Statistics Calculated:**
- Total events count
- Total budget (sum of all event budgets)
- Total expenses (sum of all expenses)
- Expense breakdown by category
- Attendance statistics (present vs absent)

### 7.6 User Module (`users/`)
**Purpose:** User registration and authentication

**Views:**
- `register` - User registration
- Redirects to login page after registration

**Authentication:** Uses Django's built-in auth system

---

## 8. User Guide

### Registration & Login
1. Navigate to `/users/register/`
2. Fill in username, email, password
3. Login at `/accounts/login/`

### Creating an Event
1. Go to Events section
2. Click "Create New Event"
3. Fill details (name, date, venue, guest count)
4. System auto-calculates predicted budget

### Booking a Vendor
1. Go to Vendors section
2. Browse available vendors
3. Click "Book Now" on desired vendor
4. Select event from dropdown
5. Booking and expense created automatically

### Managing Guests
1. Go to specific event details
2. Click "Manage Guests"
3. Add guests with name, phone, email
4. QR code auto-generated for each guest

### Taking Attendance
1. Go to Guest Scanner
2. Scan guest QR code (or enter details manually)
3. Attendance marked as "Present"

### Tracking Expenses
1. Go to event details
2. Click "Budget & Expenses"
3. Add expenses manually or view auto-created ones
4. See breakdown by category

### Viewing Analytics
1. Go to Dashboard
2. View total statistics
3. See expense pie chart
4. Check attendance charts

---

## 9. Future Improvements

### Short-term Enhancements
1. **Email Notifications**
   - Send RSVP confirmations to guests
   - Email reminders for upcoming events
   - Expense alerts when budget exceeded

2. **Payment Integration**
   - Online payment gateway for vendor bookings
   - Payment status tracking
   - Invoice generation

3. **Enhanced Security**
   - Password strength validation
   - CSRF protection on all forms
   - Input sanitization and validation

4. **Image Uploads**
   - Event cover images
   - Vendor portfolio photos
   - Guest profile pictures

### Medium-term Enhancements
5. **Multi-language Support**
   - Hindi language option for Indian weddings
   - Regional language translations

6. **SMS Integration**
   - Send SMS to guests for RSVP
   - Event reminders via SMS
   - Customizable message templates

7. **Advanced Analytics**
   - Budget forecasting
   - Vendor performance metrics
   - Guest engagement analytics
   - Trend analysis over multiple events

8. **Task Management**
   - Event checklists
   - Deadline reminders
   - Assign responsibilities

### Long-term Enhancements
9. **Mobile Application**
   - Native Android/iOS app
   - Offline capability
   - Push notifications

10. **Cloud Deployment**
    - AWS/Azure/GCP hosting
    - PostgreSQL database
    - CDN for static files
    - Auto-scaling infrastructure

11. **AI/ML Integration**
    - Vendor recommendation engine
    - Budget optimization suggestions
    - Guest attendance prediction
    - Smart RSVP reminders

12. **Real-time Features**
    - Live seating arrangement
    - Real-time expense tracking
    - Live event updates

13. **Social Features**
    - Share event pages
    - Guest photo uploads
    - Event memories gallery

14. **Third-party Integrations**
    - Calendar sync (Google, Outlook)
    - Social media sharing
    - Transportation booking
    - Accommodation booking

15. **Reporting & Export**
    - PDF reports generation
    - Excel/CSV export
    - Print-friendly layouts

---

## 10. Challenges & Solutions

### Challenge 1: QR Code Generation
**Problem:** Generating unique QR codes for each guest

**Solution:** 
- Used `qrcode` library for generation
- Stored QR codes as images in `media/qr_codes/`
- Embedded guest_id and event_id in QR for easy lookup

### Challenge 2: Budget Prediction
**Problem:** Helping users set realistic budgets

**Solution:**
- Implemented formula: `predicted_budget = guest_count × 800`
- Based on average Indian wedding/event costs
- Presented as suggestion, users can override

### Challenge 3: User Data Isolation
**Problem:** Ensuring users only see their own data

**Solution:**
- Foreign key relationships between User and Event
- Filtered queries by current user
- Django's authentication system for access control

### Challenge 4: Seamless Booking Flow
**Problem:** Making vendor booking intuitive

**Solution:**
- Single-page booking with event selection
- Auto-creation of expense when booking
- Clear success/error messages

### Challenge 5: Attendance Tracking
**Problem:** Easy and quick attendance marking

**Solution:**
- QR code-based scanning system
- Fallback manual entry option
- Real-time attendance status updates

---

## 11. Application URLs

| URL | View | Description |
|-----|------|-------------|
| `/` | Redirect | Redirects to login |
| `/accounts/login/` | LoginView | User login |
| `/accounts/logout/` | LogoutView | User logout |
| `/users/register/` | register | User registration |
| `/dashboard/` | dashboard | Analytics dashboard |
| `/events/` | EventListView | List all events |
| `/events/event/new/` | EventCreateView | Create event |
| `/events/event/<id>/` | EventDetailView | Event details |
| `/events/event/<id>/edit/` | — | Not yet implemented |
| `/events/event/<id>/delete/` | EventDeleteView | Delete event |
| `/vendors/` | VendorListView | List vendors |
| `/vendors/book/` | book_vendor | Book vendor |
| `/guests/event/<id>/` | GuestListView | List guests |
| `/guests/add/` | add_guest | Add guest |
| `/guests/scanner/` | qr_scanner | QR scanner |
| `/budget/event/<id>/` | ExpenseListView | List expenses |
| `/budget/add/` | add_expense | Add expense |
| `/admin/` | Admin | Django admin panel |

---

## 12. Key Design Decisions

### Why Django?
- **Rapid Development:** Built-in admin, auth, ORM
- **Security:** Built-in protection against common vulnerabilities
- **Scalability:** Can handle from small to enterprise applications
- **Python Ecosystem:** Rich libraries for any feature addition

### Why SQLite?
- **Zero Configuration:** No separate server needed
- **Perfect for Development:** Ideal for learning and prototyping
- **Easy Portability:** Single file database

### Why Bootstrap?
- **Responsive Design:** Works on all devices
- **Pre-built Components:** Forms, buttons, modals ready
- **Fast Development:** Quick UI prototyping

### Why QR Codes?
- **Unique Identification:** Each guest gets unique code
- **Quick Attendance:** Scan instead of search
- **Offline Capable:** No internet needed at event

### Why Multiple Apps?
- **Separation of Concerns:** Each module independent
- **Reusability:** Apps can be used in other projects
- **Maintainability:** Easy to understand and modify
- **Scalability:** Can develop each app separately

---

## 13. Viva Preparation Points

### Must Know Concepts
1. **MVT Architecture:** Model-View-Template pattern in Django
2. **ORM:** Object-Relational Mapping for database operations
3. **Django Apps:** Modular structure with reusable apps
4. **URL Routing:** How URL patterns map to views
5. **Forms & Validation:** Django form handling
6. **Authentication:** Django's built-in auth system
7. **Admin Interface:** Django's automatic admin panel
8. **Migrations:** Database schema version control

### Be Ready to Explain
1. How QR codes are generated and used
2. How vendor booking creates expenses automatically
3. How budget prediction works
4. How data isolation between users is achieved
5. Why certain technologies were chosen
6. The relationship between different models

### Technical Questions to Anticipate

**Django Questions:**
- Difference between FBV and CBV (Function-Based vs Class-Based Views)
- How Django's authentication system works
- Purpose of migrations in Django
- How static and media files are handled
- Security measures in Django (CSRF, XSS protection)

**Database Questions:**
- What is ORM and its advantages
- How ForeignKey relationships work
- Difference between SQLite and other databases

**Project Questions:**
- Why Django was chosen over other frameworks
- How you implemented the QR code feature
- How the auto budget calculation works
- How vendor booking triggers expense creation

### Architecture Questions
- What design pattern does Django follow? (MVT)
- How do the different apps communicate?
- How is user data kept private?
- What is the flow when booking a vendor?

### Implementation Details
- How is the predicted budget calculated? (`guest_count × 800`)
- What data is stored in QR codes? (`guest_id:X, event_id:Y`)
- How are expenses auto-created? (In vendor booking view)
- What happens when a guest is added? (QR code generated automatically)

---

## License

This project is created for educational purposes.

---

## Author

Built with Django | Bootstrap | Python
