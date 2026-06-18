# User Profile Card Generator

## Overview

User Profile Card Generator is a simple full-stack web application built using Flask, HTML, CSS, and Jinja2.

Users can enter their name, bio, and profile image URL through a web form. The application processes the data on the Flask backend and dynamically generates a profile card.

---

## Features

* Enter Name
* Enter Bio
* Enter Profile Image URL
* Generate Dynamic Profile Card
* Default Avatar Support
* Responsive and Clean User Interface
* Flask Backend with POST Request Handling

---

## Technologies Used

* Python
* Flask
* HTML5
* CSS3
* Jinja2
* Git
* GitHub

---

## Project Structure

```text
user-profile-card
│
├── app.py
├── README.md
│
├── templates
│   └── index.html
│
└── static
    └── style.css
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/shhmaheshh/user-profile-card.git
```

### 2. Navigate to Project Directory

```bash
cd user-profile-card
```

### 3. Install Flask

```bash
pip install flask
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Browser

```text
http://127.0.0.1:5000
```

---

## Application Flow

1. User enters Name, Bio, and Image URL.
2. Form sends a POST request to Flask backend.
3. Flask receives and processes the data.
4. Data is passed to the HTML template.
5. Jinja2 dynamically generates the profile card.
6. User sees the generated profile card on the webpage.

---

## Learning Outcomes

This project demonstrates:

* Frontend and Backend Integration
* Flask Routing
* GET and POST Requests
* Form Handling
* Dynamic Template Rendering
* Static File Management
* Version Control with Git and GitHub

---

## Author

Mahesh Ganji
