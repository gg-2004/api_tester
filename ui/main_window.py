"""
Main Window UI for API Tester Application
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import requests
import json
import time
from datetime import datetime
import os
from pathlib import Path


class APITesterApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("API Tester - REST API Testing Tool")
        self.root.geometry("1100x850")
        self.root.minsize(900, 700)
        
        # Color scheme
        self.colors = {
            'bg_primary': '#F5F7FA',
            'bg_secondary': '#FFFFFF',
            'bg_header': '#4A90E2',
            'bg_success': '#52C41A',
            'bg_warning': '#FAAD14',
            'bg_error': '#FF4D4F',
            'text_primary': '#2C3E50',
            'text_secondary': '#7F8C8D',
            'border': '#E1E8ED',
            'accent': '#1890FF',
            'hover': '#40A9FF'
        }
        
        # Configure root background
        self.root.configure(bg=self.colors['bg_primary'])
        
        # Data directory (create in api_tester/data/)
        self.data_dir = Path(__file__).parent.parent / "data"
        self.data_dir.mkdir(exist_ok=True)
        self.history_file = self.data_dir / "history.json"
        
        # Initialize history
        self.history = self.load_history()
        
        # Setup styles
        self.setup_styles()
        
        # Setup UI
        self.setup_ui()
        
    def setup_styles(self):
        """Configure modern styles for ttk widgets"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure styles
        style.configure('Title.TLabel', 
                       font=('Segoe UI', 16, 'bold'),
                       background=self.colors['bg_primary'],
                       foreground=self.colors['text_primary'])
        
        style.configure('Heading.TLabel',
                       font=('Segoe UI', 10, 'bold'),
                       foreground=self.colors['text_primary'])
        
        style.configure('Custom.TLabelFrame',
                       background=self.colors['bg_primary'],
                        relief='flat',
                        borderwidth=2)
        
        style.configure('Custom.TLabelFrame.Label',
                       font=('Segoe UI', 11, 'bold'),
                       foreground=self.colors['accent'],
                       background=self.colors['bg_primary'])
        
        style.configure('Primary.TButton',
                       font=('Segoe UI', 10, 'bold'),
                       padding=10,
                       background=self.colors['accent'],
                       foreground='white')
        
        style.map('Primary.TButton',
                 background=[('active', self.colors['hover']),
                           ('pressed', self.colors['accent'])])
        
        style.configure('Success.TButton',
                       font=('Segoe UI', 9),
                       padding=8,
                       background=self.colors['bg_success'],
                       foreground='white')
        
        style.configure('Default.TButton',
                       font=('Segoe UI', 9),
                       padding=8)
        
        # Configure Entry
        style.configure('Custom.TEntry',
                       fieldbackground='white',
                       borderwidth=2,
                       relief='solid',
                       padding=5)
        
    def setup_ui(self):
        """Create and configure the main UI components"""
        
        # Header frame
        header_frame = tk.Frame(self.root, bg=self.colors['bg_header'], height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, 
                              text="API Tester", 
                              font=('Segoe UI', 18, 'bold'),
                              bg=self.colors['bg_header'],
                              fg='white')
        title_label.pack(side=tk.LEFT, padx=20, pady=15)
        
        subtitle_label = tk.Label(header_frame,
                                 text="REST API Testing Tool",
                                 font=('Segoe UI', 10),
                                 bg=self.colors['bg_header'],
                                 fg='#E8F4FD')
        subtitle_label.pack(side=tk.LEFT, padx=(0, 20), pady=15)
        
        # Main container with padding
        main_frame = tk.Frame(self.root, bg=self.colors['bg_primary'], padx=15, pady=15)
        main_frame.pack(fill=tk.BOTH, expand=True)
        main_frame.columnconfigure(0, weight=1)
        
        # === REQUEST SECTION ===
        request_container = tk.Frame(main_frame, bg=self.colors['bg_secondary'], 
                                    relief='flat', bd=0, padx=15, pady=15)
        request_container.pack(fill=tk.BOTH, pady=(0, 15))
        request_container.columnconfigure(1, weight=1)
        
        # Request title
        request_title = tk.Label(request_container, 
                                text="Request Configuration",
                                font=('Segoe UI', 12, 'bold'),
                                bg=self.colors['bg_secondary'],
                                fg=self.colors['accent'],
                                anchor='w')
        request_title.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 15))
        
        # URL Input
        url_label = tk.Label(request_container, text="URL:", 
                           font=('Segoe UI', 10, 'bold'),
                           bg=self.colors['bg_secondary'],
                           fg=self.colors['text_primary'])
        url_label.grid(row=1, column=0, sticky=tk.W, pady=8, padx=(0, 10))
        
        url_frame = tk.Frame(request_container, bg='white', relief='solid', bd=1)
        url_frame.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=8, padx=(0, 0))
        url_frame.columnconfigure(0, weight=1)
        
        self.url_entry = tk.Entry(url_frame, font=('Segoe UI', 10), 
                                  relief='flat', bd=0, bg='white',
                                  highlightthickness=0)
        self.url_entry.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)
        self.url_entry.insert(0, "https://jsonplaceholder.typicode.com/posts/1")
        
        # HTTP Method
        method_label = tk.Label(request_container, text="Method:", 
                              font=('Segoe UI', 10, 'bold'),
                              bg=self.colors['bg_secondary'],
                              fg=self.colors['text_primary'])
        method_label.grid(row=2, column=0, sticky=tk.W, pady=8, padx=(0, 10))
        
        self.method_var = tk.StringVar(value="GET")
        method_frame = tk.Frame(request_container, bg='white', relief='solid', bd=1)
        method_frame.grid(row=2, column=1, sticky=tk.W, pady=8)
        
        method_combo = ttk.Combobox(method_frame, textvariable=self.method_var, 
                                   values=["GET", "POST", "PUT", "DELETE", "PATCH"], 
                                   state="readonly", width=18, font=('Segoe UI', 10))
        method_combo.pack(padx=10, pady=8, fill=tk.BOTH)
        method_combo.bind("<<ComboboxSelected>>", self.on_method_change)
        
        # Headers Input
        headers_label = tk.Label(request_container, text="Headers (JSON):", 
                               font=('Segoe UI', 10, 'bold'),
                               bg=self.colors['bg_secondary'],
                               fg=self.colors['text_primary'])
        headers_label.grid(row=3, column=0, sticky=(tk.W, tk.N), pady=(8, 0), padx=(0, 10))
        
        headers_frame = tk.Frame(request_container, bg='white', relief='solid', bd=1)
        headers_frame.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=8)
        headers_frame.columnconfigure(0, weight=1)
        headers_frame.rowconfigure(0, weight=1)
        
        self.headers_text = scrolledtext.ScrolledText(headers_frame, height=4, width=50,
                                                      font=('Consolas', 9),
                                                      bg='#FAFBFC', fg=self.colors['text_primary'],
                                                      relief='flat', bd=0,
                                                      wrap=tk.WORD)
        self.headers_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)
        self.headers_text.insert("1.0", '{\n  "Content-Type": "application/json"\n}')
        
        # Body Input
        body_label = tk.Label(request_container, text="Body (JSON/Text):", 
                            font=('Segoe UI', 10, 'bold'),
                            bg=self.colors['bg_secondary'],
                            fg=self.colors['text_primary'])
        body_label.grid(row=4, column=0, sticky=(tk.W, tk.N), pady=(8, 0), padx=(0, 10))
        
        body_frame = tk.Frame(request_container, bg='white', relief='solid', bd=1)
        body_frame.grid(row=4, column=1, sticky=(tk.W, tk.E), pady=8)
        body_frame.columnconfigure(0, weight=1)
        body_frame.rowconfigure(0, weight=1)
        
        self.body_text = scrolledtext.ScrolledText(body_frame, height=6, width=50,
                                                   font=('Consolas', 9),
                                                   bg='#FAFBFC', fg=self.colors['text_primary'],
                                                   relief='flat', bd=0,
                                                   wrap=tk.WORD)
        self.body_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)
        self.body_text.insert("1.0", '{\n  "title": "Test Post",\n  "body": "This is a test",\n  "userId": 1\n}')
        
        # Buttons Frame
        button_frame = tk.Frame(request_container, bg=self.colors['bg_secondary'])
        button_frame.grid(row=5, column=0, columnspan=2, pady=(15, 5))
        
        self.send_btn = tk.Button(button_frame, text="Send Request", 
                                 command=self.send_request,
                                 font=('Segoe UI', 10, 'bold'),
                                 bg=self.colors['accent'], fg='white',
                                 relief='flat', bd=0,
                                 cursor='hand2',
                                 activebackground=self.colors['hover'],
                                 activeforeground='white')
        self.send_btn.pack(side=tk.LEFT, padx=5, pady=5, ipadx=20, ipady=10)
        
        clear_btn = tk.Button(button_frame, text="Clear", 
                            command=self.clear_fields,
                            font=('Segoe UI', 9),
                            bg=self.colors['text_secondary'], fg='white',
                            relief='flat', bd=0,
                            cursor='hand2',
                            activebackground='#95A5A6',
                            activeforeground='white')
        clear_btn.pack(side=tk.LEFT, padx=5, pady=5, ipadx=15, ipady=8)
        
        history_btn = tk.Button(button_frame, text="History", 
                              command=self.show_history,
                              font=('Segoe UI', 9),
                              bg=self.colors['bg_warning'], fg='white',
                              relief='flat', bd=0,
                              cursor='hand2',
                              activebackground='#FFC53D',
                              activeforeground='white')
        history_btn.pack(side=tk.LEFT, padx=5, pady=5, ipadx=15, ipady=8)
        
        # === RESPONSE SECTION ===
        response_container = tk.Frame(main_frame, bg=self.colors['bg_secondary'],
                                     relief='flat', bd=0, padx=15, pady=15)
        response_container.pack(fill=tk.BOTH, expand=True)
        response_container.columnconfigure(0, weight=1)
        response_container.rowconfigure(3, weight=1)
        
        # Response title
        response_title = tk.Label(response_container,
                                 text="Response",
                                 font=('Segoe UI', 12, 'bold'),
                                 bg=self.colors['bg_secondary'],
                                 fg=self.colors['accent'],
                                 anchor='w')
        response_title.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        
        # Status and Time
        status_frame = tk.Frame(response_container, bg=self.colors['bg_secondary'])
        status_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        
        status_label = tk.Label(status_frame, text="Status:", 
                               font=('Segoe UI', 10, 'bold'),
                               bg=self.colors['bg_secondary'],
                               fg=self.colors['text_primary'])
        status_label.pack(side=tk.LEFT, padx=(0, 10))
        
        self.status_label = tk.Label(status_frame, text="Ready", 
                                    font=('Segoe UI', 10, 'bold'),
                                    bg=self.colors['bg_secondary'],
                                    fg=self.colors['text_secondary'],
                                    relief='flat')
        self.status_label.pack(side=tk.LEFT, padx=(0, 20), ipadx=15, ipady=5)
        
        time_label = tk.Label(status_frame, text="Time:", 
                            font=('Segoe UI', 10, 'bold'),
                            bg=self.colors['bg_secondary'],
                            fg=self.colors['text_primary'])
        time_label.pack(side=tk.LEFT, padx=(0, 10))
        
        self.time_label = tk.Label(status_frame, text="--", 
                                  font=('Segoe UI', 10),
                                  bg=self.colors['bg_secondary'],
                                  fg=self.colors['text_secondary'])
        self.time_label.pack(side=tk.LEFT, ipadx=10, ipady=5)
        
        # Response Headers
        headers_label = tk.Label(response_container, text="Response Headers:",
                               font=('Segoe UI', 10, 'bold'),
                               bg=self.colors['bg_secondary'],
                               fg=self.colors['text_primary'],
                               anchor='w')
        headers_label.grid(row=2, column=0, sticky=tk.W, pady=(0, 8))
        
        headers_display_frame = tk.Frame(response_container, bg='white', relief='solid', bd=1)
        headers_display_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        headers_display_frame.columnconfigure(0, weight=1)
        headers_display_frame.rowconfigure(0, weight=1)
        
        self.response_headers_text = scrolledtext.ScrolledText(headers_display_frame, 
                                                              height=3, width=80,
                                                              font=('Consolas', 9),
                                                              bg='#FAFBFC', 
                                                              fg=self.colors['text_primary'],
                                                              relief='flat', bd=0, 
                                                              wrap=tk.WORD)
        self.response_headers_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)
        
        # Response Body
        body_label = tk.Label(response_container, text="Response Body:",
                            font=('Segoe UI', 10, 'bold'),
                            bg=self.colors['bg_secondary'],
                            fg=self.colors['text_primary'],
                            anchor='w')
        body_label.grid(row=4, column=0, sticky=tk.W, pady=(0, 8))
        
        body_display_frame = tk.Frame(response_container, bg='white', relief='solid', bd=1)
        body_display_frame.grid(row=5, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 15))
        body_display_frame.columnconfigure(0, weight=1)
        body_display_frame.rowconfigure(0, weight=1)
        response_container.rowconfigure(5, weight=1)
        
        self.response_body_text = scrolledtext.ScrolledText(body_display_frame, 
                                                           height=15, width=80,
                                                           font=('Consolas', 9),
                                                           bg='#FAFBFC',
                                                           fg=self.colors['text_primary'],
                                                           relief='flat', bd=0,
                                                           wrap=tk.WORD)
        self.response_body_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)
        
        # Export buttons
        export_frame = tk.Frame(response_container, bg=self.colors['bg_secondary'])
        export_frame.grid(row=6, column=0, sticky=tk.E, pady=(0, 5))
        
        export_json_btn = tk.Button(export_frame, text="Export JSON", 
                                   command=self.export_json,
                                   font=('Segoe UI', 9),
                                   bg=self.colors['bg_success'], fg='white',
                                   relief='flat', bd=0,
                                   cursor='hand2',
                                   activebackground='#73D13D',
                                   activeforeground='white')
        export_json_btn.pack(side=tk.LEFT, padx=5, pady=5, ipadx=15, ipady=8)
        
        export_txt_btn = tk.Button(export_frame, text="Export TXT",
                                  command=self.export_txt,
                                  font=('Segoe UI', 9),
                                  bg=self.colors['bg_warning'], fg='white',
                                  relief='flat', bd=0,
                                  cursor='hand2',
                                  activebackground='#FFC53D',
                                  activeforeground='white')
        export_txt_btn.pack(side=tk.LEFT, padx=5, pady=5, ipadx=15, ipady=8)
        
        copy_btn = tk.Button(export_frame, text="Copy Response",
                           command=self.copy_response,
                           font=('Segoe UI', 9),
                           bg=self.colors['accent'], fg='white',
                           relief='flat', bd=0,
                           cursor='hand2',
                           activebackground=self.colors['hover'],
                           activeforeground='white')
        copy_btn.pack(side=tk.LEFT, padx=5, pady=5, ipadx=15, ipady=8)
        
    def on_method_change(self, event=None):
        """Enable/disable body input based on HTTP method"""
        method = self.method_var.get()
        if method in ["GET", "DELETE"]:
            self.body_text.config(state=tk.DISABLED)
        else:
            self.body_text.config(state=tk.NORMAL)
    
    def parse_headers(self):
        """Parse headers from JSON text input"""
        headers_text = self.headers_text.get("1.0", tk.END).strip()
        if not headers_text:
            return {}
        
        try:
            headers = json.loads(headers_text)
            return headers if isinstance(headers, dict) else {}
        except json.JSONDecodeError:
            messagebox.showerror("Error", "Invalid JSON in headers field")
            return None
    
    def parse_body(self):
        """Parse body from text input"""
        body_text = self.body_text.get("1.0", tk.END).strip()
        if not body_text:
            return None
        
        method = self.method_var.get()
        if method in ["GET", "DELETE"]:
            return None
        
        # Try to parse as JSON
        try:
            return json.loads(body_text)
        except json.JSONDecodeError:
            # Return as plain text if not valid JSON
            return body_text
    
    def send_request(self):
        """Send HTTP request and display response"""
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a URL")
            return
        
        method = self.method_var.get()
        headers = self.parse_headers()
        if headers is None:
            return
        
        body = self.parse_body()
        
        # Clear previous response
        self.response_headers_text.delete("1.0", tk.END)
        self.response_body_text.delete("1.0", tk.END)
        self.status_label.config(text="Sending...", 
                                bg=self.colors['accent'],
                                fg='white')
        self.time_label.config(text="--", 
                              bg=self.colors['bg_secondary'],
                              fg=self.colors['text_secondary'])
        
        # Disable send button during request
        self.send_btn.config(state=tk.DISABLED)
        self.root.update()
        
        try:
            # Record start time
            start_time = time.time()
            
            # Prepare request kwargs
            request_kwargs = {
                "method": method,
                "url": url,
                "headers": headers,
                "timeout": 30
            }
            
            # Add body for methods that support it
            if body is not None:
                if isinstance(body, dict):
                    request_kwargs["json"] = body
                else:
                    request_kwargs["data"] = body
            
            # Send request
            response = requests.request(**request_kwargs)
            
            # Calculate elapsed time
            elapsed_time = time.time() - start_time
            
            # Display response
            self.display_response(response, elapsed_time)
            
            # Save to history
            self.save_to_history(url, method, headers, body, response, elapsed_time)
            
        except requests.exceptions.RequestException as e:
            self.status_label.config(text=f"Error: {str(e)}", 
                                    bg=self.colors['bg_error'],
                                    fg='white')
            self.time_label.config(text="--", 
                                  bg=self.colors['bg_secondary'],
                                  fg=self.colors['text_secondary'])
            self.response_body_text.delete("1.0", tk.END)
            self.response_body_text.insert("1.0", f"Request failed: {str(e)}")
        except Exception as e:
            self.status_label.config(text=f"Error: {str(e)}", 
                                    bg=self.colors['bg_error'],
                                    fg='white')
            self.response_body_text.delete("1.0", tk.END)
            self.response_body_text.insert("1.0", f"Unexpected error: {str(e)}")
        finally:
            self.send_btn.config(state=tk.NORMAL)
    
    def display_response(self, response, elapsed_time):
        """Display response in the UI"""
        # Status
        status_code = response.status_code
        if 200 <= status_code < 300:
            status_color = self.colors['bg_success']
            status_text = f"{status_code} {response.reason}"
        elif 300 <= status_code < 400:
            status_color = self.colors['bg_warning']
            status_text = f"{status_code} {response.reason}"
        else:
            status_color = self.colors['bg_error']
            status_text = f"{status_code} {response.reason}"
        
        self.status_label.config(text=status_text, 
                                bg=status_color, 
                                fg='white',
                                relief='flat')
        # Reconfigure pack options to maintain padding
        self.status_label.pack_configure(ipadx=15, ipady=5)
        self.time_label.config(text=f"{elapsed_time:.3f}s", 
                              bg=self.colors['bg_secondary'],
                              fg=self.colors['text_primary'])
        
        # Headers
        headers_str = "\n".join([f"{k}: {v}" for k, v in response.headers.items()])
        self.response_headers_text.delete("1.0", tk.END)
        self.response_headers_text.insert("1.0", headers_str)
        
        # Body
        try:
            # Try to parse as JSON and pretty print
            response_json = response.json()
            body_str = json.dumps(response_json, indent=2, ensure_ascii=False)
        except (json.JSONDecodeError, ValueError):
            # If not JSON, display as text
            body_str = response.text
        
        self.response_body_text.delete("1.0", tk.END)
        self.response_body_text.insert("1.0", body_str)
    
    def save_to_history(self, url, method, headers, body, response, elapsed_time):
        """Save request and response to history"""
        try:
            response_body = None
            try:
                response_body = response.json()
            except (json.JSONDecodeError, ValueError):
                response_body = response.text
            
            history_entry = {
                "timestamp": datetime.now().isoformat(),
                "request": {
                    "url": url,
                    "method": method,
                    "headers": headers,
                    "body": body
                },
                "response": {
                    "status_code": response.status_code,
                    "status_text": response.reason,
                    "headers": dict(response.headers),
                    "body": response_body,
                    "elapsed_time": elapsed_time
                }
            }
            
            self.history.append(history_entry)
            
            # Keep only last 100 entries
            if len(self.history) > 100:
                self.history = self.history[-100:]
            
            # Save to file
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(self.history, f, indent=2, ensure_ascii=False)
                
        except Exception as e:
            print(f"Error saving history: {e}")
    
    def load_history(self):
        """Load history from JSON file"""
        if self.history_file.exists():
            try:
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading history: {e}")
        return []
    
    def clear_fields(self):
        """Clear all input fields"""
        self.url_entry.delete(0, tk.END)
        self.headers_text.delete("1.0", tk.END)
        self.body_text.delete("1.0", tk.END)
        self.response_headers_text.delete("1.0", tk.END)
        self.response_body_text.delete("1.0", tk.END)
        self.status_label.config(text="Ready", 
                                bg=self.colors['bg_secondary'],
                                fg=self.colors['text_secondary'])
        self.time_label.config(text="--",
                              bg=self.colors['bg_secondary'],
                              fg=self.colors['text_secondary'])
    
    def show_history(self):
        """Show history window"""
        if not self.history:
            messagebox.showinfo("History", "No history available")
            return
        
        # Create history window
        history_window = tk.Toplevel(self.root)
        history_window.title("Request History")
        history_window.geometry("900x650")
        history_window.configure(bg=self.colors['bg_primary'])
        
        # Header
        header_frame = tk.Frame(history_window, bg=self.colors['bg_warning'], height=50)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        header_label = tk.Label(header_frame, 
                               text="Request History",
                               font=('Segoe UI', 14, 'bold'),
                               bg=self.colors['bg_warning'],
                               fg='white')
        header_label.pack(side=tk.LEFT, padx=20, pady=15)
        
        # Main content
        content_frame = tk.Frame(history_window, bg=self.colors['bg_primary'], padx=15, pady=15)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Listbox container
        list_container = tk.Frame(content_frame, bg='white', relief='solid', bd=1)
        list_container.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        # Scrollbar
        scrollbar = tk.Scrollbar(list_container)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Listbox
        history_listbox = tk.Listbox(list_container, 
                                    yscrollcommand=scrollbar.set, 
                                    font=('Consolas', 9),
                                    bg='#FAFBFC',
                                    fg=self.colors['text_primary'],
                                    selectbackground=self.colors['accent'],
                                    selectforeground='white',
                                    relief='flat',
                                    bd=0,
                                    highlightthickness=0)
        history_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=history_listbox.yview)
        
        # Populate listbox
        for i, entry in enumerate(reversed(self.history)):
            timestamp = entry.get("timestamp", "Unknown")
            method = entry.get("request", {}).get("method", "UNKNOWN")
            url = entry.get("request", {}).get("url", "Unknown URL")
            status = entry.get("response", {}).get("status_code", "?")
            time_taken = entry.get("response", {}).get("elapsed_time", 0)
            history_listbox.insert(tk.END, f"[{timestamp[:19]}] {method:6s} {status:3s} {time_taken:.3f}s  {url}")
        
        # Buttons
        button_frame = tk.Frame(content_frame, bg=self.colors['bg_primary'])
        button_frame.pack(fill=tk.X)
        
        def load_selected():
            selection = history_listbox.curselection()
            if not selection:
                messagebox.showwarning("Warning", "Please select an entry")
                return
            
            index = len(self.history) - 1 - selection[0]
            entry = self.history[index]
            
            req = entry.get("request", {})
            self.url_entry.delete(0, tk.END)
            self.url_entry.insert(0, req.get("url", ""))
            self.method_var.set(req.get("method", "GET"))
            self.on_method_change()
            
            self.headers_text.delete("1.0", tk.END)
            self.headers_text.insert("1.0", json.dumps(req.get("headers", {}), indent=2))
            
            body = req.get("body")
            self.body_text.delete("1.0", tk.END)
            if body:
                if isinstance(body, dict):
                    self.body_text.insert("1.0", json.dumps(body, indent=2))
                else:
                    self.body_text.insert("1.0", str(body))
            
            history_window.destroy()
            messagebox.showinfo("Success", "Request loaded successfully!")
        
        load_btn = tk.Button(button_frame, text="Load Selected", 
                           command=load_selected,
                           font=('Segoe UI', 10, 'bold'),
                           bg=self.colors['accent'], fg='white',
                           relief='flat', bd=0,
                           cursor='hand2',
                           activebackground=self.colors['hover'],
                           activeforeground='white')
        load_btn.pack(side=tk.LEFT, padx=5, pady=5, ipadx=20, ipady=10)
        
        close_btn = tk.Button(button_frame, text="Close", 
                            command=history_window.destroy,
                            font=('Segoe UI', 10),
                            bg=self.colors['text_secondary'], fg='white',
                            relief='flat', bd=0,
                            cursor='hand2',
                            activebackground='#95A5A6',
                            activeforeground='white')
        close_btn.pack(side=tk.LEFT, padx=5, pady=5, ipadx=20, ipady=10)
    
    def export_json(self):
        """Export response as JSON file"""
        response_text = self.response_body_text.get("1.0", tk.END).strip()
        if not response_text:
            messagebox.showwarning("Warning", "No response to export")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                # Try to parse and save as formatted JSON
                data = json.loads(response_text)
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
                messagebox.showinfo("Success", f"Response exported to {filename}")
            except json.JSONDecodeError:
                # Save as text if not valid JSON
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(response_text)
                messagebox.showinfo("Success", f"Response exported to {filename} (as text)")
    
    def export_txt(self):
        """Export response as text file"""
        response_text = self.response_body_text.get("1.0", tk.END).strip()
        if not response_text:
            messagebox.showwarning("Warning", "No response to export")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(response_text)
                messagebox.showinfo("Success", f"Response exported to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export: {str(e)}")
    
    def copy_response(self):
        """Copy response to clipboard"""
        response_text = self.response_body_text.get("1.0", tk.END).strip()
        if response_text:
            self.root.clipboard_clear()
            self.root.clipboard_append(response_text)
            messagebox.showinfo("Success", "Response copied to clipboard")
        else:
            messagebox.showwarning("Warning", "No response to copy")
    
    def run(self):
        """Start the application"""
        self.root.mainloop()

