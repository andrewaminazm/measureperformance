# 📚 Web Performance Testing Tool - Complete User Manual

## 🎯 Table of Contents
1. [Getting Started](#getting-started)
2. [Basic Performance Testing](#basic-performance-testing)
3. [Authentication Setup](#authentication-setup)
4. [Load Testing (Advanced)](#load-testing-advanced)
5. [cURL Import](#curl-import)
6. [API Testing](#api-testing)
7. [Real-time Dashboard](#real-time-dashboard)
8. [Results & Analytics](#results--analytics)
9. [Settings & Configuration](#settings--configuration)
10. [Practical Scenarios](#practical-scenarios)
11. [Troubleshooting](#troubleshooting)
12. [Advanced Tips](#advanced-tips)

---

## 🚀 Getting Started

### Installation
1. **Install Python 3.7+**
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the application:**
   ```bash
   python performance.py
   ```

### First Launch
- The tool opens with 7 main tabs
- Start with "Performance Test" tab for basic testing
- Each tab has specific functionality for different testing needs

---

## 📊 Basic Performance Testing

### Tab: Performance Test

#### URL Configuration
**Purpose:** Set up the target website for testing

**Fields:**
- **Website URL:** Enter the URL you want to test
  - ✅ Supports: `google.com`, `https://example.com`, `http://localhost:8080`
  - ❌ Auto-adds `https://` if missing

**Example:**
```
URL: https://wosol.gosi.gov.sa/nf/auth/doAuthentication.do
```

#### Test Configuration
**Purpose:** Configure how many tests to run and timeout settings

**Fields:**
- **Number of Tests:** 1-20 (default: 5)
- **Timeout (seconds):** 5-120 (default: 30)

**Recommended Settings:**
- **Quick Test:** 3 tests, 10s timeout
- **Thorough Test:** 10 tests, 30s timeout
- **Stress Test:** 20 tests, 60s timeout

#### Test Controls
**Buttons:**
- **Start Performance Test:** Begin testing
- **Stop Test:** Abort current test
- **Clear Results:** Reset all data

**Progress Bar:** Shows test completion percentage

#### Quick Results Display
**Real-time Metrics:**
- **Average Response Time:** Mean of all successful tests
- **Min/Max Times:** Fastest and slowest responses
- **Success Rate:** Percentage of successful requests

**Results Table:** Shows detailed data for each test

### 🎯 Scenario 1: Basic Website Performance Test

**Goal:** Test your company website's response time

**Steps:**
1. **Open Performance Test tab**
2. **Enter URL:** `https://yourcompany.com`
3. **Set Tests:** 5 tests
4. **Set Timeout:** 30 seconds
5. **Click "Start Performance Test"**
6. **Monitor results** in real-time
7. **Check Quick Results** for average response time

**Expected Results:**
- Response times under 2000ms = Good
- Response times 2000-5000ms = Acceptable
- Response times over 5000ms = Poor

---

## 🔐 Authentication Setup

### Tab: Authentication

#### When to Use Authentication
- Testing login pages
- Accessing protected areas
- Session-based applications
- User dashboard performance

#### Authentication Settings
**Enable Authentication Checkbox:**
- ✅ Check to enable login functionality
- Controls become active when enabled

#### Login Configuration
**Fields:**
- **Login URL:** The login page endpoint
- **Username:** Your login username
- **Password:** Your login password (masked)
- **Login Method:** POST or GET (usually POST)

#### Form Field Configuration
**Purpose:** Match your website's form field names

**Fields:**
- **Username Field Name:** Default: "username"
  - Common alternatives: "email", "login", "user", "log"
- **Password Field Name:** Default: "password"
  - Common alternatives: "passwd", "pwd", "pass"

#### Authentication Controls
**Buttons:**
- **Test Login:** Verify credentials work
- **Clear Session:** Reset authentication state

**Authentication Status Log:** Shows detailed login process

### 🎯 Scenario 2: Testing Protected Dashboard Performance

**Goal:** Test performance of a user dashboard after login

**Steps:**
1. **Go to Authentication tab**
2. **Check "Enable Authentication"**
3. **Configure Login:**
   - Login URL: `https://yoursite.com/login`
   - Username: `your_username`
   - Password: `your_password`
   - Method: POST
4. **Set Field Names:**
   - Username field: `email` (if your site uses email)
   - Password field: `password`
5. **Click "Test Login"** to verify
6. **Go to Performance Test tab**
7. **Enter protected URL:** `https://yoursite.com/dashboard`
8. **Start Performance Test**

**Expected Behavior:**
- Tool automatically logs in before testing
- Tests run on authenticated pages
- Session maintained across tests

#### WordPress Example
```
Login URL: https://yoursite.com/wp-login.php
Username Field: log
Password Field: pwd
Method: POST
```

#### Custom Application Example
```
Login URL: https://app.yourcompany.com/api/auth/login
Username Field: username
Password Field: password
Method: POST
```

---

## ⚡ Load Testing (Advanced)

### Tab: Load Testing

#### Thread Group Configuration
**Purpose:** Simulate multiple concurrent users

**Fields:**
- **Concurrent Users:** 1-1000 simultaneous users
- **Ramp-up Time:** Time to start all users (seconds)
- **Test Duration:** How long to run the test (seconds)
- **Think Time:** Delay between requests per user (seconds)

#### Load Patterns
**Available Patterns:**

1. **Constant Load**
   - All users start immediately
   - Steady load throughout test
   - Best for: Baseline performance testing

2. **Ramp-up**
   - Users start gradually over ramp-up time
   - Realistic load increase
   - Best for: Production-like testing

3. **Spike Test**
   - Starts with 1 user, then spikes to maximum
   - Tests sudden load increases
   - Best for: Breaking point testing

4. **Stress Test**
   - High concurrent users
   - Find system limits
   - Best for: Capacity planning

5. **Step Load**
   - Incremental user increases
   - Gradual load building
   - Best for: Performance profiling

6. **Random Load**
   - Random user patterns
   - Unpredictable load simulation
   - Best for: Chaos testing

#### Data Parameterization
**CSV Data File Support:**
- **Enable:** Check "Use CSV Data File"
- **Browse:** Select your CSV file
- **Preview:** See first 10 rows
- **Cycling:** Users automatically cycle through data

**CSV Format Example:**
```csv
username,password,department
user1,pass1,IT
user2,pass2,HR
user3,pass3,Finance
```

#### Real-time Metrics
**Live Display:**
- **Active Threads:** Current running users
- **Throughput:** Requests per second
- **Error Rate:** Percentage of failed requests
- **Total Requests:** Cumulative request count

### 🎯 Scenario 3: E-commerce Site Load Test

**Goal:** Test online store during peak traffic

**Steps:**
1. **Go to Load Testing tab**
2. **Configure Thread Group:**
   - Concurrent Users: 100
   - Ramp-up Time: 60 seconds
   - Test Duration: 300 seconds (5 minutes)
   - Think Time: 3 seconds (realistic browsing)
3. **Select Pattern:** "Ramp-up"
4. **Set Target URL:** `https://yourstore.com/products`
5. **Click "Start Load Test"**
6. **Monitor Real-time Metrics**
7. **Watch for:**
   - Throughput degradation
   - Error rate increases
   - Response time spikes

**Success Criteria:**
- Throughput > 10 req/s
- Error rate < 1%
- Response time < 3000ms

### 🎯 Scenario 4: API Endpoint Stress Test

**Goal:** Find breaking point of API endpoint

**Steps:**
1. **Configure for API testing:**
   - Concurrent Users: 200
   - Ramp-up Time: 30 seconds
   - Test Duration: 120 seconds
   - Think Time: 0.5 seconds
2. **Pattern:** "Stress Test"
3. **Target:** `https://api.yoursite.com/endpoint`
4. **Start test and monitor**
5. **Look for breaking point indicators:**
   - Sudden throughput drop
   - Error rate spike
   - Timeout increases

---

## 🔧 cURL Import

### Tab: cURL Import

#### Purpose
- Import browser requests exactly as they are
- Perfect for complex authentication flows
- Replicate exact headers and POST data
- Test AJAX and API calls

#### cURL Command Input
**Text Area:** Paste your complete cURL command
- Supports Windows caret escaping (`^`)
- Handles complex header structures
- Processes POST data automatically

#### Quick Edit Credentials
**Purpose:** Update login credentials without editing entire cURL

**Fields:**
- **Username:** Replace placeholder username
- **Password:** Replace placeholder password
- **Update cURL:** Apply changes to command

#### Parsed Information Display
**Shows extracted data:**
- URL endpoint
- HTTP method (GET/POST)
- All headers with values
- POST data content
- Detected credentials

### 🎯 Scenario 5: Testing GOSI Authentication

**Goal:** Test the provided GOSI authentication endpoint

**Steps:**
1. **Go to cURL Import tab**
2. **cURL command is pre-loaded**
3. **Update credentials:**
   - Username: Your actual GOSI username
   - Password: Your actual GOSI password
   - Click "Update cURL"
4. **Click "Parse cURL Command"**
5. **Review parsed information:**
   - Verify URL is correct
   - Check all Citrix headers are present
   - Confirm POST data format
6. **Click "Test cURL Request"**
7. **Check response:**
   - Status code 200 = Success
   - Look for authentication success indicators
8. **Go to Performance Test tab**
9. **URL auto-populated from cURL**
10. **Run performance tests**

**Expected Results:**
- Successful authentication
- Response times under 1000ms
- Proper session handling

### 🎯 Scenario 6: Complex AJAX Request Testing

**Goal:** Test a complex AJAX call with custom headers

**Steps:**
1. **Get cURL from browser:**
   - Open Developer Tools (F12)
   - Go to Network tab
   - Perform the AJAX action
   - Right-click request → Copy as cURL
2. **Paste in cURL Import tab**
3. **Parse and verify headers**
4. **Test single request first**
5. **Run load test if successful**

---

## 🌐 API Testing

### Tab: API Testing

#### REST API Testing
**Purpose:** Test REST APIs with custom methods and bodies

**HTTP Methods Supported:**
- **GET:** Retrieve data
- **POST:** Create/submit data
- **PUT:** Update entire resource
- **DELETE:** Remove resource
- **PATCH:** Partial update
- **HEAD:** Get headers only
- **OPTIONS:** Check allowed methods

#### Request Configuration
**Endpoint Field:** Full API URL
```
Examples:
https://api.yoursite.com/users
https://jsonplaceholder.typicode.com/posts
https://api.github.com/user
```

**Request Body (JSON):**
- Built-in JSON editor
- Syntax highlighting
- Automatic validation
- Pre-loaded with example

**Custom Headers:**
- One header per line
- Format: `Header-Name: value`
- Common headers pre-loaded

#### API Controls
**Buttons:**
- **Test API Call:** Single API test
- **Validate JSON:** Check JSON syntax
- **Load from cURL:** Import from cURL tab

### 🎯 Scenario 7: REST API Performance Testing

**Goal:** Test user registration API performance

**Steps:**
1. **Go to API Testing tab**
2. **Configure API call:**
   - Method: POST
   - Endpoint: `https://api.yoursite.com/register`
   - Headers:
     ```
     Content-Type: application/json
     Authorization: Bearer your_api_key
     ```
   - Body:
     ```json
     {
       "username": "testuser",
       "email": "test@example.com",
       "password": "testpass123"
     }
     ```
3. **Click "Validate JSON"** to verify syntax
4. **Click "Test API Call"** for single test
5. **If successful, go to Performance Test tab**
6. **Run multiple performance tests**

### 🎯 Scenario 8: GraphQL API Testing

**Goal:** Test GraphQL endpoint performance

**Steps:**
1. **Method:** POST
2. **Endpoint:** `https://api.yoursite.com/graphql`
3. **Headers:**
   ```
   Content-Type: application/json
   Authorization: Bearer your_token
   ```
4. **Body:**
   ```json
   {
     "query": "query GetUsers { users { id name email } }",
     "variables": {}
   }
   ```
5. **Test and performance test**

---

## 📈 Real-time Dashboard

### Tab: Live Dashboard

#### Purpose
- Monitor performance in real-time
- Visualize trends and patterns
- Export performance charts
- Auto-refresh capabilities

#### Dashboard Controls
**Auto Refresh:** Continuously update charts
**Refresh Now:** Manual chart update
**Export Dashboard:** Save charts as images

#### Dashboard Charts
**4 Real-time Charts:**

1. **Throughput Chart**
   - Requests per second over time
   - Shows load capacity trends
   - Green line indicates good performance

2. **Response Time Distribution**
   - Histogram of response times
   - Shows performance consistency
   - Narrow distribution = consistent performance

3. **Active Threads**
   - Current concurrent users
   - Shows load pattern execution
   - Helps verify load test progress

4. **Error Rate**
   - Percentage of failed requests over time
   - Red spikes indicate problems
   - Should stay near 0% for healthy systems

### 🎯 Scenario 9: Real-time Performance Monitoring

**Goal:** Monitor a live load test in real-time

**Steps:**
1. **Start a load test** from Load Testing tab
2. **Go to Live Dashboard tab**
3. **Enable "Auto Refresh"**
4. **Monitor charts for:**
   - **Throughput trends:** Should be steady or increasing
   - **Response time spikes:** Indicate performance issues
   - **Error rate increases:** Sign of system stress
   - **Thread count patterns:** Verify load pattern execution
5. **If issues detected:**
   - Stop load test
   - Analyze results
   - Adjust test parameters
6. **Export dashboard** for reporting

---

## 📊 Results & Analytics

### Tab: Results & Analytics

#### Export Options
**Available Formats:**

1. **CSV Export**
   - Raw data for spreadsheet analysis
   - All test results with timestamps
   - Perfect for detailed analysis

2. **JSON Export**
   - Machine-readable format
   - Includes test configuration
   - API integration friendly

3. **HTML Report**
   - Professional presentation format
   - Includes charts and summaries
   - Perfect for stakeholder reports

#### Analytics Dashboard
**4 Performance Charts:**

1. **Response Time Over Tests**
   - Line chart showing trends
   - Helps identify performance degradation
   - X-axis: Test number, Y-axis: Response time

2. **Response Time Distribution**
   - Histogram showing spread
   - Identifies outliers
   - Normal distribution = consistent performance

3. **Success Rate Pie Chart**
   - Visual success/failure ratio
   - Green = successful requests
   - Red = failed requests

4. **Performance Statistics**
   - Bar chart with key metrics
   - Mean, Median, Min, Max values
   - Quick performance overview

### 🎯 Scenario 10: Performance Report Generation

**Goal:** Create executive performance report

**Steps:**
1. **Complete performance testing**
2. **Go to Results & Analytics tab**
3. **Review charts for insights:**
   - Consistent response times?
   - Any performance degradation?
   - Acceptable success rate?
4. **Export data:**
   - **CSV:** For detailed analysis
   - **HTML:** For presentation
   - **JSON:** For archival
5. **Generate HTML report**
6. **Review report content:**
   - Executive summary metrics
   - Detailed test results table
   - Performance recommendations

---

## ⚙️ Settings & Configuration

### Tab: Settings

#### User Agent Configuration
**Purpose:** Test with different browser identifications

**Default:** Modern Chrome user agent
**Custom Options:**
- Mobile device simulation
- Different browser versions
- Bot/crawler identification

#### Test Types
**HTTP Response Time Test:**
- Standard web request testing
- Measures server response time
- Default and recommended

**Full Page Load Test (Selenium):**
- Complete page rendering time
- Includes JavaScript execution
- More realistic but slower

#### Advanced Settings
**Follow Redirects:**
- ✅ Enabled: Follow 301/302 redirects
- ❌ Disabled: Stop at first response

**Verify SSL Certificates:**
- ✅ Enabled: Strict SSL validation
- ❌ Disabled: Allow invalid certificates

### 🎯 Scenario 11: Mobile Performance Testing

**Goal:** Test mobile site performance

**Steps:**
1. **Go to Settings tab**
2. **Change User Agent to mobile:**
   ```
   Mozilla/5.0 (iPhone; CPU iPhone OS 15_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.0 Mobile/15E148 Safari/604.1
   ```
3. **Test mobile-specific URLs**
4. **Compare with desktop performance**

---

## 🎯 Practical Scenarios

### Scenario 12: E-commerce Performance Audit

**Business Case:** Online store experiencing slow checkout

**Testing Strategy:**
1. **Basic Performance Test**
   - Test product pages: 5-10 tests
   - Test checkout flow: 10 tests
   - Identify slow endpoints

2. **Authentication Testing**
   - Test logged-in vs guest performance
   - Compare user dashboard speeds

3. **Load Testing**
   - Simulate Black Friday traffic
   - 500 concurrent users
   - Ramp-up over 2 minutes
   - Run for 10 minutes

4. **Results Analysis**
   - Product pages < 2s
   - Checkout < 3s
   - Error rate < 0.1%

### Scenario 13: API Performance Optimization

**Business Case:** Mobile app API too slow

**Testing Strategy:**
1. **API Testing**
   - Test critical endpoints
   - Measure baseline performance
   - Identify bottlenecks

2. **Load Testing with Data**
   - Create CSV with test data
   - 100 concurrent API calls
   - Vary request payloads

3. **Real-time Monitoring**
   - Watch throughput trends
   - Monitor error rates
   - Identify breaking points

4. **Optimization Verification**
   - Test before/after changes
   - Compare performance metrics
   - Validate improvements

### Scenario 14: Security & Performance Testing

**Business Case:** Test login system under load

**Testing Strategy:**
1. **Authentication Setup**
   - Configure login parameters
   - Test single login success

2. **Load Testing with Authentication**
   - Multiple users logging in
   - CSV file with different credentials
   - Monitor for auth failures

3. **Security Monitoring**
   - Watch for rate limiting
   - Monitor lockout mechanisms
   - Test concurrent sessions

### Scenario 15: Microservices Performance Testing

**Business Case:** Test distributed system performance

**Testing Strategy:**
1. **Individual Service Testing**
   - Test each microservice independently
   - Establish baseline performance
   - Identify slow services

2. **End-to-end Flow Testing**
   - Test complete user journeys
   - Include service dependencies
   - Monitor cascade failures

3. **Chaos Testing**
   - Random load patterns
   - Spike tests on critical paths
   - Verify resilience

---

## 🔧 Troubleshooting

### Common Issues & Solutions

#### Issue: "Cannot import matplotlib"
**Solution:**
```bash
pip install matplotlib>=3.7.0
```

#### Issue: SSL Certificate Errors
**Solutions:**
1. **Disable SSL verification** in Settings
2. **Add certificate** to trusted store
3. **Use HTTP** instead of HTTPS for testing

#### Issue: Authentication Failing
**Debugging Steps:**
1. **Check field names** match website form
2. **Verify credentials** work manually
3. **Check for CAPTCHA** requirements
4. **Look for rate limiting**

#### Issue: High Response Times
**Investigation:**
1. **Check network connection**
2. **Test from different locations**
3. **Verify server capacity**
4. **Monitor during off-peak hours**

#### Issue: Load Test Not Starting
**Checklist:**
1. **Valid URL** entered
2. **Reasonable user count** (start small)
3. **Sufficient system resources**
4. **No firewall blocking**

### Performance Optimization Tips

#### For Better Accuracy:
1. **Close other applications** during testing
2. **Use wired internet connection**
3. **Test multiple times** for consistency
4. **Consider time of day** effects

#### For Load Testing:
1. **Start with small user counts**
2. **Gradually increase load**
3. **Monitor system resources**
4. **Use realistic think times**

---

## 🚀 Advanced Tips

### Best Practices

#### Test Planning:
1. **Define success criteria** before testing
2. **Test in staging environment** first
3. **Document test configurations**
4. **Plan for peak traffic scenarios**

#### Data Management:
1. **Export results regularly**
2. **Keep CSV data files organized**
3. **Version control test configurations**
4. **Archive historical results**

#### Performance Baseline:
1. **Establish baseline metrics**
2. **Test regularly for trends**
3. **Compare across deployments**
4. **Set up alerts for degradation**

### Expert Features

#### Custom Headers for APIs:
```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
X-API-Key: your-api-key-here
X-Request-ID: unique-request-identifier
Content-Type: application/json
Accept: application/json
```

#### Advanced CSV Parameterization:
```csv
username,password,endpoint,method,expected_response
user1,pass1,/api/users,GET,200
user2,pass2,/api/posts,POST,201
admin,adminpass,/api/admin,GET,200
```

#### Performance Thresholds:
- **Excellent:** < 100ms
- **Good:** 100-300ms  
- **Fair:** 300-1000ms
- **Poor:** 1000-3000ms
- **Unacceptable:** > 3000ms

### Integration Ideas

#### CI/CD Integration:
1. **Automated testing** in build pipeline
2. **Performance regression** detection
3. **Threshold-based** pass/fail criteria
4. **Results integration** with monitoring tools

#### Monitoring Integration:
1. **Export to monitoring systems**
2. **Set up alerting** on performance degradation
3. **Historical trend** analysis
4. **Capacity planning** insights

---

## 📞 Support & Resources

### Getting Help
1. **Check this manual** for detailed instructions
2. **Review error messages** carefully
3. **Test with simple scenarios** first
4. **Export logs** for troubleshooting

### Additional Resources
- **Python requests documentation** for HTTP details
- **Matplotlib documentation** for chart customization
- **CSV format specifications** for data files
- **HTTP status codes reference** for error analysis

### Performance Testing Standards
- **ISO 29119** - Software testing standards
- **IEEE 829** - Test documentation standard
- **OWASP testing guide** - Security testing
- **W3C performance APIs** - Browser performance metrics

---

*This manual covers all features of the Web Performance Testing Tool. For additional questions or feature requests, refer to the troubleshooting section or extend the tool using Python.*
