# Courier Management System

A simple web-based courier management application built with Flask that allows users to manage courier deliveries, track packages, and generate bills.

## Features

- **Add New Couriers**: Register new courier shipments with sender/receiver details
- **View All Couriers**: Browse and search through all registered couriers
- **Generate Bills**: Create and view billing information for courier services
- **Responsive Design**: Clean and mobile-friendly interface

## Tech Stack

- **Backend**: Python Flask
- **Frontend**: HTML, CSS, JavaScript
- **Database**: SQLite (file-based)
- **Styling**: Custom CSS with responsive design

## Project Structure

```
courier_app_updated/
├── app.py                 # Main Flask application
├── static/
│   └── style.css         # CSS styles for all pages
├── templates/
│   ├── home.html         # Landing page
│   ├── add_courier.html  # Form to add new couriers
│   ├── view_couriers.html # List all couriers
│   └── bill.html         # Billing page
└── README.md            # This file
```

## Installation & Setup

1. **Clone or download the project files**

2. **Install dependencies**:
   ```bash
   pip install flask
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Access the application**:
   Open your browser and navigate to `http://localhost:5000`

## Usage

1. **Home Page**: Start here to navigate to different sections
2. **Add Courier**: Fill in the form to register a new courier shipment
3. **View Couriers**: See all registered couriers with their details
4. **Generate Bill**: Create bills for courier services

## Pages Overview

- **Home** (`/`): Welcome page with navigation links
- **Add Courier** (`/add`): Form to register new courier shipments
- **View Couriers** (`/view`): Table displaying all courier records
- **Bill** (`/bill`): Generate and view billing information

## Development

To modify or extend this application:

1. **Backend changes**: Edit `app.py` to add new routes or modify existing functionality
2. **Styling changes**: Modify `static/style.css` for visual updates
3. **Template changes**: Edit HTML files in the `templates/` directory

## Requirements

- Python 3.6+
- Flask 2.0+
- Modern web browser

## License

This project is open source and available under the MIT License.
