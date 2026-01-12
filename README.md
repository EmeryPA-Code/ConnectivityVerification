# Connectivity Checker

A simple Python application to check the connectivity status of websites using a graphical user interface (GUI).

## Description

This project provides a straightforward way to verify if a website is up and running. Built with Python's standard libraries `tkinter` for the GUI and `urllib` for network requests, it allows users to input a URL and receive immediate feedback on its connectivity status (specifically, checking for an HTTP 200 OK response).

## Features

- **User-friendly Interface**: Simple GUI with an input field and a button.
- **Instant Feedback**: Pop-up messages indicate whether the URL is valid/reachable or not.
- **Lightweight**: Uses only Python standard libraries, requiring no external dependencies.

## Prerequisites

- Python 3.x installed on your system.
- `tkinter` module (usually included with standard Python installations).

## How to Run

1.  Clone this repository or download the `ComprobadorConectividad.py` file.
2.  Open your terminal or command prompt.
3.  Navigate to the project directory.
4.  Run the script:

    ```bash
    python ComprobadorConectividad.py
    ```

## Usage

1.  Launch the application.
2.  Enter the full URL you want to test (e.g., `https://www.google.com`) in the text field.
3.  Click the **"Comprobar"** (Check) button.
4.  A message box will appear displaying the result:
    - **Valid**: The website is reachable (HTTP 200).
    - **Invalid**: The URL is incorrect or the site is unreachable.

## License

This project is open-source and free to use.
