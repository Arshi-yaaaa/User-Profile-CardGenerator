# 👤 User Profile Card Generator

### A Python Flask-Based Web Application

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask)
![HTML5](https://img.shields.io/badge/HTML5-Frontend-orange?logo=html5)
![CSS3](https://img.shields.io/badge/CSS3-Styling-blue?logo=css3)
![Status](https://img.shields.io/badge/Project-Completed-success)

---

## 📌 1. Project Overview

The **User Profile Card Generator** is a web-based application developed using Python Flask, HTML, and CSS. It allows users to create personalized profile cards by entering their personal details, including their full name, short biography, and profile image URL.

The application uses a Flask backend to process the submitted information through HTTP POST requests. The processed information is then displayed on the frontend as a visually appealing profile card.

This project demonstrates the integration of frontend and backend technologies, form handling, user input processing, and dynamic content rendering.

## 🎯 2. Project Objective

The main objective of this project is to develop a simple and interactive web application that generates personalized user profile cards.

The project focuses on:

- Understanding Flask web application development.
- Creating HTML forms for user input.
- Handling HTTP POST requests.
- Processing form data using Python.
- Passing information between frontend and backend.
- Dynamically displaying user information.
- Integrating external image URLs.
- Designing an attractive and responsive user interface.

## ✨ 3. Key Features

### 1. User Information Input
Users can enter their:
- Full Name
- Short Biography
- Profile Image URL

### 2. Dynamic Profile Card Generation
The application automatically generates a profile card using the submitted information.

### 3. Profile Image Integration
Users can provide an image URL to display their profile picture inside the generated card.

### 4. Backend Processing
Python Flask handles user-submitted information using POST requests.

### 5. Input Validation
The application checks whether all required fields are completed and validates the image URL format.

### 6. Attractive User Interface
The application includes a clean layout, modern typography, rounded cards, and a visually appealing background.

### 7. Responsive Design
The CSS layout adjusts to different screen sizes, including desktop and mobile devices.

### 8. Error Handling
The application displays an error message when required information is missing or an invalid image URL is entered.

## 🛠️ 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| HTML5 | Structure of the webpage |
| CSS3 | Styling and layout |
| Jinja2 | Dynamic HTML rendering |
| HTTP POST | Sending form data |
| VS Code | Development environment |
| GitHub | Source code management |

## 📂 5. Project Folder Structure

```text
User-Profile-Card-Generator/
│
├── app.py
│
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

### File Description

**app.py**
- Contains the Flask application.
- Defines the main application route.
- Accepts user input through POST requests.
- Processes the submitted name, biography, and image URL.
- Passes the processed data to the HTML template.

**requirements.txt**
- Contains the required Python dependencies.
- Specifies Flask as the main application dependency.

**templates/index.html**
- Contains the frontend structure.
- Provides input fields for user information.
- Displays the generated profile card.
- Uses Jinja2 template expressions to display dynamic data.

**static/style.css**
- Contains the application's styling.
- Defines colors, spacing, typography, and card layouts.
- Provides responsive styling for smaller screens.

## ⚙️ 6. System Requirements

The following software and tools are required:

- Python 3.x
- Visual Studio Code
- Flask framework
- Modern web browser (Google Chrome recommended)
- Internet connection for externally hosted profile images

## 🚀 7. Installation and Setup

Follow these steps to run the project locally.

### Step 1: Download the Project

Download or clone the repository to your local computer.

```bash
git clone https://github.com/Arshi-yaaaa/User-Profile-CardGenerator.git
```

### Step 2: Open the Project Folder

```bash
cd User-Profile-CardGenerator
```

Open the folder using Visual Studio Code.

### Step 3: Install Dependencies

Run the following command in the terminal:

```bash
py -m pip install -r requirements.txt
```

### Step 4: Run the Application

Execute the Flask application:

```bash
py app.py
```

### Step 5: Open the Application

Open your browser and navigate to:

```text
http://127.0.0.1:5000
```

The User Profile Card Generator will now be available locally.

## 🔄 8. Application Workflow

The application follows a simple frontend-backend workflow.

1. The user opens the web application.
2. The frontend displays a form containing three input fields.
3. The user enters their name, biography, and image URL.
4. The user clicks the Generate Profile Card button.
5. The browser sends the information to the Flask backend through an HTTP POST request.
6. Flask retrieves and processes the submitted information.
7. The backend validates the required fields and image URL format.
8. The processed information is passed to the HTML template.
9. Jinja2 dynamically renders the profile card.
10. The generated profile card is displayed on the webpage.

## 🧠 9. Backend Implementation

The backend is developed using Python Flask.

The application uses the following important concepts:

**Flask Application**
- Initializes the web application.
- Defines routes for handling browser requests.

**Routing**
- The `/` route is used to display the application.
- Supports both GET and POST methods.

**Request Handling**
- Uses `request.method` to identify the request type.
- Uses `request.form.get()` to retrieve submitted form information.

**Data Validation**
- Checks whether the required fields are empty.
- Uses URL parsing to check for valid HTTP or HTTPS image URLs.

**Template Rendering**
- Uses `render_template()` to connect Python backend data with the HTML frontend.
- Passes profile information to the template for dynamic display.

## 🎨 10. Frontend Implementation

The frontend is developed using HTML5 and CSS3.

### HTML Components
- Input fields for the user's full name.
- Text area for the biography.
- Input field for the profile image URL.
- Submit button to generate the profile card.
- Dynamic section to display the generated card.

### CSS Components
- Gradient background.
- White container cards.
- Rounded corners and shadows.
- Circular profile image.
- Styled form elements.
- Responsive grid layout.
- Hover effects for the submit button.

## 🧪 11. Testing and Verification

The application was tested to verify its main functionalities.

| Test Case | Expected Result |
|---|---|
| Enter valid user details | Profile card generated |
| Enter a valid image URL | Profile image displayed |
| Submit empty fields | Validation error displayed |
| Enter an invalid image URL format | Validation error displayed |
| Submit different names and bios | Updated profile card displayed |
| Open application in browser | Application loads successfully |

## 📸 12. Application Output

The application successfully generates a personalized profile card containing:

- User's profile picture.
- Full name.
- Short biography.

The generated card is displayed alongside the input form, allowing users to view the result immediately after submitting their information.

## 🔐 13. Error Handling and Validation

Basic validation is implemented to improve application reliability.

- Empty form fields are not accepted.
- Image URLs must contain a valid HTTP or HTTPS scheme and network location.
- If the supplied image cannot load, a placeholder image is displayed.
- Error messages are displayed when invalid information is submitted.

**Note:** URL format validation does not guarantee that the linked resource is an actual image. The browser handles image loading.

## 📚 14. Learning Outcomes

Through this project, I gained practical experience in:

- Developing web applications using Python Flask.
- Understanding frontend and backend integration.
- Handling HTTP GET and POST requests.
- Retrieving and processing HTML form data.
- Working with Jinja2 templates.
- Dynamically displaying information on webpages.
- Integrating external image URLs.
- Designing responsive user interfaces using CSS.
- Validating user inputs.
- Organizing project files and managing source code using GitHub.

## 🔮 15. Future Enhancements

The application can be further improved by introducing:

- Downloadable profile cards.
- Multiple profile card themes.
- Image uploading directly from the device.
- Profile editing functionality.
- Database integration for storing user profiles.
- Social media sharing options.
- User authentication and registration.
- More advanced input validation.

## 🏁 16. Conclusion

The User Profile Card Generator project successfully demonstrates how frontend and backend technologies can work together to create a functional web application.

By combining Python Flask, HTML, CSS, and Jinja2, the application accepts user information, processes the submitted data, and dynamically generates a personalized profile card.

This project helped me strengthen my understanding of Python-based web development, form handling, backend processing, and frontend design.

## 👩‍💻 17. Developer Information

**Developed by:** Arshiya Thaslim K

**Domain:** Full Stack Development

**Project:** User Profile Card Generator

**Internship Organization:** VirtualWorks

**Project Number:** Task 2

**GitHub Repository:**  
https://github.com/Arshi-yaaaa/User-Profile-CardGenerator

---
