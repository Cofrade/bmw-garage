# BMW Garage

#### Video Demo: https://youtu.be/DrwpKDSxlGg

#### Description:

BMW Garage is a personal web application created for BMW enthusiasts who want to manage and track their dream car collection. The idea came from my passion for BMW cars and my desire to build something meaningful with everything I learned during CS50x 2026. I wanted to create a project that combined my two great passions: programming and BMW cars. Throughout the CS50x course I learned Python, Flask, SQL, JavaScript, HTML and CSS, and I wanted to put all of that knowledge together into a single project that I would actually use and enjoy.

The application allows users to securely register their own account with a username and password. Passwords are never stored in plain text, they are always hashed using Werkzeug's security functions before being saved to the database. Once logged in, users can add BMWs to their personal garage with details such as model, year, color, horsepower, image URL and a personal description of the car. They can view all their cars in an elegant dark-themed gallery inspired by BMW's own design language. They can also check detailed garage statistics such as the most powerful car, the newest, the oldest and the average horsepower of the entire collection. Users can view the full details of each car individually on its own page, and they can delete cars they no longer want in their collection.

## Technologies Used

The project was built using Python and Flask for the backend, which handles all the routes, forms and application logic. Flask is a lightweight web framework that made it easy to build the routes and connect the frontend with the database. The database was built with SQLite using the CS50 SQL library, which provides a simple and clean interface for executing SQL queries in Python. For the frontend I used HTML, custom CSS and Bootstrap 5 to make the interface fully responsive and mobile friendly. Dynamic templates were built with Jinja2, which allowed me to pass data from Python directly into the HTML pages. Passwords are stored securely using Werkzeug password hashing, which is the industry standard for Flask applications.

## Design Decisions

I chose a dark theme inspired by BMW's Night Drive aesthetic, using their signature blue color as the accent throughout the application. I wanted the interface to feel premium and clean, different from a typical student project. Every detail of the CSS was designed to convey the same feeling as BMW's official website. I used the Inter font from Google Fonts because it has a modern and clean look that matches the BMW brand identity. I also used subtle hover animations on the cards so that the interface feels alive and responsive to user interaction.

The navigation bar is minimal and clean with uppercase letters and letter spacing, which gives it a luxury brand feel. The buttons are styled with thin borders and transparent backgrounds, following a minimalist design philosophy. I spent a lot of time getting the color palette right, using BMW's exact blue color code to make everything feel authentic.

## Database Structure

The database has two main tables. The users table stores the user ID, username and hashed password for each registered user. The cars table stores the car ID, user ID as a foreign key, model name, year, color, horsepower, image URL and description for each BMW. The foreign key relationship between the two tables ensures that each user can only see and manage their own garage privately and securely. No user can access or modify another user's cars.

## Features

The statistics page was the most interesting part to develop, as it requires SQL queries with aggregation functions and Python logic to calculate the maximum, minimum and average values of the collection. I used Python's built-in max and min functions with lambda expressions to find the most and least powerful cars, and the newest and oldest cars in the collection.

The add car form includes validation to ensure that all required fields are filled in before the data is saved to the database. If any required field is missing, the user sees an error message and is asked to fill in the missing information. The image URL field is optional, and if no image is provided, the gallery shows a placeholder icon instead.

## How to Run

1. Navigate to the bmw-garage folder
2. Run flask run
3. Open the URL in your browser
4. Register with a username and password
5. Start adding your favorite BMWs to the garage
6. Use the Stats page to see insights about your collection
