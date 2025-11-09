# API Tester - REST API Testing Desktop Application

A modern Python desktop application for testing REST APIs with a clean, user-friendly GUI interface. Similar to Postman, this tool allows you to send HTTP requests (GET, POST, PUT, DELETE, PATCH) and view responses in a formatted way.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Mac%20%7C%20Linux-lightgrey)

## Features

### Core Features
- **HTTP Methods Support**: GET, POST, PUT, DELETE, PATCH
- **Request Configuration**: 
  - URL input
  - Custom headers (JSON format)
  - Request body (JSON/text)
- **Response Display**:
  - Status code with color coding
  - Response headers
  - Formatted response body (JSON pretty-print)
  - Request timing
- **History Management**:
  - Save request/response history locally (JSON)
  - Load previous requests
  - View history in a separate window
- **Export Functionality**:
  - Export response as JSON
  - Export response as TXT
  - Copy response to clipboard
- **User-Friendly UI**:
  - Clean Tkinter interface
  - Modern design with color scheme
  - Scrollable text areas
  - Clear button for quick reset

## Screenshots

The application features a modern, intuitive interface with:
- Blue header bar
- White content containers
- Colorful buttons with hover effects
- Color-coded status indicators (green for success, orange for redirects, red for errors)

## Installation

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone the repository**:
   ```bash
   git clone https://github.com/gg-2004/api_tester.git
   cd api_tester
   ```

2. **Install required dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python main.py
   ```
   
   Or on Windows, simply double-click `run.bat`

## Usage

### Basic Usage

1. **Enter API URL**: Type or paste the API endpoint URL
   - Example: `https://jsonplaceholder.typicode.com/posts/1`

2. **Select HTTP Method**: Choose from GET, POST, PUT, DELETE, or PATCH

3. **Add Headers (Optional)**: Enter headers in JSON format
   ```json
   {
     "Content-Type": "application/json",
     "Authorization": "Bearer your-token"
   }
   ```

4. **Add Body (Optional)**: For POST, PUT, PATCH requests, enter the request body
   ```json
   {
     "title": "Test Post",
     "body": "This is a test",
     "userId": 1
   }
   ```

5. **Send Request**: Click the "Send Request" button

6. **View Response**: 
   - Status code (color-coded: green for success, orange for redirects, red for errors)
   - Response time
   - Response headers
   - Response body (automatically formatted if JSON)

### Advanced Features

#### History Management
- Click "History" to view all previous requests
- Select an entry and click "Load Selected" to populate the form with that request
- History is automatically saved after each request

#### Export Response
- **Export JSON**: Save the response as a formatted JSON file
- **Export TXT**: Save the response as a plain text file
- **Copy Response**: Copy the response body to clipboard

#### Clear Fields
- Click "Clear" to reset all input fields and response display

## Project Structure

```
api_tester/
├── __init__.py
├── main.py                 # Application entry point
├── ui/
│   ├── __init__.py
│   └── main_window.py      # Main GUI window
├── data/
│   └── history.json        # Request history (auto-created)
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── run.bat                # Windows run script
```

## Technologies Used

- **Python 3.10+**: Core programming language
- **Tkinter**: GUI framework (built-in)
- **requests**: HTTP library for API calls
- **json**: JSON parsing and formatting (built-in)

## Example API Endpoints for Testing

### GET Request
- `https://jsonplaceholder.typicode.com/posts/1`
- `https://api.github.com/users/octocat`

### POST Request
- URL: `https://jsonplaceholder.typicode.com/posts`
- Body:
  ```json
  {
    "title": "Test Post",
    "body": "This is a test",
    "userId": 1
  }
  ```

### PUT Request
- URL: `https://jsonplaceholder.typicode.com/posts/1`
- Body:
  ```json
  {
    "id": 1,
    "title": "Updated Post",
    "body": "This is updated",
    "userId": 1
  }
  ```

## Packaging as Executable

To create a standalone executable using PyInstaller:

1. **Install PyInstaller**:
   ```bash
   pip install pyinstaller
   ```

2. **Create executable**:
   ```bash
   pyinstaller --onefile --windowed --name "API_Tester" main.py
   ```

3. **Find the executable** in the `dist` folder

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Future Enhancements

- [ ] Dark/Light theme toggle
- [ ] SQLite database for history (instead of JSON)
- [ ] Tabbed interface for multiple requests
- [ ] Request collections/saved requests
- [ ] Environment variables support
- [ ] Authentication helpers (OAuth, Basic Auth)
- [ ] Response validation
- [ ] Graph visualization for response times

## Troubleshooting

### Common Issues

1. **ModuleNotFoundError**: Make sure all dependencies are installed
   ```bash
   pip install -r requirements.txt
   ```

2. **History not saving**: Check if the `data` directory has write permissions

3. **Request timeout**: Increase timeout value in `main_window.py` (currently 30 seconds)

4. **Tkinter not found**: 
   - Windows: Usually included with Python
   - Linux: `sudo apt-get install python3-tk`
   - Mac: Usually included with Python

## License

This project is open source and available for educational purposes.

## Author

Created as a learning project for Python GUI development and API testing.

## Acknowledgments

- Built with Python and Tkinter
- Inspired by Postman and similar API testing tools
- Uses the `requests` library for HTTP requests

---

**Happy API Testing!**

For more information, visit the [GitHub repository](https://github.com/gg-2004/api_tester).
