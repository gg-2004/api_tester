# API Tester - REST API Testing Desktop Application

A Python desktop application for testing REST APIs with a clean, user-friendly GUI interface. Similar to Postman, this tool allows you to send HTTP requests (GET, POST, PUT, DELETE, PATCH) and view responses in a formatted way.

## Features

### Core Features
- ✅ **HTTP Methods Support**: GET, POST, PUT, DELETE, PATCH
- ✅ **Request Configuration**: 
  - URL input
  - Custom headers (JSON format)
  - Request body (JSON/text)
- ✅ **Response Display**:
  - Status code with color coding
  - Response headers
  - Formatted response body (JSON pretty-print)
  - Request timing
- ✅ **History Management**:
  - Save request/response history locally (JSON)
  - Load previous requests
  - View history in a separate window
- ✅ **Export Functionality**:
  - Export response as JSON
  - Export response as TXT
  - Copy response to clipboard
- ✅ **User-Friendly UI**:
  - Clean Tkinter interface
  - Scrollable text areas
  - Clear button for quick reset

## Installation

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)

### Setup Steps

1. **Install required dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application**:
   ```bash
   python main.py
   ```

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
- Click "Load History" to view all previous requests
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
└── README.md              # This file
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

## License

This project is open source and available for educational purposes.

