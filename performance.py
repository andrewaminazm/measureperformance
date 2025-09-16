import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import requests
import time
import threading
from datetime import datetime
import json
import csv
from urllib.parse import urlparse
import statistics
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

class WebPerformanceTool:
    def __init__(self, root):
        self.root = root
        self.root.title("Web Performance Measurement Tool")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Variables
        self.url_var = tk.StringVar()
        self.test_count_var = tk.IntVar(value=5)
        self.timeout_var = tk.IntVar(value=30)
        self.user_agent_var = tk.StringVar(value="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
        
        # Authentication variables
        self.use_auth_var = tk.BooleanVar(value=False)
        self.login_url_var = tk.StringVar()
        self.username_var = tk.StringVar()
        self.password_var = tk.StringVar()
        self.login_method_var = tk.StringVar(value="POST")
        self.username_field_var = tk.StringVar(value="username")
        self.password_field_var = tk.StringVar(value="password")
        
        # Session storage
        self.session = requests.Session()
        
        # cURL import variables
        self.curl_command_var = tk.StringVar()
        self.parsed_curl_data = {}
        
        # Load testing variables
        self.concurrent_users_var = tk.IntVar(value=1)
        self.ramp_up_time_var = tk.IntVar(value=1)
        self.test_duration_var = tk.IntVar(value=60)
        self.think_time_var = tk.DoubleVar(value=1.0)
        self.load_pattern_var = tk.StringVar(value="Constant Load")
        self.csv_file_var = tk.StringVar()
        self.use_csv_data_var = tk.BooleanVar(value=False)
        
        # Advanced metrics
        self.throughput_data = []
        self.error_data = []
        self.response_times_all = []
        self.active_threads = 0
        self.total_requests = 0
        self.total_errors = 0
        self.test_start_time = None
        
        # Results storage
        self.test_results = []
        self.is_testing = False
        self.is_load_testing = False
        
        self.setup_ui()
        
    def setup_ui(self):
        # Create main notebook for tabs
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Performance Test Tab
        self.test_frame = ttk.Frame(notebook)
        notebook.add(self.test_frame, text="Performance Test")
        self.setup_test_tab()
        
        # Results Tab
        self.results_frame = ttk.Frame(notebook)
        notebook.add(self.results_frame, text="Results & Analytics")
        self.setup_results_tab()
        
        # Authentication Tab
        self.auth_frame = ttk.Frame(notebook)
        notebook.add(self.auth_frame, text="Authentication")
        self.setup_auth_tab()
        
        # Load Testing Tab
        self.load_frame = ttk.Frame(notebook)
        notebook.add(self.load_frame, text="Load Testing")
        self.setup_load_tab()
        
        # cURL Import Tab
        self.curl_frame = ttk.Frame(notebook)
        notebook.add(self.curl_frame, text="cURL Import")
        self.setup_curl_tab()
        
        # API Testing Tab
        self.api_frame = ttk.Frame(notebook)
        notebook.add(self.api_frame, text="API Testing")
        self.setup_api_tab()
        
        # Real-time Dashboard Tab
        self.dashboard_frame = ttk.Frame(notebook)
        notebook.add(self.dashboard_frame, text="Live Dashboard")
        self.setup_dashboard_tab()
        
        # Settings Tab
        self.settings_frame = ttk.Frame(notebook)
        notebook.add(self.settings_frame, text="Settings")
        self.setup_settings_tab()
        
    def setup_test_tab(self):
        # URL Input Section
        url_frame = ttk.LabelFrame(self.test_frame, text="URL Configuration", padding=10)
        url_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(url_frame, text="Website URL:").grid(row=0, column=0, sticky=tk.W, pady=2)
        url_entry = ttk.Entry(url_frame, textvariable=self.url_var, font=('Arial', 10), width=60)
        url_entry.grid(row=0, column=1, padx=(10, 0), pady=2, sticky=tk.EW)
        url_frame.columnconfigure(1, weight=1)
        
        # Test Configuration
        config_frame = ttk.LabelFrame(self.test_frame, text="Test Configuration", padding=10)
        config_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(config_frame, text="Number of Tests:").grid(row=0, column=0, sticky=tk.W, pady=2)
        ttk.Spinbox(config_frame, from_=1, to=20, textvariable=self.test_count_var, width=10).grid(row=0, column=1, sticky=tk.W, padx=(10, 0))
        
        ttk.Label(config_frame, text="Timeout (seconds):").grid(row=0, column=2, sticky=tk.W, padx=(20, 0), pady=2)
        ttk.Spinbox(config_frame, from_=5, to=120, textvariable=self.timeout_var, width=10).grid(row=0, column=3, sticky=tk.W, padx=(10, 0))
        
        # Test Controls
        control_frame = ttk.Frame(self.test_frame)
        control_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.start_btn = ttk.Button(control_frame, text="Start Performance Test", command=self.start_test, style='Accent.TButton')
        self.start_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.stop_btn = ttk.Button(control_frame, text="Stop Test", command=self.stop_test, state=tk.DISABLED)
        self.stop_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.clear_btn = ttk.Button(control_frame, text="Clear Results", command=self.clear_results)
        self.clear_btn.pack(side=tk.LEFT)
        
        # Progress Bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(control_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(20, 0))
        
        # Status Display
        status_frame = ttk.LabelFrame(self.test_frame, text="Test Status", padding=10)
        status_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.status_text = scrolledtext.ScrolledText(status_frame, height=8, font=('Consolas', 9))
        self.status_text.pack(fill=tk.BOTH, expand=True)
        
        # Quick Results Display
        quick_results_frame = ttk.LabelFrame(self.test_frame, text="Quick Results", padding=10)
        quick_results_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Create a frame for metrics
        metrics_frame = ttk.Frame(quick_results_frame)
        metrics_frame.pack(fill=tk.X, pady=5)
        
        # Metrics labels
        self.avg_response_label = ttk.Label(metrics_frame, text="Avg Response Time: --", font=('Arial', 10, 'bold'))
        self.avg_response_label.grid(row=0, column=0, padx=10, sticky=tk.W)
        
        self.min_response_label = ttk.Label(metrics_frame, text="Min: --", font=('Arial', 10))
        self.min_response_label.grid(row=0, column=1, padx=10, sticky=tk.W)
        
        self.max_response_label = ttk.Label(metrics_frame, text="Max: --", font=('Arial', 10))
        self.max_response_label.grid(row=0, column=2, padx=10, sticky=tk.W)
        
        self.success_rate_label = ttk.Label(metrics_frame, text="Success Rate: --", font=('Arial', 10, 'bold'))
        self.success_rate_label.grid(row=1, column=0, padx=10, sticky=tk.W, pady=(5, 0))
        
        # Results tree
        columns = ('Test', 'Response Time (ms)', 'Status Code', 'Content Length', 'Timestamp')
        self.results_tree = ttk.Treeview(quick_results_frame, columns=columns, show='headings', height=8)
        
        for col in columns:
            self.results_tree.heading(col, text=col)
            self.results_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(quick_results_frame, orient=tk.VERTICAL, command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=scrollbar.set)
        
        self.results_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, pady=(10, 0))
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=(10, 0))
        
    def setup_auth_tab(self):
        # Authentication Enable/Disable
        auth_enable_frame = ttk.LabelFrame(self.auth_frame, text="Authentication Settings", padding=10)
        auth_enable_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Checkbutton(auth_enable_frame, text="Enable Authentication", 
                       variable=self.use_auth_var, command=self.toggle_auth_controls).pack(anchor=tk.W)
        
        # Login Configuration
        self.login_config_frame = ttk.LabelFrame(self.auth_frame, text="Login Configuration", padding=10)
        self.login_config_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Login URL
        ttk.Label(self.login_config_frame, text="Login URL:").grid(row=0, column=0, sticky=tk.W, pady=2)
        login_url_entry = ttk.Entry(self.login_config_frame, textvariable=self.login_url_var, font=('Arial', 10), width=60)
        login_url_entry.grid(row=0, column=1, padx=(10, 0), pady=2, sticky=tk.EW)
        
        # Username and Password
        ttk.Label(self.login_config_frame, text="Username:").grid(row=1, column=0, sticky=tk.W, pady=2)
        username_entry = ttk.Entry(self.login_config_frame, textvariable=self.username_var, font=('Arial', 10), width=30)
        username_entry.grid(row=1, column=1, padx=(10, 0), pady=2, sticky=tk.W)
        
        ttk.Label(self.login_config_frame, text="Password:").grid(row=2, column=0, sticky=tk.W, pady=2)
        password_entry = ttk.Entry(self.login_config_frame, textvariable=self.password_var, font=('Arial', 10), width=30, show="*")
        password_entry.grid(row=2, column=1, padx=(10, 0), pady=2, sticky=tk.W)
        
        # HTTP Method
        ttk.Label(self.login_config_frame, text="Login Method:").grid(row=3, column=0, sticky=tk.W, pady=2)
        method_combo = ttk.Combobox(self.login_config_frame, textvariable=self.login_method_var, 
                                   values=["POST", "GET"], state="readonly", width=10)
        method_combo.grid(row=3, column=1, padx=(10, 0), pady=2, sticky=tk.W)
        
        # Field Names Configuration
        fields_frame = ttk.LabelFrame(self.auth_frame, text="Form Field Names", padding=10)
        fields_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(fields_frame, text="Username Field Name:").grid(row=0, column=0, sticky=tk.W, pady=2)
        ttk.Entry(fields_frame, textvariable=self.username_field_var, font=('Arial', 10), width=20).grid(row=0, column=1, padx=(10, 0), pady=2, sticky=tk.W)
        
        ttk.Label(fields_frame, text="Password Field Name:").grid(row=1, column=0, sticky=tk.W, pady=2)
        ttk.Entry(fields_frame, textvariable=self.password_field_var, font=('Arial', 10), width=20).grid(row=1, column=1, padx=(10, 0), pady=2, sticky=tk.W)
        
        # Test Login Button
        test_login_frame = ttk.Frame(self.auth_frame)
        test_login_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.test_login_btn = ttk.Button(test_login_frame, text="Test Login", command=self.test_login)
        self.test_login_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.clear_session_btn = ttk.Button(test_login_frame, text="Clear Session", command=self.clear_session)
        self.clear_session_btn.pack(side=tk.LEFT)
        
        # Authentication Status
        self.auth_status_frame = ttk.LabelFrame(self.auth_frame, text="Authentication Status", padding=10)
        self.auth_status_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.auth_status_text = scrolledtext.ScrolledText(self.auth_status_frame, height=8, font=('Consolas', 9))
        self.auth_status_text.pack(fill=tk.BOTH, expand=True)
        
        # Configure column weights
        self.login_config_frame.columnconfigure(1, weight=1)
        
        # Initially disable auth controls
        self.toggle_auth_controls()
        
    def setup_load_tab(self):
        # Load Test Configuration
        load_config_frame = ttk.LabelFrame(self.load_frame, text="Load Test Configuration", padding=10)
        load_config_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Thread Group Settings
        thread_frame = ttk.LabelFrame(load_config_frame, text="Thread Group", padding=10)
        thread_frame.grid(row=0, column=0, sticky=tk.EW, padx=(0, 10), pady=5)
        
        ttk.Label(thread_frame, text="Concurrent Users:").grid(row=0, column=0, sticky=tk.W, pady=2)
        ttk.Spinbox(thread_frame, from_=1, to=1000, textvariable=self.concurrent_users_var, width=10).grid(row=0, column=1, padx=(10, 0), pady=2)
        
        ttk.Label(thread_frame, text="Ramp-up Time (s):").grid(row=1, column=0, sticky=tk.W, pady=2)
        ttk.Spinbox(thread_frame, from_=1, to=3600, textvariable=self.ramp_up_time_var, width=10).grid(row=1, column=1, padx=(10, 0), pady=2)
        
        ttk.Label(thread_frame, text="Test Duration (s):").grid(row=2, column=0, sticky=tk.W, pady=2)
        ttk.Spinbox(thread_frame, from_=10, to=86400, textvariable=self.test_duration_var, width=10).grid(row=2, column=1, padx=(10, 0), pady=2)
        
        ttk.Label(thread_frame, text="Think Time (s):").grid(row=3, column=0, sticky=tk.W, pady=2)
        ttk.Spinbox(thread_frame, from_=0.1, to=60.0, increment=0.1, textvariable=self.think_time_var, width=10).grid(row=3, column=1, padx=(10, 0), pady=2)
        
        # Load Pattern Settings
        pattern_frame = ttk.LabelFrame(load_config_frame, text="Load Pattern", padding=10)
        pattern_frame.grid(row=0, column=1, sticky=tk.EW, padx=(10, 0), pady=5)
        
        load_patterns = ["Constant Load", "Ramp-up", "Spike Test", "Stress Test", "Step Load", "Random Load"]
        ttk.Label(pattern_frame, text="Pattern:").grid(row=0, column=0, sticky=tk.W, pady=2)
        pattern_combo = ttk.Combobox(pattern_frame, textvariable=self.load_pattern_var, values=load_patterns, state="readonly", width=15)
        pattern_combo.grid(row=0, column=1, padx=(10, 0), pady=2)
        
        # CSV Data Configuration
        csv_frame = ttk.LabelFrame(self.load_frame, text="Data Parameterization", padding=10)
        csv_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Checkbutton(csv_frame, text="Use CSV Data File", variable=self.use_csv_data_var, command=self.toggle_csv_controls).grid(row=0, column=0, sticky=tk.W, pady=2)
        
        ttk.Label(csv_frame, text="CSV File:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.csv_entry = ttk.Entry(csv_frame, textvariable=self.csv_file_var, width=50, state=tk.DISABLED)
        self.csv_entry.grid(row=1, column=1, padx=(10, 0), pady=2, sticky=tk.EW)
        
        self.csv_browse_btn = ttk.Button(csv_frame, text="Browse", command=self.browse_csv_file, state=tk.DISABLED)
        self.csv_browse_btn.grid(row=1, column=2, padx=(10, 0), pady=2)
        
        # CSV Preview
        self.csv_preview_frame = ttk.LabelFrame(csv_frame, text="CSV Preview", padding=5)
        self.csv_preview_frame.grid(row=2, column=0, columnspan=3, sticky=tk.EW, pady=(10, 0))
        
        self.csv_preview_text = scrolledtext.ScrolledText(self.csv_preview_frame, height=5, font=('Consolas', 8), state=tk.DISABLED)
        self.csv_preview_text.pack(fill=tk.BOTH, expand=True)
        
        # Load Test Controls
        load_controls_frame = ttk.Frame(self.load_frame)
        load_controls_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.start_load_btn = ttk.Button(load_controls_frame, text="Start Load Test", command=self.start_load_test, style='Accent.TButton')
        self.start_load_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.stop_load_btn = ttk.Button(load_controls_frame, text="Stop Load Test", command=self.stop_load_test, state=tk.DISABLED)
        self.stop_load_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Load Test Progress
        self.load_progress_var = tk.DoubleVar()
        self.load_progress_bar = ttk.Progressbar(load_controls_frame, variable=self.load_progress_var, maximum=100)
        self.load_progress_bar.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(20, 0))
        
        # Real-time Metrics Display
        metrics_frame = ttk.LabelFrame(self.load_frame, text="Real-time Metrics", padding=10)
        metrics_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Metrics grid
        metrics_grid = ttk.Frame(metrics_frame)
        metrics_grid.pack(fill=tk.X, pady=5)
        
        # Active threads
        ttk.Label(metrics_grid, text="Active Threads:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky=tk.W, padx=5)
        self.active_threads_label = ttk.Label(metrics_grid, text="0", font=('Arial', 10))
        self.active_threads_label.grid(row=0, column=1, sticky=tk.W, padx=5)
        
        # Throughput
        ttk.Label(metrics_grid, text="Throughput (req/s):", font=('Arial', 10, 'bold')).grid(row=0, column=2, sticky=tk.W, padx=5)
        self.throughput_label = ttk.Label(metrics_grid, text="0.0", font=('Arial', 10))
        self.throughput_label.grid(row=0, column=3, sticky=tk.W, padx=5)
        
        # Error rate
        ttk.Label(metrics_grid, text="Error Rate:", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky=tk.W, padx=5)
        self.error_rate_label = ttk.Label(metrics_grid, text="0.0%", font=('Arial', 10))
        self.error_rate_label.grid(row=1, column=1, sticky=tk.W, padx=5)
        
        # Total requests
        ttk.Label(metrics_grid, text="Total Requests:", font=('Arial', 10, 'bold')).grid(row=1, column=2, sticky=tk.W, padx=5)
        self.total_requests_label = ttk.Label(metrics_grid, text="0", font=('Arial', 10))
        self.total_requests_label.grid(row=1, column=3, sticky=tk.W, padx=5)
        
        # Configure grid weights
        load_config_frame.columnconfigure(0, weight=1)
        load_config_frame.columnconfigure(1, weight=1)
        csv_frame.columnconfigure(1, weight=1)
        
    def setup_curl_tab(self):
        # cURL Command Input
        curl_input_frame = ttk.LabelFrame(self.curl_frame, text="cURL Command Input", padding=10)
        curl_input_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        ttk.Label(curl_input_frame, text="Paste your cURL command here:", font=('Arial', 10, 'bold')).pack(anchor=tk.W, pady=(0, 5))
        
        self.curl_text = scrolledtext.ScrolledText(curl_input_frame, height=15, font=('Consolas', 9), wrap=tk.WORD)
        self.curl_text.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Set default GOSI cURL command
        default_curl = '''curl "https://wosol.gosi.gov.sa/nf/auth/doAuthentication.do" \\
  -H "sec-ch-ua-platform: \\"Windows\\"" \\
  -H "Referer;" \\
  -H "X-Citrix-AM-CredentialTypes: none, username, domain, password, newpassword, passcode, savecredentials, textcredential, webview, negotiate, nsg_push, nsg_push_otp, nf_sspr_rem, nsg-epa, nsg-epa-v2, nsg-x1, nsg-setclient, nsg-eula, nsg-tlogin, nsg-fullvpn, nsg-hidden, nsg-auth-failure, nsg-auth-success, nsg-epa-success, nsg-l20n, GoBack, nf-recaptcha, nf-recaptchav3, ns-dialogue, nf-gw-test, nf-poll, nsg_qrcode, nsg_manageotp" \\
  -H "sec-ch-ua: \\"Not;A=Brand\\";v=\\"99\\", \\"Google Chrome\\";v=\\"139\\", \\"Chromium\\";v=\\"139\\"" \\
  -H "sec-ch-ua-mobile: ?0" \\
  -H "X-Citrix-AM-LabelTypes: none, plain, heading, information, warning, error, confirmation, image, nsg-epa, nsg-epa-v2, nsg-epa-failure, nsg-login-label, tlogin-failure-msg, nsg-tlogin-heading, nsg-tlogin-single-res, nsg-tlogin-multi-res, nsg-tlogin, nsg-login-heading, nsg-fullvpn, nsg-l20n, nsg-l20n-error, certauth-failure-msg, dialogue-label, nsg-change-pass-assistive-text, nsg_confirmation, nsg_kba_registration_heading, nsg_email_registration_heading, nsg_kba_validation_question, nsg_sspr_success, nf-manage-otp" \\
  -H "X-Citrix-IsUsingHTTPS: Yes" \\
  -H "X-Requested-With: XMLHttpRequest" \\
  -H "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36" \\
  -H "Accept: application/xml, text/xml, */*; q=0.01" \\
  -H "Content-Type: application/x-www-form-urlencoded; charset=UTF-8" \\
  --data-raw "login=YOUR_USERNAME&passwd=YOUR_PASSWORD&saveCredentials=false&loginBtn=Log+On+%7C+%D8%AA%D8%B3%D8%AC%D9%8A%D9%84+%D8%A7%D9%84%D8%AF%D8%AE%D9%88%D9%84&StateContext="'''
        
        self.curl_text.insert(tk.END, default_curl)
        
        # Control buttons
        curl_controls_frame = ttk.Frame(curl_input_frame)
        curl_controls_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.parse_curl_btn = ttk.Button(curl_controls_frame, text="Parse cURL Command", command=self.parse_curl_command, style='Accent.TButton')
        self.parse_curl_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.clear_curl_btn = ttk.Button(curl_controls_frame, text="Clear", command=self.clear_curl_text)
        self.clear_curl_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.test_curl_btn = ttk.Button(curl_controls_frame, text="Test cURL Request", command=self.test_curl_request, state=tk.DISABLED)
        self.test_curl_btn.pack(side=tk.LEFT)
        
        # Parsed Information Display
        self.curl_info_frame = ttk.LabelFrame(self.curl_frame, text="Parsed Request Information", padding=10)
        self.curl_info_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.curl_info_text = scrolledtext.ScrolledText(self.curl_info_frame, height=10, font=('Consolas', 9), state=tk.DISABLED)
        self.curl_info_text.pack(fill=tk.BOTH, expand=True)
        
        # Quick Edit Frame
        self.curl_edit_frame = ttk.LabelFrame(self.curl_frame, text="Quick Edit Credentials", padding=10)
        self.curl_edit_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(self.curl_edit_frame, text="Username:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.curl_username_var = tk.StringVar(value="YOUR_USERNAME")
        ttk.Entry(self.curl_edit_frame, textvariable=self.curl_username_var, width=20).grid(row=0, column=1, padx=(10, 20), pady=2, sticky=tk.W)
        
        ttk.Label(self.curl_edit_frame, text="Password:").grid(row=0, column=2, sticky=tk.W, pady=2)
        self.curl_password_var = tk.StringVar(value="YOUR_PASSWORD")
        ttk.Entry(self.curl_edit_frame, textvariable=self.curl_password_var, width=20, show="*").grid(row=0, column=3, padx=(10, 0), pady=2, sticky=tk.W)
        
        ttk.Button(self.curl_edit_frame, text="Update cURL", command=self.update_curl_credentials).grid(row=1, column=0, columnspan=4, pady=(10, 0))
        
    def setup_api_tab(self):
        # REST API Testing
        rest_frame = ttk.LabelFrame(self.api_frame, text="REST API Testing", padding=10)
        rest_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # HTTP Method
        ttk.Label(rest_frame, text="Method:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.api_method_var = tk.StringVar(value="GET")
        method_combo = ttk.Combobox(rest_frame, textvariable=self.api_method_var, 
                                   values=["GET", "POST", "PUT", "DELETE", "PATCH", "HEAD", "OPTIONS"], 
                                   state="readonly", width=10)
        method_combo.grid(row=0, column=1, padx=(10, 0), pady=2, sticky=tk.W)
        
        # API Endpoint
        ttk.Label(rest_frame, text="Endpoint:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.api_endpoint_var = tk.StringVar()
        ttk.Entry(rest_frame, textvariable=self.api_endpoint_var, width=60).grid(row=1, column=1, columnspan=3, padx=(10, 0), pady=2, sticky=tk.EW)
        
        # Request Body
        body_frame = ttk.LabelFrame(self.api_frame, text="Request Body (JSON)", padding=10)
        body_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.api_body_text = scrolledtext.ScrolledText(body_frame, height=10, font=('Consolas', 9))
        self.api_body_text.pack(fill=tk.BOTH, expand=True)
        
        # Default JSON body
        default_json = '''{\n    "username": "test_user",\n    "password": "test_pass",\n    "remember_me": false\n}'''
        self.api_body_text.insert(tk.END, default_json)
        
        # Headers
        headers_frame = ttk.LabelFrame(self.api_frame, text="Custom Headers", padding=10)
        headers_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.api_headers_text = scrolledtext.ScrolledText(headers_frame, height=6, font=('Consolas', 9))
        self.api_headers_text.pack(fill=tk.BOTH, expand=True)
        
        # Default headers
        default_headers = '''Content-Type: application/json\nAuthorization: Bearer your_token_here\nX-Custom-Header: custom_value'''
        self.api_headers_text.insert(tk.END, default_headers)
        
        # API Test Controls
        api_controls = ttk.Frame(self.api_frame)
        api_controls.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Button(api_controls, text="Test API Call", command=self.test_api_call).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(api_controls, text="Validate JSON", command=self.validate_json).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(api_controls, text="Load from cURL", command=self.load_api_from_curl).pack(side=tk.LEFT)
        
        rest_frame.columnconfigure(1, weight=1)
        
    def setup_dashboard_tab(self):
        # Real-time Performance Dashboard
        dashboard_controls = ttk.Frame(self.dashboard_frame)
        dashboard_controls.pack(fill=tk.X, padx=10, pady=5)
        
        self.dashboard_auto_refresh_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(dashboard_controls, text="Auto Refresh", variable=self.dashboard_auto_refresh_var).pack(side=tk.LEFT)
        
        ttk.Button(dashboard_controls, text="Refresh Now", command=self.refresh_dashboard).pack(side=tk.LEFT, padx=(10, 0))
        ttk.Button(dashboard_controls, text="Export Dashboard", command=self.export_dashboard).pack(side=tk.LEFT, padx=(10, 0))
        
        # Create dashboard figures
        self.dashboard_fig, ((self.dash_ax1, self.dash_ax2), (self.dash_ax3, self.dash_ax4)) = plt.subplots(2, 2, figsize=(14, 10))
        self.dashboard_fig.suptitle('Real-time Performance Dashboard', fontsize=16)
        
        self.dashboard_canvas = FigureCanvasTkAgg(self.dashboard_fig, self.dashboard_frame)
        self.dashboard_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Initialize dashboard
        self.init_dashboard_charts()
        
    def setup_results_tab(self):
        # Export Controls
        export_frame = ttk.LabelFrame(self.results_frame, text="Export Results", padding=10)
        export_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(export_frame, text="Export to CSV", command=self.export_csv).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(export_frame, text="Export to JSON", command=self.export_json).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(export_frame, text="Generate Report", command=self.generate_report).pack(side=tk.LEFT)
        
        # Analytics Display
        analytics_frame = ttk.LabelFrame(self.results_frame, text="Performance Analytics", padding=10)
        analytics_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Create matplotlib figure for charts
        self.fig, ((self.ax1, self.ax2), (self.ax3, self.ax4)) = plt.subplots(2, 2, figsize=(12, 8))
        self.fig.suptitle('Performance Analytics Dashboard')
        
        self.canvas = FigureCanvasTkAgg(self.fig, analytics_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
    def setup_settings_tab(self):
        # User Agent Settings
        ua_frame = ttk.LabelFrame(self.settings_frame, text="User Agent Configuration", padding=10)
        ua_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(ua_frame, text="User Agent:").pack(anchor=tk.W)
        ua_entry = ttk.Entry(ua_frame, textvariable=self.user_agent_var, font=('Arial', 9), width=80)
        ua_entry.pack(fill=tk.X, pady=(5, 0))
        
        # Test Types Settings
        test_types_frame = ttk.LabelFrame(self.settings_frame, text="Test Types", padding=10)
        test_types_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.test_http_var = tk.BooleanVar(value=True)
        self.test_selenium_var = tk.BooleanVar(value=False)
        
        ttk.Checkbutton(test_types_frame, text="HTTP Response Time Test", variable=self.test_http_var).pack(anchor=tk.W)
        ttk.Checkbutton(test_types_frame, text="Full Page Load Test (Selenium)", variable=self.test_selenium_var).pack(anchor=tk.W)
        
        # Advanced Settings
        advanced_frame = ttk.LabelFrame(self.settings_frame, text="Advanced Settings", padding=10)
        advanced_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.follow_redirects_var = tk.BooleanVar(value=True)
        self.verify_ssl_var = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(advanced_frame, text="Follow Redirects", variable=self.follow_redirects_var).pack(anchor=tk.W)
        ttk.Checkbutton(advanced_frame, text="Verify SSL Certificates", variable=self.verify_ssl_var).pack(anchor=tk.W)
        
    def log_status(self, message):
        """Add message to status log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.status_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.status_text.see(tk.END)
        self.root.update()
        
    def start_test(self):
        """Start performance testing"""
        url = self.url_var.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a valid URL")
            return
            
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
            self.url_var.set(url)
        
        self.is_testing = True
        self.start_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        self.test_results.clear()
        self.clear_results_display()
        
        # Reset login state for fresh authentication
        self._login_performed = False
        
        self.log_status(f"Starting performance test for: {url}")
        self.log_status(f"Test configuration: {self.test_count_var.get()} tests, {self.timeout_var.get()}s timeout")
        
        # Start testing in separate thread
        thread = threading.Thread(target=self.run_performance_test, daemon=True)
        thread.start()
        
    def run_performance_test(self):
        """Run the actual performance tests"""
        url = self.url_var.get()
        test_count = self.test_count_var.get()
        timeout = self.timeout_var.get()
        
        for i in range(test_count):
            if not self.is_testing:
                break
                
            try:
                self.log_status(f"Running test {i+1}/{test_count}...")
                
                # HTTP Test
                if self.test_http_var.get():
                    result = self.test_http_response(url, timeout)
                    if result:
                        self.test_results.append(result)
                        self.update_results_display(result, i+1)
                
                # Update progress
                progress = ((i + 1) / test_count) * 100
                self.progress_var.set(progress)
                
                # Small delay between tests
                if i < test_count - 1:
                    time.sleep(0.5)
                    
            except Exception as e:
                self.log_status(f"Error in test {i+1}: {str(e)}")
        
        self.finish_testing()
        
    def toggle_csv_controls(self):
        """Enable/disable CSV controls based on checkbox"""
        state = tk.NORMAL if self.use_csv_data_var.get() else tk.DISABLED
        self.csv_entry.config(state=state)
        self.csv_browse_btn.config(state=state)
        
    def browse_csv_file(self):
        """Browse for CSV file"""
        filename = filedialog.askopenfilename(
            title="Select CSV Data File",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            self.csv_file_var.set(filename)
            self.preview_csv_file()
            
    def preview_csv_file(self):
        """Preview CSV file content"""
        filename = self.csv_file_var.get()
        if not filename:
            return
            
        try:
            import csv
            preview_text = "CSV Preview (first 10 rows):\n\n"
            
            with open(filename, 'r', encoding='utf-8') as csvfile:
                reader = csv.reader(csvfile)
                for i, row in enumerate(reader):
                    if i >= 10:
                        break
                    preview_text += f"Row {i+1}: {', '.join(row)}\n"
                    
            self.csv_preview_text.config(state=tk.NORMAL)
            self.csv_preview_text.delete(1.0, tk.END)
            self.csv_preview_text.insert(tk.END, preview_text)
            self.csv_preview_text.config(state=tk.DISABLED)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to read CSV file: {str(e)}")
            
    def start_load_test(self):
        """Start load testing with multiple concurrent users"""
        url = self.url_var.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a valid URL")
            return
            
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
            self.url_var.set(url)
        
        # Reset metrics
        self.throughput_data = []
        self.error_data = []
        self.response_times_all = []
        self.total_requests = 0
        self.total_errors = 0
        self.test_start_time = time.time()
        
        self.is_load_testing = True
        self.start_load_btn.config(state=tk.DISABLED)
        self.stop_load_btn.config(state=tk.NORMAL)
        
        self.log_status(f"Starting load test: {self.concurrent_users_var.get()} users, {self.test_duration_var.get()}s duration")
        
        # Start load test in separate thread
        load_thread = threading.Thread(target=self.run_load_test, daemon=True)
        load_thread.start()
        
        # Start metrics update thread
        metrics_thread = threading.Thread(target=self.update_metrics_loop, daemon=True)
        metrics_thread.start()
        
    def run_load_test(self):
        """Execute the load test with different patterns"""
        concurrent_users = self.concurrent_users_var.get()
        ramp_up_time = self.ramp_up_time_var.get()
        test_duration = self.test_duration_var.get()
        pattern = self.load_pattern_var.get()
        
        threads = []
        
        if pattern == "Constant Load":
            # Start all users immediately
            for i in range(concurrent_users):
                if not self.is_load_testing:
                    break
                thread = threading.Thread(target=self.user_thread, args=(i, test_duration), daemon=True)
                threads.append(thread)
                thread.start()
                
        elif pattern == "Ramp-up":
            # Gradually start users over ramp-up time
            user_interval = ramp_up_time / concurrent_users
            for i in range(concurrent_users):
                if not self.is_load_testing:
                    break
                thread = threading.Thread(target=self.user_thread, args=(i, test_duration), daemon=True)
                threads.append(thread)
                thread.start()
                time.sleep(user_interval)
                
        elif pattern == "Spike Test":
            # Start with 1 user, then spike to max users
            thread = threading.Thread(target=self.user_thread, args=(0, test_duration // 2), daemon=True)
            thread.start()
            time.sleep(test_duration // 4)
            
            # Spike
            for i in range(1, concurrent_users):
                if not self.is_load_testing:
                    break
                thread = threading.Thread(target=self.user_thread, args=(i, test_duration // 2), daemon=True)
                threads.append(thread)
                thread.start()
                
        # Wait for test duration
        start_time = time.time()
        while time.time() - start_time < test_duration and self.is_load_testing:
            time.sleep(1)
            
        self.stop_load_test()
        
    def user_thread(self, user_id, duration):
        """Individual user thread for load testing"""
        end_time = time.time() + duration
        
        while time.time() < end_time and self.is_load_testing:
            try:
                self.active_threads += 1
                
                # Get test data (CSV or default)
                test_data = self.get_test_data(user_id)
                
                # Perform request
                result = self.perform_load_test_request(test_data)
                
                if result:
                    self.total_requests += 1
                    self.response_times_all.append(result['response_time_ms'])
                    
                    if not result['success']:
                        self.total_errors += 1
                        
                self.active_threads -= 1
                
                # Think time
                time.sleep(self.think_time_var.get())
                
            except Exception as e:
                self.active_threads -= 1
                self.total_errors += 1
                
    def get_test_data(self, user_id):
        """Get test data for a user (from CSV or default)"""
        if self.use_csv_data_var.get() and self.csv_file_var.get():
            return self.get_csv_data(user_id)
        else:
            return {'url': self.url_var.get()}
            
    def get_csv_data(self, user_id):
        """Get data from CSV file for parameterization"""
        try:
            import csv
            filename = self.csv_file_var.get()
            
            with open(filename, 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                rows = list(reader)
                
                if rows:
                    # Cycle through rows based on user_id
                    row = rows[user_id % len(rows)]
                    row['url'] = self.url_var.get()  # Always use main URL
                    return row
                    
        except Exception as e:
            self.log_status(f"CSV read error: {str(e)}")
            
        return {'url': self.url_var.get()}
        
    def perform_load_test_request(self, test_data):
        """Perform a single request for load testing"""
        try:
            url = test_data.get('url', self.url_var.get())
            
            # Use parsed cURL data if available
            if self.parsed_curl_data and self.parsed_curl_data.get('url') == url:
                return self.test_curl_based_response(url, self.timeout_var.get())
            else:
                return self.test_http_response(url, self.timeout_var.get())
                
        except Exception as e:
            return {
                'url': url,
                'response_time_ms': -1,
                'status_code': 'Error',
                'success': False,
                'error': str(e)
            }
            
    def stop_load_test(self):
        """Stop the load test"""
        self.is_load_testing = False
        self.start_load_btn.config(state=tk.NORMAL)
        self.stop_load_btn.config(state=tk.DISABLED)
        self.load_progress_var.set(100)
        self.log_status("Load test stopped")
        
    def update_metrics_loop(self):
        """Update real-time metrics during load testing"""
        while self.is_load_testing:
            try:
                self.update_real_time_metrics()
                time.sleep(1)  # Update every second
            except:
                break
                
    def update_real_time_metrics(self):
        """Update the real-time metrics display"""
        if not self.is_load_testing:
            return
            
        # Calculate throughput
        elapsed_time = time.time() - self.test_start_time
        throughput = self.total_requests / max(elapsed_time, 1)
        
        # Calculate error rate
        error_rate = (self.total_errors / max(self.total_requests, 1)) * 100
        
        # Update labels
        self.active_threads_label.config(text=str(self.active_threads))
        self.throughput_label.config(text=f"{throughput:.2f}")
        self.error_rate_label.config(text=f"{error_rate:.1f}%")
        self.total_requests_label.config(text=str(self.total_requests))
        
        # Update dashboard if auto-refresh is enabled
        if self.dashboard_auto_refresh_var.get():
            self.refresh_dashboard()
            
    def test_api_call(self):
        """Test API call with custom method and body"""
        endpoint = self.api_endpoint_var.get().strip()
        if not endpoint:
            messagebox.showerror("Error", "Please enter an API endpoint")
            return
            
        method = self.api_method_var.get()
        body = self.api_body_text.get(1.0, tk.END).strip()
        headers_text = self.api_headers_text.get(1.0, tk.END).strip()
        
        # Parse headers
        headers = {}
        for line in headers_text.split('\n'):
            if ':' in line:
                key, value = line.split(':', 1)
                headers[key.strip()] = value.strip()
                
        try:
            start_time = time.time()
            
            if method in ['POST', 'PUT', 'PATCH'] and body:
                response = requests.request(method, endpoint, headers=headers, data=body, timeout=30)
            else:
                response = requests.request(method, endpoint, headers=headers, timeout=30)
                
            end_time = time.time()
            response_time = (end_time - start_time) * 1000
            
            messagebox.showinfo("API Test Result", 
                              f"Method: {method}\n"
                              f"Status: {response.status_code}\n"
                              f"Response Time: {response_time:.2f} ms\n"
                              f"Content Length: {len(response.content)} bytes")
                              
        except Exception as e:
            messagebox.showerror("API Test Failed", f"Error: {str(e)}")
            
    def validate_json(self):
        """Validate JSON in the request body"""
        body = self.api_body_text.get(1.0, tk.END).strip()
        if not body:
            messagebox.showinfo("JSON Validation", "No JSON to validate")
            return
            
        try:
            json.loads(body)
            messagebox.showinfo("JSON Validation", "✅ Valid JSON")
        except json.JSONDecodeError as e:
            messagebox.showerror("JSON Validation", f"❌ Invalid JSON:\n{str(e)}")
            
    def load_api_from_curl(self):
        """Load API configuration from parsed cURL data"""
        if not self.parsed_curl_data:
            messagebox.showwarning("Warning", "No cURL data available. Please parse a cURL command first.")
            return
            
        data = self.parsed_curl_data
        
        self.api_endpoint_var.set(data.get('url', ''))
        self.api_method_var.set(data.get('method', 'GET'))
        
        # Set headers
        headers_text = ""
        for key, value in data.get('headers', {}).items():
            headers_text += f"{key}: {value}\n"
        
        self.api_headers_text.delete(1.0, tk.END)
        self.api_headers_text.insert(tk.END, headers_text)
        
        # Set body if it's JSON
        if data.get('data'):
            try:
                # Try to parse as JSON
                parsed_json = json.loads(data['data'])
                formatted_json = json.dumps(parsed_json, indent=2)
                self.api_body_text.delete(1.0, tk.END)
                self.api_body_text.insert(tk.END, formatted_json)
            except:
                # Not JSON, just set as text
                self.api_body_text.delete(1.0, tk.END)
                self.api_body_text.insert(tk.END, data['data'])
                
        messagebox.showinfo("Success", "API configuration loaded from cURL data")
        
    def init_dashboard_charts(self):
        """Initialize dashboard charts"""
        # Chart 1: Throughput over time
        self.dash_ax1.set_title('Throughput (req/s)')
        self.dash_ax1.set_xlabel('Time')
        self.dash_ax1.set_ylabel('Requests/Second')
        self.dash_ax1.grid(True, alpha=0.3)
        
        # Chart 2: Response time distribution
        self.dash_ax2.set_title('Response Time Distribution')
        self.dash_ax2.set_xlabel('Response Time (ms)')
        self.dash_ax2.set_ylabel('Frequency')
        self.dash_ax2.grid(True, alpha=0.3)
        
        # Chart 3: Active threads
        self.dash_ax3.set_title('Active Threads')
        self.dash_ax3.set_xlabel('Time')
        self.dash_ax3.set_ylabel('Thread Count')
        self.dash_ax3.grid(True, alpha=0.3)
        
        # Chart 4: Error rate
        self.dash_ax4.set_title('Error Rate (%)')
        self.dash_ax4.set_xlabel('Time')
        self.dash_ax4.set_ylabel('Error Rate')
        self.dash_ax4.grid(True, alpha=0.3)
        
        self.dashboard_canvas.draw()
        
    def refresh_dashboard(self):
        """Refresh the dashboard with current data"""
        if not self.is_load_testing and not self.response_times_all:
            return
            
        # Clear previous plots
        for ax in [self.dash_ax1, self.dash_ax2, self.dash_ax3, self.dash_ax4]:
            ax.clear()
            
        # Recreate charts with current data
        self.init_dashboard_charts()
        
        if self.response_times_all:
            # Update response time distribution
            self.dash_ax2.hist(self.response_times_all, bins=20, alpha=0.7, color='blue')
            self.dash_ax2.set_title(f'Response Time Distribution (n={len(self.response_times_all)})')
            
        # Update throughput if we have data
        if hasattr(self, 'throughput_data') and self.throughput_data:
            times = list(range(len(self.throughput_data)))
            self.dash_ax1.plot(times, self.throughput_data, 'g-', linewidth=2)
            
        self.dashboard_canvas.draw()
        
    def export_dashboard(self):
        """Export dashboard as image"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                self.dashboard_fig.savefig(filename, dpi=300, bbox_inches='tight')
                messagebox.showinfo("Success", f"Dashboard exported to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export dashboard: {str(e)}")
        
    def parse_curl_command(self):
        """Parse the cURL command and extract URL, headers, and data"""
        curl_command = self.curl_text.get(1.0, tk.END).strip()
        
        if not curl_command:
            messagebox.showerror("Error", "Please enter a cURL command")
            return
            
        try:
            import shlex
            import urllib.parse
            
            # Clean up the command - remove line breaks and normalize
            curl_command = curl_command.replace('\\\n', ' ').replace('^\n', ' ').replace('\n', ' ')
            curl_command = ' '.join(curl_command.split())
            
            # Handle Windows caret escaping
            curl_command = curl_command.replace('^"', '"').replace('^&', '&').replace('^^', '^')
            
            # Split the command but handle quoted strings properly
            try:
                parts = shlex.split(curl_command, posix=False)
            except:
                # Fallback for complex escaping
                parts = curl_command.split()
            
            parsed_data = {
                'url': '',
                'method': 'GET',
                'headers': {},
                'data': '',
                'params': {}
            }
            
            i = 0
            while i < len(parts):
                part = parts[i].strip('"').strip("'")
                
                if part == 'curl' or part.endswith('curl'):
                    i += 1
                    continue
                    
                elif part.startswith('http'):
                    parsed_data['url'] = part.strip('"').strip("'")
                    
                elif part == '-H' and i + 1 < len(parts):
                    header = parts[i + 1].strip('"').strip("'")
                    if ':' in header:
                        key, value = header.split(':', 1)
                        parsed_data['headers'][key.strip()] = value.strip()
                    i += 1
                    
                elif part == '--data-raw' and i + 1 < len(parts):
                    parsed_data['data'] = parts[i + 1].strip('"').strip("'")
                    parsed_data['method'] = 'POST'
                    i += 1
                    
                elif part == '-d' or part == '--data' and i + 1 < len(parts):
                    parsed_data['data'] = parts[i + 1].strip('"').strip("'")
                    parsed_data['method'] = 'POST'
                    i += 1
                    
                elif part == '-X' and i + 1 < len(parts):
                    parsed_data['method'] = parts[i + 1].strip('"').strip("'").upper()
                    i += 1
                    
                i += 1
            
            self.parsed_curl_data = parsed_data
            
            # Display parsed information
            self.display_parsed_curl_info()
            
            # Enable test button
            self.test_curl_btn.config(state=tk.NORMAL)
            
            # Update URL in main test tab
            if parsed_data['url']:
                self.url_var.set(parsed_data['url'])
            
            messagebox.showinfo("Success", "cURL command parsed successfully!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to parse cURL command: {str(e)}")
            print(f"Parse error: {e}")  # Debug info
            
    def display_parsed_curl_info(self):
        """Display the parsed cURL information"""
        data = self.parsed_curl_data
        
        info_text = f"""
📍 URL: {data.get('url', 'Not found')}
🔧 Method: {data.get('method', 'GET')}

📋 Headers ({len(data.get('headers', {}))} found):
"""
        
        for key, value in data.get('headers', {}).items():
            info_text += f"  • {key}: {value[:100]}{'...' if len(value) > 100 else ''}\n"
        
        if data.get('data'):
            info_text += f"\n📦 POST Data:\n  {data['data'][:500]}{'...' if len(data['data']) > 500 else ''}\n"
        
        # Analyze the data for credentials
        if data.get('data'):
            if 'login=' in data['data'] or 'username=' in data['data']:
                info_text += "\n🔐 Detected login credentials in POST data"
            if 'passwd=' in data['data'] or 'password=' in data['data']:
                info_text += "\n🔑 Detected password field in POST data"
        
        info_text += f"\n\n✅ Ready for performance testing!"
        
        self.curl_info_text.config(state=tk.NORMAL)
        self.curl_info_text.delete(1.0, tk.END)
        self.curl_info_text.insert(tk.END, info_text)
        self.curl_info_text.config(state=tk.DISABLED)
        
    def clear_curl_text(self):
        """Clear the cURL text area"""
        self.curl_text.delete(1.0, tk.END)
        self.curl_info_text.config(state=tk.NORMAL)
        self.curl_info_text.delete(1.0, tk.END)
        self.curl_info_text.config(state=tk.DISABLED)
        self.test_curl_btn.config(state=tk.DISABLED)
        self.parsed_curl_data = {}
        
    def update_curl_credentials(self):
        """Update credentials in the cURL command"""
        username = self.curl_username_var.get()
        password = self.curl_password_var.get()
        
        current_text = self.curl_text.get(1.0, tk.END)
        
        # Update username and password in the text
        updated_text = current_text.replace('YOUR_USERNAME', username)
        updated_text = updated_text.replace('YOUR_PASSWORD', password)
        
        self.curl_text.delete(1.0, tk.END)
        self.curl_text.insert(tk.END, updated_text)
        
        messagebox.showinfo("Success", "Credentials updated in cURL command")
        
    def test_curl_request(self):
        """Test the parsed cURL request"""
        if not self.parsed_curl_data:
            messagebox.showerror("Error", "Please parse a cURL command first")
            return
            
        try:
            data = self.parsed_curl_data
            
            self.curl_info_text.config(state=tk.NORMAL)
            self.curl_info_text.insert(tk.END, f"\n\n🧪 Testing request at {datetime.now().strftime('%H:%M:%S')}...\n")
            self.curl_info_text.config(state=tk.DISABLED)
            self.curl_info_text.see(tk.END)
            self.root.update()
            
            # Perform the request
            start_time = time.time()
            
            if data['method'] == 'POST':
                response = requests.post(
                    data['url'],
                    headers=data['headers'],
                    data=data['data'],
                    timeout=self.timeout_var.get(),
                    verify=self.verify_ssl_var.get()
                )
            else:
                response = requests.get(
                    data['url'],
                    headers=data['headers'],
                    params=data.get('params', {}),
                    timeout=self.timeout_var.get(),
                    verify=self.verify_ssl_var.get()
                )
            
            end_time = time.time()
            response_time = (end_time - start_time) * 1000
            
            # Display results
            result_text = f"""
✅ Request completed!
⏱️  Response Time: {response_time:.2f} ms
📊 Status Code: {response.status_code}
📏 Content Length: {len(response.content)} bytes
🔗 Final URL: {response.url}

📋 Response Headers:
"""
            
            for key, value in response.headers.items():
                result_text += f"  • {key}: {value[:100]}{'...' if len(value) > 100 else ''}\n"
            
            if len(response.text) > 0:
                result_text += f"\n📄 Response Preview:\n{response.text[:300]}{'...' if len(response.text) > 300 else ''}"
            
            self.curl_info_text.config(state=tk.NORMAL)
            self.curl_info_text.insert(tk.END, result_text)
            self.curl_info_text.config(state=tk.DISABLED)
            self.curl_info_text.see(tk.END)
            
            messagebox.showinfo("Test Complete", f"Request completed!\nResponse Time: {response_time:.2f} ms\nStatus Code: {response.status_code}")
            
        except Exception as e:
            error_msg = f"❌ Request failed: {str(e)}"
            self.curl_info_text.config(state=tk.NORMAL)
            self.curl_info_text.insert(tk.END, f"\n{error_msg}\n")
            self.curl_info_text.config(state=tk.DISABLED)
            messagebox.showerror("Test Failed", f"Request failed: {str(e)}")
        
    def toggle_auth_controls(self):
        """Enable/disable authentication controls based on checkbox"""
        state = tk.NORMAL if self.use_auth_var.get() else tk.DISABLED
        
        for widget in self.login_config_frame.winfo_children():
            if isinstance(widget, (ttk.Entry, ttk.Combobox)):
                widget.config(state=state)
        
        for widget in self.auth_frame.winfo_children():
            if hasattr(widget, 'winfo_children'):
                for child in widget.winfo_children():
                    if isinstance(child, (ttk.Entry, ttk.Combobox)):
                        child.config(state=state)
        
        # Enable/disable buttons
        self.test_login_btn.config(state=state)
        self.clear_session_btn.config(state=state)
        
    def log_auth_status(self, message):
        """Add message to authentication status log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.auth_status_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.auth_status_text.see(tk.END)
        self.root.update()
        
    def test_login(self):
        """Test the login functionality"""
        if not self.use_auth_var.get():
            return
            
        login_url = self.login_url_var.get().strip()
        username = self.username_var.get().strip()
        password = self.password_var.get().strip()
        
        if not all([login_url, username, password]):
            messagebox.showerror("Error", "Please fill in all login fields")
            return
            
        if not login_url.startswith(('http://', 'https://')):
            login_url = 'https://' + login_url
            self.login_url_var.set(login_url)
        
        self.log_auth_status(f"Testing login to: {login_url}")
        
        try:
            # Perform login
            success = self.perform_login()
            
            if success:
                self.log_auth_status("✅ Login successful! Session established.")
                messagebox.showinfo("Success", "Login test successful!")
            else:
                self.log_auth_status("❌ Login failed. Please check credentials.")
                messagebox.showerror("Error", "Login test failed. Please check your credentials.")
                
        except Exception as e:
            error_msg = f"Login test error: {str(e)}"
            self.log_auth_status(f"❌ {error_msg}")
            messagebox.showerror("Error", error_msg)
            
    def perform_login(self):
        """Perform the actual login process"""
        login_url = self.login_url_var.get()
        username = self.username_var.get()
        password = self.password_var.get()
        method = self.login_method_var.get()
        username_field = self.username_field_var.get()
        password_field = self.password_field_var.get()
        
        try:
            # Set headers
            headers = {'User-Agent': self.user_agent_var.get()}
            self.session.headers.update(headers)
            
            # First, get the login page to extract any CSRF tokens or hidden fields
            self.log_auth_status("Getting login page...")
            login_page = self.session.get(login_url, timeout=self.timeout_var.get())
            
            # Basic form data
            login_data = {
                username_field: username,
                password_field: password
            }
            
            # Try to extract CSRF token or other hidden fields (basic implementation)
            from urllib.parse import urljoin
            import re
            
            # Look for common CSRF token patterns
            csrf_patterns = [
                r'<input[^>]*name=["\']_token["\'][^>]*value=["\']([^"\']*)["\']',
                r'<input[^>]*name=["\']csrf_token["\'][^>]*value=["\']([^"\']*)["\']',
                r'<input[^>]*name=["\']authenticity_token["\'][^>]*value=["\']([^"\']*)["\']',
                r'<meta[^>]*name=["\']csrf-token["\'][^>]*content=["\']([^"\']*)["\']'
            ]
            
            for pattern in csrf_patterns:
                match = re.search(pattern, login_page.text, re.IGNORECASE)
                if match:
                    csrf_token = match.group(1)
                    # Try common CSRF field names
                    for csrf_field in ['_token', 'csrf_token', 'authenticity_token', '_csrf']:
                        if csrf_field not in login_data:
                            login_data[csrf_field] = csrf_token
                            self.log_auth_status(f"Found CSRF token: {csrf_field}")
                            break
                    break
            
            # Perform login
            self.log_auth_status(f"Attempting login with {method} method...")
            
            if method.upper() == "POST":
                response = self.session.post(login_url, data=login_data, 
                                           timeout=self.timeout_var.get(),
                                           allow_redirects=True)
            else:
                response = self.session.get(login_url, params=login_data, 
                                          timeout=self.timeout_var.get(),
                                          allow_redirects=True)
            
            # Check if login was successful
            # Common indicators of successful login:
            success_indicators = [
                'dashboard', 'welcome', 'logout', 'profile', 'account',
                'signed in', 'logged in', 'welcome back'
            ]
            
            failure_indicators = [
                'invalid', 'incorrect', 'failed', 'error', 'wrong',
                'login', 'sign in', 'authentication failed'
            ]
            
            response_text_lower = response.text.lower()
            
            # Check for success indicators
            has_success = any(indicator in response_text_lower for indicator in success_indicators)
            has_failure = any(indicator in response_text_lower for indicator in failure_indicators)
            
            # Also check status code and URL changes
            status_ok = response.status_code in [200, 302, 301]
            url_changed = response.url != login_url
            
            # Determine success
            if status_ok and (has_success or (url_changed and not has_failure)):
                self.log_auth_status(f"Login appears successful (Status: {response.status_code})")
                self.log_auth_status(f"Final URL: {response.url}")
                return True
            else:
                self.log_auth_status(f"Login appears to have failed (Status: {response.status_code})")
                if has_failure:
                    self.log_auth_status("Found failure indicators in response")
                return False
                
        except Exception as e:
            self.log_auth_status(f"Login error: {str(e)}")
            return False
            
    def clear_session(self):
        """Clear the current session"""
        self.session = requests.Session()
        self.log_auth_status("Session cleared - starting fresh")
        messagebox.showinfo("Info", "Session cleared successfully")
        
    def test_http_response(self, url, timeout):
        """Test HTTP response time"""
        try:
            # Check if we have parsed cURL data and use it for the request
            if self.parsed_curl_data and self.parsed_curl_data.get('url') == url:
                return self.test_curl_based_response(url, timeout)
            
            # Standard HTTP testing
            # Check if authentication is enabled and perform login if needed
            if self.use_auth_var.get():
                # Use the authenticated session
                session = self.session
                # Ensure we're logged in
                if not hasattr(self, '_login_performed') or not self._login_performed:
                    self.log_status("Performing authentication...")
                    if self.perform_login():
                        self._login_performed = True
                        self.log_status("Authentication successful")
                    else:
                        self.log_status("Authentication failed - testing without auth")
                        session = requests.Session()
                        session.headers.update({'User-Agent': self.user_agent_var.get()})
            else:
                # Use a fresh session for non-authenticated requests
                session = requests.Session()
                session.headers.update({'User-Agent': self.user_agent_var.get()})
            
            start_time = time.time()
            response = session.get(
                url, 
                timeout=timeout,
                allow_redirects=self.follow_redirects_var.get(),
                verify=self.verify_ssl_var.get()
            )
            end_time = time.time()
            
            response_time = (end_time - start_time) * 1000  # Convert to milliseconds
            
            return {
                'url': url,
                'response_time_ms': round(response_time, 2),
                'status_code': response.status_code,
                'content_length': len(response.content),
                'timestamp': datetime.now().isoformat(),
                'success': response.status_code < 400
            }
            
        except requests.exceptions.RequestException as e:
            self.log_status(f"Request failed: {str(e)}")
            return {
                'url': url,
                'response_time_ms': -1,
                'status_code': 'Error',
                'content_length': 0,
                'timestamp': datetime.now().isoformat(),
                'success': False,
                'error': str(e)
            }
    
    def test_curl_based_response(self, url, timeout):
        """Test HTTP response time using parsed cURL data"""
        try:
            data = self.parsed_curl_data
            
            start_time = time.time()
            
            if data['method'] == 'POST':
                response = requests.post(
                    data['url'],
                    headers=data['headers'],
                    data=data['data'],
                    timeout=timeout,
                    verify=self.verify_ssl_var.get(),
                    allow_redirects=self.follow_redirects_var.get()
                )
            else:
                response = requests.get(
                    data['url'],
                    headers=data['headers'],
                    params=data.get('params', {}),
                    timeout=timeout,
                    verify=self.verify_ssl_var.get(),
                    allow_redirects=self.follow_redirects_var.get()
                )
            
            end_time = time.time()
            response_time = (end_time - start_time) * 1000  # Convert to milliseconds
            
            return {
                'url': url,
                'response_time_ms': round(response_time, 2),
                'status_code': response.status_code,
                'content_length': len(response.content),
                'timestamp': datetime.now().isoformat(),
                'success': response.status_code < 400,
                'method': data['method']
            }
            
        except requests.exceptions.RequestException as e:
            self.log_status(f"cURL-based request failed: {str(e)}")
            return {
                'url': url,
                'response_time_ms': -1,
                'status_code': 'Error',
                'content_length': 0,
                'timestamp': datetime.now().isoformat(),
                'success': False,
                'error': str(e),
                'method': self.parsed_curl_data.get('method', 'Unknown')
            }
    
    def update_results_display(self, result, test_num):
        """Update the results display with new test result"""
        # Add to tree view
        self.results_tree.insert('', tk.END, values=(
            test_num,
            result['response_time_ms'],
            result['status_code'],
            result['content_length'],
            result['timestamp'].split('T')[1][:8]  # Show only time part
        ))
        
        # Update quick metrics
        self.update_quick_metrics()
        
    def update_quick_metrics(self):
        """Update quick metrics display"""
        if not self.test_results:
            return
            
        successful_tests = [r for r in self.test_results if r['success'] and r['response_time_ms'] > 0]
        
        if successful_tests:
            response_times = [r['response_time_ms'] for r in successful_tests]
            avg_time = statistics.mean(response_times)
            min_time = min(response_times)
            max_time = max(response_times)
            
            self.avg_response_label.config(text=f"Avg Response Time: {avg_time:.2f}ms")
            self.min_response_label.config(text=f"Min: {min_time:.2f}ms")
            self.max_response_label.config(text=f"Max: {max_time:.2f}ms")
        
        success_rate = (len(successful_tests) / len(self.test_results)) * 100
        self.success_rate_label.config(text=f"Success Rate: {success_rate:.1f}%")
        
    def clear_results_display(self):
        """Clear all results displays"""
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
            
        self.avg_response_label.config(text="Avg Response Time: --")
        self.min_response_label.config(text="Min: --")
        self.max_response_label.config(text="Max: --")
        self.success_rate_label.config(text="Success Rate: --")
        
    def stop_test(self):
        """Stop the current test"""
        self.is_testing = False
        self.finish_testing()
        self.log_status("Test stopped by user")
        
    def finish_testing(self):
        """Finish testing and update UI"""
        self.is_testing = False
        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self.progress_var.set(100)
        
        if self.test_results:
            self.log_status(f"Testing completed. {len(self.test_results)} tests performed.")
            self.update_analytics_charts()
        else:
            self.log_status("No test results to display.")
            
    def clear_results(self):
        """Clear all test results"""
        self.test_results.clear()
        self.clear_results_display()
        self.status_text.delete(1.0, tk.END)
        self.progress_var.set(0)
        
        # Clear charts
        for ax in [self.ax1, self.ax2, self.ax3, self.ax4]:
            ax.clear()
        self.canvas.draw()
        
        self.log_status("Results cleared")
        
    def update_analytics_charts(self):
        """Update the analytics charts with current results"""
        if not self.test_results:
            return
            
        successful_tests = [r for r in self.test_results if r['success'] and r['response_time_ms'] > 0]
        
        if not successful_tests:
            return
            
        # Clear previous plots
        for ax in [self.ax1, self.ax2, self.ax3, self.ax4]:
            ax.clear()
        
        # Chart 1: Response Time Over Time
        response_times = [r['response_time_ms'] for r in successful_tests]
        test_numbers = list(range(1, len(response_times) + 1))
        
        self.ax1.plot(test_numbers, response_times, 'b-o', markersize=4)
        self.ax1.set_title('Response Time Over Tests')
        self.ax1.set_xlabel('Test Number')
        self.ax1.set_ylabel('Response Time (ms)')
        self.ax1.grid(True, alpha=0.3)
        
        # Chart 2: Response Time Distribution
        self.ax2.hist(response_times, bins=min(10, len(response_times)), alpha=0.7, color='green')
        self.ax2.set_title('Response Time Distribution')
        self.ax2.set_xlabel('Response Time (ms)')
        self.ax2.set_ylabel('Frequency')
        self.ax2.grid(True, alpha=0.3)
        
        # Chart 3: Success Rate Pie Chart
        successful_count = len(successful_tests)
        failed_count = len(self.test_results) - successful_count
        
        if failed_count > 0:
            labels = ['Successful', 'Failed']
            sizes = [successful_count, failed_count]
            colors = ['green', 'red']
            self.ax3.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
        else:
            self.ax3.pie([100], labels=['Successful'], colors=['green'], autopct='%1.1f%%')
        self.ax3.set_title('Test Success Rate')
        
        # Chart 4: Performance Statistics
        if len(response_times) > 1:
            stats = {
                'Mean': statistics.mean(response_times),
                'Median': statistics.median(response_times),
                'Min': min(response_times),
                'Max': max(response_times)
            }
            
            bars = self.ax4.bar(stats.keys(), stats.values(), color=['blue', 'orange', 'green', 'red'])
            self.ax4.set_title('Performance Statistics')
            self.ax4.set_ylabel('Response Time (ms)')
            
            # Add value labels on bars
            for bar, value in zip(bars, stats.values()):
                height = bar.get_height()
                self.ax4.text(bar.get_x() + bar.get_width()/2., height + max(stats.values())*0.01,
                             f'{value:.1f}', ha='center', va='bottom', fontsize=8)
        
        plt.tight_layout()
        self.canvas.draw()
        
    def export_csv(self):
        """Export results to CSV file"""
        if not self.test_results:
            messagebox.showwarning("Warning", "No test results to export")
            return
            
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                    fieldnames = ['test_number', 'url', 'response_time_ms', 'status_code', 
                                'content_length', 'timestamp', 'success']
                    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                    
                    writer.writeheader()
                    for i, result in enumerate(self.test_results, 1):
                        row = result.copy()
                        row['test_number'] = i
                        writer.writerow(row)
                
                messagebox.showinfo("Success", f"Results exported to {filename}")
                self.log_status(f"Results exported to CSV: {filename}")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export CSV: {str(e)}")
                
    def export_json(self):
        """Export results to JSON file"""
        if not self.test_results:
            messagebox.showwarning("Warning", "No test results to export")
            return
            
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                export_data = {
                    'test_configuration': {
                        'url': self.url_var.get(),
                        'test_count': self.test_count_var.get(),
                        'timeout': self.timeout_var.get(),
                        'user_agent': self.user_agent_var.get(),
                        'export_timestamp': datetime.now().isoformat()
                    },
                    'results': self.test_results
                }
                
                with open(filename, 'w', encoding='utf-8') as jsonfile:
                    json.dump(export_data, jsonfile, indent=2)
                
                messagebox.showinfo("Success", f"Results exported to {filename}")
                self.log_status(f"Results exported to JSON: {filename}")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export JSON: {str(e)}")
                
    def generate_report(self):
        """Generate a comprehensive HTML report"""
        if not self.test_results:
            messagebox.showwarning("Warning", "No test results to generate report")
            return
            
        filename = filedialog.asksaveasfilename(
            defaultextension=".html",
            filetypes=[("HTML files", "*.html"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                successful_tests = [r for r in self.test_results if r['success'] and r['response_time_ms'] > 0]
                
                if successful_tests:
                    response_times = [r['response_time_ms'] for r in successful_tests]
                    avg_time = statistics.mean(response_times)
                    min_time = min(response_times)
                    max_time = max(response_times)
                    median_time = statistics.median(response_times)
                    success_rate = (len(successful_tests) / len(self.test_results)) * 100
                else:
                    avg_time = min_time = max_time = median_time = 0
                    success_rate = 0
                
                html_content = f"""
                <!DOCTYPE html>
                <html>
                <head>
                    <title>Web Performance Report</title>
                    <style>
                        body {{ font-family: Arial, sans-serif; margin: 20px; }}
                        .header {{ background-color: #f0f8ff; padding: 20px; border-radius: 5px; }}
                        .metrics {{ display: flex; justify-content: space-around; margin: 20px 0; }}
                        .metric {{ text-align: center; padding: 15px; background-color: #f9f9f9; border-radius: 5px; }}
                        .metric h3 {{ margin: 0; color: #333; }}
                        .metric p {{ margin: 5px 0; font-size: 24px; font-weight: bold; color: #007acc; }}
                        table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
                        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
                        th {{ background-color: #f2f2f2; }}
                        .success {{ color: green; }}
                        .failure {{ color: red; }}
                    </style>
                </head>
                <body>
                    <div class="header">
                        <h1>Web Performance Test Report</h1>
                        <p><strong>URL:</strong> {self.url_var.get()}</p>
                        <p><strong>Test Date:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                        <p><strong>Total Tests:</strong> {len(self.test_results)}</p>
                    </div>
                    
                    <div class="metrics">
                        <div class="metric">
                            <h3>Average Response Time</h3>
                            <p>{avg_time:.2f} ms</p>
                        </div>
                        <div class="metric">
                            <h3>Min Response Time</h3>
                            <p>{min_time:.2f} ms</p>
                        </div>
                        <div class="metric">
                            <h3>Max Response Time</h3>
                            <p>{max_time:.2f} ms</p>
                        </div>
                        <div class="metric">
                            <h3>Success Rate</h3>
                            <p>{success_rate:.1f}%</p>
                        </div>
                    </div>
                    
                    <h2>Detailed Results</h2>
                    <table>
                        <tr>
                            <th>Test #</th>
                            <th>Response Time (ms)</th>
                            <th>Status Code</th>
                            <th>Content Length</th>
                            <th>Timestamp</th>
                            <th>Status</th>
                        </tr>
                """
                
                for i, result in enumerate(self.test_results, 1):
                    status_class = "success" if result['success'] else "failure"
                    status_text = "Success" if result['success'] else "Failed"
                    
                    html_content += f"""
                        <tr>
                            <td>{i}</td>
                            <td>{result['response_time_ms']}</td>
                            <td>{result['status_code']}</td>
                            <td>{result['content_length']}</td>
                            <td>{result['timestamp']}</td>
                            <td class="{status_class}">{status_text}</td>
                        </tr>
                    """
                
                html_content += """
                    </table>
                </body>
                </html>
                """
                
                with open(filename, 'w', encoding='utf-8') as htmlfile:
                    htmlfile.write(html_content)
                
                messagebox.showinfo("Success", f"Report generated: {filename}")
                self.log_status(f"HTML report generated: {filename}")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to generate report: {str(e)}")

def main():
    root = tk.Tk()
    
    # Configure style
    style = ttk.Style()
    style.theme_use('clam')
    
    app = WebPerformanceTool(root)
    root.mainloop()

if __name__ == "__main__":
    main()
