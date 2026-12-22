# API-Based User Information Manager

A Python project that retrieves user information from a REST API, searches users by ID, and stores user data locally in JSON format.

## Features

- Fetch all users from a REST API.
- Search for individual users using their ID.
- Display user details, including name, email, phone, website, and city.
- Save user information to a JSON file.
- Read previously saved user information from a JSON file.
- Handle API errors and invalid user input through exception handling.

## Technologies Used

- Python
- Requests library
- REST API
- JSON
- File Handling
- Exception Handling

## API Used

JSONPlaceholder: https://jsonplaceholder.typicode.com/users

## Project Structure

```text
user_information_manager/
├── main.py
├── api.py
├── users.json
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Swayam2005/ai-engineering-lab.git
```

2. Navigate to the project directory:

```bash
cd user_information_manager
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

Execute the following command:

```bash
python main.py
```

## Menu Options

1. Fetch all users
2. Search user by ID
3. Save users to JSON
4. Read users from JSON
5. Exit

## Learning Outcomes

Through this project, I practiced:

- Consuming REST APIs using Python.
- Working with HTTP GET requests.
- Handling HTTP errors and exceptions.
- Converting JSON data into Python objects.
- Reading and writing JSON files.
- Organizing Python code into separate modules.
- Building an interactive command-line application.

## Author

Swayam Prajapati