# Moving Company Booking System

A Django-based booking and reservation prototype for a moving company in Los Angeles. It combines a public-facing website, customer reservation workflows, rule-based price estimation, and administrative booking management.

**Project type:** Academic software engineering project / demonstration environment.

## Features

| Customer features | Administration features |
| --- | --- |
| Account registration, login and logout | Manage moving services and availability slots |
| Select a moving service and time slot | View, search and filter bookings |
| Enter pickup and drop-off addresses and moving details | Manage booking records, payment records and notification logs |
| Receive an estimated price and booking confirmation | Export all or selected bookings to CSV |
| View booking history and details, cancel eligible bookings | Staff-restricted CSV export |

Public pages include Home, Services, Service Areas, Crew and Contact.

Payments and email/SMS confirmations are simulated. No real payment gateway or external messaging provider is connected.

## Technology Stack

| Layer | Technology |
| --- | --- |
| Backend | Python, Django 6.0.5 |
| Frontend | Django Templates, HTML, Bootstrap 5.3.3 |
| Database | SQLite |
| Authentication | Django authentication with a custom user model |
| Documentation | Doxygen |

## Architecture

```mermaid
flowchart TD
    A[Customer browser] --> B[Django URL routing and views]
    B --> C[Authentication and booking forms]
    C --> D[Availability validation]
    D --> E[Price calculation]
    E --> F[Booking and simulated payment]
    F --> G[Notification logs]
    F --> H[(SQLite)]
    G --> H
    I[Staff / Django Admin] --> H
    I --> J[CSV export]
```

The booking application separates pricing, availability and notification logic into service modules.

## Booking Workflow

1. Register or sign in.
2. Select a service and a time slot.
3. Enter addresses, distance, home size, floor count and elevator availability.
4. Validate the selected slot against its active status and maximum capacity.
5. Calculate the estimated moving price.
6. Save a confirmed booking and create a simulated payment record.
7. Record simulated email and SMS confirmation notifications.
8. View or cancel the booking in the customer dashboard.

The availability check excludes cancelled bookings from the capacity count. It is a request-time check, not a concurrency-safe reservation lock.

## Pricing Algorithm

The price calculation uses decimal arithmetic and the following business rules:

```text
Distance fee = distance in km × 2.50
Floor fee = floor count × 25.00 (only if no elevator)
Subtotal = (base service price + distance fee + floor fee) × home size multiplier
Total = subtotal × 1.20 on Saturday or Sunday; otherwise subtotal
```

| Home size | Multiplier |
| --- | ---: |
| Studio | 1.00 |
| 1 Bedroom | 1.15 |
| 2 Bedroom | 1.30 |
| 3 Bedroom | 1.50 |
| 4+ Bedroom | 1.80 |
| Office | 2.00 |

The final amount is rounded to two decimal places.

Implementation: [pricing.py](booking/services/pricing.py) · [availability.py](booking/services/availability.py) · [notifications.py](booking/services/notifications.py)

## Data Model

- **User:** Custom Django user account.
- **MovingService:** Service details, base price and estimated duration.
- **AvailabilitySlot:** Date, time interval, capacity and active status.
- **Booking:** Customer, service, slot, addresses, moving details, price and status.
- **Payment:** One-to-one booking payment record with a test transaction identifier.
- **NotificationLog:** Email and SMS confirmation records associated with a booking.

## Project Structure

```text
moving-company-booking-system/
├── accounts/          # Registration and authentication
├── booking/           # Models, forms, views, admin and business logic
│   └── services/      # Pricing, availability and notification services
├── core/              # Core Django app
├── dashboard/         # Dashboard app scaffold
├── public_site/       # Public website pages
├── moving_company/    # Django settings and URL configuration
├── templates/         # HTML templates
├── docs/              # Generated technical documentation
├── Doxyfile
├── manage.py
└── requirements.txt
```

## Getting Started

### Prerequisites

- Python 3.12 or newer (compatible with Django 6.0)
- Git

### Installation

```bash
git clone https://github.com/Nebi-cftkldrn/moving-company-booking-system.git
cd moving-company-booking-system

python -m venv venv
```

Activate the virtual environment:

```powershell
# Windows PowerShell
.\venv\Scripts\Activate.ps1
```

```bash
# macOS / Linux
source venv/bin/activate
```

Install dependencies, initialize the database and create an administrator:

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Sign in to the [admin interface](http://127.0.0.1:8000/admin/) and create at least one moving service and one active availability slot with sufficient capacity before testing the booking workflow.

## Main Routes

| Route | Purpose |
| --- | --- |
| `/` | Public homepage |
| `/accounts/register/` | Customer registration |
| `/accounts/login/` | Login |
| `/booking/create/` | Create a booking |
| `/booking/dashboard/` | Customer booking history |
| `/booking/<id>/` | Booking details |
| `/booking/export/csv/` | Staff-only CSV export |
| `/admin/` | Django administration |

## Documentation and Testing

- [Generated Doxygen documentation](docs/html/index.html)
- [Doxygen configuration](Doxyfile)

Suggested local smoke test: create a service and slot, register a customer, create a reservation, inspect its price and simulated payment/notification records, cancel it, and verify the staff CSV export.

The booking test module currently contains a scaffold rather than a substantive automated test suite. No automated test coverage or performance benchmark is claimed here.

## Current Limitations and Roadmap

- Replace simulated payments and notifications with external integrations if required.
- Move the development secret key to environment configuration, disable debug mode and restrict allowed hosts before deployment.
- Make booking capacity validation atomic to prevent concurrent overbooking.
- Require POST and CSRF protection for booking cancellation.
- Add automated tests for pricing, availability, access control and booking workflows.
- Review static asset configuration and production deployment settings.
- Add verified application screenshots and a demo.

This repository is intended for learning and demonstration, not production use.
