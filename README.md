# Military Unit Personnel Management System

## Project Description

Comprehensive personnel management system for military units with staff roster management, position assignment capabilities, personal records management, and weapons tracking.

## Key Features

### Staff Roster Management
- Create and edit unit staff rosters
- Display vacant and filled positions
- Assign personnel to positions
- Track assignment history

### Personnel Records
- Complete information about personnel
- Leave tracking and management
- Storage of appointment and discharge order copies
- Family member information management
- Awards and distinctions registry

### Document Management
- Storage of passport copies
- Military ID records
- Combat participant certificates
- Scanned document management

### Weapons Tracking
- Personal weapon assignment to service members
- Track weapon accountability
- History of weapon issuance and return

## Technology Stack

**Backend:**
- Python 3.x
- SQLite - database for information storage
- SQLAlchemy ORM - for database operations

**Frontend:**
- Python UI framework (PyQt/Tkinter)
- Graphical user interface

## Project Structure

```
staff/
├── main.py                 # Main application file
├── models.py              # Database models (ORM)
├── connections.py         # Database connection configuration
├── views.py               # Interface views
├── person.py              # Personnel module
├── staff.py               # Staff roster module
├── family.py              # Family members module
├── orders.py              # Orders processing module
├── person_to_staff.py     # Position assignment module
├── staff.db               # SQLite database
└── ui_files/              # User interface files
```

## Data Models

The project includes the following main models:

- **Person** - service member information
- **Staff** - unit staff roster
- **Family** - service members' family information
- **Orders** - appointment/discharge orders
- **PersonToStaff** - person-to-position relationships
- **Weapons** - assigned weapons tracking
- **Documents** - document storage

## Installation and Setup

### Requirements
- Python 3.8 or higher
- pip (Python package manager)
- virtualenv (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/PopovMarko/staff.git
cd staff
```

### Step 2: Create Virtual Environment

**For Linux/MacOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**For Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python main.py
```

### Deactivate Virtual Environment

After finishing work:
```bash
deactivate
```

## Functional Capabilities

### 1. Personnel Management
- Add new service members
- Edit personal information
- View service history
- Delete records

### 2. Staff Roster
- Create unit structure
- Define positions and their characteristics
- Display staffing levels
- Search for vacancies

### 3. Document Management
- Upload scanned document copies
- View documents
- Monitor document expiration dates
- Archive documents

### 4. Leave Management
- Leave planning
- Track used leave days
- Monitor remaining leave balance
- Leave history

### 5. Weapons
- Personal weapons registry
- Weapon assignment to personnel
- Track weapon transfers
- Ammunition tracking

## Security

- Local data storage
- Database backup capabilities
- Access control (planned)
- Sensitive data encryption (planned)

## Development

The project is developed using:
- Object-Oriented Programming (OOP)
- MVC (Model-View-Controller) pattern
- SQLite relational database
- SQLAlchemy ORM for database abstraction

## Future Improvements

- [ ] Export reports to PDF/Excel
- [ ] Role-based access control system
- [ ] Web interface
- [ ] Electronic document management integration
- [ ] Automatic document expiration reminders
- [ ] Unit statistics and analytics
- [ ] Notification system

## Author

Popov Marko Vyacheslavovych

## License

Private project for official use

---

**Note:** This project is developed for military record-keeping purposes and contains confidential information. Usage is restricted.
