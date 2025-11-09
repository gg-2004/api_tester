# How to Run the API Tester Application

## ✅ Quick Start (3 Steps)

### Step 1: Open the Project Folder
- Go to your Desktop
- Open the `api_tester` folder

### Step 2: Install Dependencies (One-time setup)
Open PowerShell or Command Prompt in the `api_tester` folder and run:
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
python main.py
```

---

## 🚀 Alternative Methods to Run

### Method 1: Double-click run.bat
- Simply double-click the `run.bat` file in the `api_tester` folder
- It will automatically install dependencies and run the app

### Method 2: Using PowerShell
1. Right-click in the `api_tester` folder
2. Select "Open in Terminal" or "Open PowerShell window here"
3. Type: `python main.py`
4. Press Enter

### Method 3: Using Command Prompt
1. Press `Win + R`
2. Type `cmd` and press Enter
3. Navigate to the folder:
   ```bash
   cd Desktop\api_tester
   ```
4. Run:
   ```bash
   python main.py
   ```

---

## 📋 Prerequisites

- **Python 3.10 or higher** (You have Python 3.13.7 ✅)
- **pip** (Python package manager - comes with Python)

---

## 🎯 First Test

When the application opens:

1. **You'll see a pre-filled URL**: `https://jsonplaceholder.typicode.com/posts/1`
2. **Click "Send Request"** button
3. **View the response** in the Response section below

---

## 🐛 Troubleshooting

### Problem: "python is not recognized"
**Solution**: 
- Make sure Python is installed
- Add Python to your system PATH
- Or use `py` instead of `python`:
  ```bash
  py main.py
  ```

### Problem: "ModuleNotFoundError: No module named 'requests'"
**Solution**:
```bash
pip install -r requirements.txt
```

### Problem: "Tkinter not found"
**Solution**:
- Tkinter comes with Python by default
- If missing, install it:
  - Windows: Usually included
  - Linux: `sudo apt-get install python3-tk`
  - Mac: Usually included

### Problem: Application window doesn't appear
**Solution**:
- Check if it's minimized in the taskbar
- Make sure no error messages appeared in the terminal
- Try running again with: `python main.py`

---

## 📱 Using the Application

### Basic Usage:
1. **Enter URL**: Type or paste an API endpoint
2. **Select Method**: Choose GET, POST, PUT, DELETE, or PATCH
3. **Add Headers** (optional): JSON format
   ```json
   {
     "Content-Type": "application/json"
   }
   ```
4. **Add Body** (optional): For POST/PUT requests
   ```json
   {
     "title": "Test",
     "body": "Content"
   }
   ```
5. **Click "Send Request"**
6. **View Response**: Status, headers, and body appear below

### Features:
- ✅ **History**: Click "Load History" to see previous requests
- ✅ **Export**: Save responses as JSON or TXT files
- ✅ **Copy**: Copy response to clipboard
- ✅ **Clear**: Reset all fields

---

## 🎓 Example API Tests

### Test 1: GET Request
- URL: `https://jsonplaceholder.typicode.com/posts/1`
- Method: GET
- Click "Send Request"

### Test 2: POST Request
- URL: `https://jsonplaceholder.typicode.com/posts`
- Method: POST
- Headers: `{"Content-Type": "application/json"}`
- Body:
  ```json
  {
    "title": "My Post",
    "body": "This is a test post",
    "userId": 1
  }
  ```
- Click "Send Request"

---

## 💡 Tips

- The application saves your request history automatically
- History is stored in `data/history.json`
- You can export responses for later use
- Response time is shown for each request
- Status codes are color-coded (green = success, red = error)

---

## 📞 Need Help?

If you encounter any issues:
1. Check the error message in the terminal
2. Make sure all dependencies are installed
3. Verify Python version is 3.10 or higher
4. Check that you're in the correct directory

---

**Happy API Testing! 🚀**

