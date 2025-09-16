# ⚡ Quick Reference Guide

## 🚀 Tab Overview

| Tab | Purpose | Key Features |
|-----|---------|--------------|
| **Performance Test** | Basic testing | Single URL, multiple tests, quick results |
| **Authentication** | Login testing | Session management, form authentication |
| **Load Testing** | Concurrent users | Thread groups, load patterns, CSV data |
| **cURL Import** | Browser replication | Exact request copying, complex headers |
| **API Testing** | REST APIs | JSON validation, custom methods, headers |
| **Live Dashboard** | Real-time monitoring | 4 live charts, auto-refresh, export |
| **Results & Analytics** | Data analysis | Export options, performance charts |
| **Settings** | Configuration | User agents, SSL, advanced options |

---

## ⚙️ Quick Setup Checklists

### ✅ Basic Performance Test
1. Enter URL in Performance Test tab
2. Set number of tests (5-10 recommended)
3. Set timeout (30 seconds default)
4. Click "Start Performance Test"
5. Monitor results in real-time

### ✅ Authentication Setup
1. Check "Enable Authentication"
2. Enter login URL
3. Provide username/password
4. Set correct field names
5. Click "Test Login" to verify
6. Run performance tests on protected pages

### ✅ Load Testing Setup
1. Configure thread group (users, duration, ramp-up)
2. Select load pattern
3. Optional: Add CSV data file
4. Start load test
5. Monitor real-time metrics

### ✅ cURL Import
1. Paste cURL command
2. Update credentials if needed
3. Click "Parse cURL Command"
4. Review parsed information
5. Test single request
6. Run performance tests

---

## 📊 Performance Benchmarks

### Response Time Guidelines
| Rating | Time Range | Status |
|--------|------------|--------|
| **Excellent** | < 100ms | 🟢 Outstanding |
| **Good** | 100-300ms | 🟢 Acceptable |
| **Fair** | 300-1000ms | 🟡 Needs attention |
| **Poor** | 1-3 seconds | 🟠 Performance issue |
| **Critical** | > 3 seconds | 🔴 Urgent fix needed |

### Load Testing Targets
| Metric | Good | Acceptable | Poor |
|--------|------|------------|------|
| **Throughput** | > 50 req/s | 20-50 req/s | < 20 req/s |
| **Error Rate** | < 0.1% | 0.1-1% | > 1% |
| **Success Rate** | > 99% | 95-99% | < 95% |

---

## 🔧 Common Configurations

### Load Test Patterns
```
Constant Load: All users start immediately
Ramp-up: Gradual user increase
Spike Test: Sudden traffic spike  
Stress Test: Find breaking point
Step Load: Incremental increases
Random Load: Unpredictable patterns
```

### CSV Data Format
```csv
username,password,data1,data2
user1,pass1,value1,value2
user2,pass2,value3,value4
```

### API Headers Example
```
Content-Type: application/json
Authorization: Bearer your_token
X-API-Key: your_api_key
Accept: application/json
```

---

## 🎯 Quick Scenarios

### 30-Second Website Check
1. Performance Test tab
2. Enter URL
3. 3 tests, 15s timeout
4. Check average < 2000ms

### 5-Minute Load Test
1. Load Testing tab
2. 50 users, 60s ramp-up
3. 300s duration, 2s think time
4. Monitor throughput > 10 req/s

### API Endpoint Test
1. API Testing tab
2. Set method and endpoint
3. Add headers and body
4. Test single call
5. Run load test if successful

---

## 🔍 Troubleshooting Quick Fixes

### Common Issues

**SSL Errors:**
- Settings tab → Uncheck "Verify SSL"

**Authentication Failing:**
- Check field names match website
- Verify credentials manually
- Look for CAPTCHA requirements

**High Response Times:**
- Check network connection
- Test during off-peak hours
- Verify server capacity

**Load Test Won't Start:**
- Reduce concurrent users
- Check URL validity
- Ensure sufficient resources

---

## 📈 Monitoring Checklist

### During Load Testing Watch For:
- [ ] Throughput trends (should be stable)
- [ ] Response time spikes (investigate causes)
- [ ] Error rate increases (system stress)
- [ ] Active thread count (verify pattern)

### Dashboard Indicators:
- [ ] Green throughput line = good performance
- [ ] Narrow response time distribution = consistency
- [ ] Low error rate = system stability
- [ ] Expected thread pattern = test executing correctly

---

## 💾 Export Quick Guide

### When to Export:
- **CSV**: Detailed data analysis
- **JSON**: API integration, archival
- **HTML**: Executive reports, presentations
- **Dashboard PNG**: Visual summaries

### Export Locations:
- Results & Analytics tab for test data
- Live Dashboard tab for charts
- Individual tabs for specific data

---

## ⚡ Keyboard Shortcuts

| Action | Shortcut | Tab |
|--------|----------|-----|
| Start Test | Ctrl+Enter | Performance Test |
| Stop Test | Ctrl+Shift+S | Any testing tab |
| Clear Results | Ctrl+Shift+C | Performance Test |
| Parse cURL | Ctrl+P | cURL Import |
| Validate JSON | Ctrl+J | API Testing |
| Refresh Dashboard | F5 | Live Dashboard |

---

## 🎨 UI Quick Tips

### Color Indicators:
- 🟢 **Green**: Success, good performance
- 🟡 **Yellow**: Warning, needs attention  
- 🔴 **Red**: Error, critical issue
- 🔵 **Blue**: Information, neutral

### Button States:
- **Enabled**: Ready to use
- **Disabled**: Prerequisites not met
- **Accent**: Primary action (Start Test)

### Progress Bars:
- Shows completion percentage
- Blue = in progress
- Green = completed successfully

---

## 📋 Pre-Test Checklist

### Before Testing:
- [ ] Close unnecessary applications
- [ ] Use stable internet connection
- [ ] Verify target URL accessibility
- [ ] Check authentication credentials
- [ ] Set realistic test parameters
- [ ] Plan for sufficient test duration

### Test Validation:
- [ ] Single request works correctly
- [ ] Authentication successful (if used)
- [ ] Expected response received
- [ ] No obvious errors in logs
- [ ] System resources sufficient

---

## 🔄 Test Workflow

### Standard Testing Process:
1. **Plan** → Define objectives and success criteria
2. **Configure** → Set up test parameters
3. **Validate** → Test single requests first
4. **Execute** → Run full test suite
5. **Monitor** → Watch real-time metrics
6. **Analyze** → Review results and charts
7. **Report** → Export data and generate reports
8. **Action** → Implement improvements based on findings

### Emergency Stop:
- Click "Stop Test" button
- Or close application (tests will terminate)
- Check system resources if hanging

---

This quick reference provides immediate access to the most commonly needed information for efficient testing.
