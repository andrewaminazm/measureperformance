# 📋 Practical Examples & Test Scenarios

This file contains ready-to-use examples and test scenarios for the Web Performance Testing Tool.

## 🎯 Quick Start Examples

### Example 1: Basic Website Speed Test
**Goal:** Test your company homepage speed

**Configuration:**
```
Tab: Performance Test
URL: https://yourcompany.com
Number of Tests: 5
Timeout: 30 seconds
```

**Steps:**
1. Enter URL in Performance Test tab
2. Click "Start Performance Test"
3. Wait for completion
4. Check average response time

**Success Criteria:**
- Average response time < 2000ms
- Success rate = 100%
- No errors in log

---

### Example 2: Login Page Performance
**Goal:** Test user login page under normal conditions

**Configuration:**
```
Tab: Authentication
Login URL: https://yoursite.com/login
Username: testuser
Password: testpass123
Method: POST
Username Field: email
Password Field: password
```

**Steps:**
1. Configure authentication in Authentication tab
2. Click "Test Login" to verify
3. Go to Performance Test tab
4. Enter protected page URL
5. Run performance test

**Expected Results:**
- Login successful message
- Protected page loads correctly
- Response times consistent

---

## 🏭 Enterprise Scenarios

### Scenario 1: E-commerce Load Testing

**Business Context:**
- Online store expecting Black Friday traffic
- Normal traffic: 50 concurrent users
- Peak traffic: 500 concurrent users

**Test Configuration:**
```
Tab: Load Testing

Thread Group:
- Concurrent Users: 500
- Ramp-up Time: 300 seconds (5 minutes)
- Test Duration: 1800 seconds (30 minutes)
- Think Time: 5 seconds

Load Pattern: Ramp-up
Target URLs:
- https://store.com/products
- https://store.com/cart
- https://store.com/checkout
```

**CSV Data (users.csv):**
```csv
username,password,product_id
customer1,pass123,PROD001
customer2,pass456,PROD002
customer3,pass789,PROD003
```

**Success Criteria:**
- Throughput > 50 requests/second
- Error rate < 1%
- Average response time < 3000ms
- 95th percentile < 5000ms

**Monitoring Points:**
- Product page load times
- Cart operations
- Checkout completion rates
- Payment processing times

---

### Scenario 2: API Performance Testing

**Business Context:**
- Mobile app backend API
- Expecting 10,000 daily active users
- Critical endpoints need sub-second response

**Test Configuration:**
```
Tab: API Testing

Method: POST
Endpoint: https://api.yourapp.com/auth/login
Headers:
Content-Type: application/json
X-API-Version: v2
Authorization: Bearer test_token

Body:
{
  "email": "user@example.com",
  "password": "securepass123",
  "device_id": "mobile_001"
}
```

**Load Test Setup:**
```
Concurrent Users: 200
Test Duration: 600 seconds
Think Time: 1 second
Pattern: Constant Load
```

**Test Endpoints:**
1. `/auth/login` - Authentication
2. `/user/profile` - User data
3. `/data/sync` - Data synchronization
4. `/notifications/list` - Push notifications

**Performance Targets:**
- Login API: < 500ms
- Profile API: < 300ms
- Sync API: < 1000ms
- Notifications: < 200ms

---

### Scenario 3: Banking System Security & Performance

**Business Context:**
- Online banking platform
- High security requirements
- Zero tolerance for failures

**Test Strategy:**

**Phase 1: Authentication Security**
```
Tab: Authentication
Login URL: https://bank.com/secure/login
Testing: Rate limiting, account lockouts
Users: 50 failed attempts
Monitor: Security responses
```

**Phase 2: Session Management**
```
Tab: Load Testing
Concurrent Users: 100
Pattern: Ramp-up
Duration: 1200 seconds
Focus: Session handling, timeout behavior
```

**Phase 3: Transaction Performance**
```
Critical Transactions:
- Account balance inquiry
- Money transfer
- Bill payment
- Transaction history

Performance Requirements:
- All transactions < 1000ms
- 99.9% availability
- Zero data loss
```

**CSV Test Data (banking_users.csv):**
```csv
account_id,pin,amount,target_account
ACC001,1234,100.00,ACC002
ACC003,5678,250.50,ACC004
ACC005,9012,75.25,ACC006
```

---

## 🌐 Web Application Examples

### Example 3: Content Management System

**Business Context:**
- WordPress/Drupal site
- Multiple user roles
- Content publishing workflow

**Test Scenarios:**

**Admin Performance Test:**
```
Tab: Authentication
Login URL: https://yoursite.com/wp-admin
Username: admin
Password: admin_password
Field Names: log, pwd

Test Pages:
- Dashboard: /wp-admin/
- Posts: /wp-admin/edit.php
- Media: /wp-admin/upload.php
- Users: /wp-admin/users.php
```

**Public Site Load Test:**
```
Tab: Load Testing
Users: 200
Pattern: Random Load
Duration: 900 seconds

Test URLs:
- Homepage: /
- Blog posts: /blog/*
- Contact form: /contact
- Search: /search?q=test
```

**Expected Performance:**
- Admin pages: < 2000ms
- Public pages: < 1500ms
- Search results: < 3000ms
- Form submissions: < 1000ms

---

### Example 4: Social Media Platform

**Business Context:**
- Social networking site
- Real-time updates
- Image/video content

**Load Testing Strategy:**

**User Registration Flow:**
```
Tab: API Testing
Method: POST
Endpoint: /api/register
Body:
{
  "username": "newuser",
  "email": "user@domain.com",
  "password": "password123",
  "age": 25,
  "interests": ["technology", "sports"]
}
```

**Content Feed Performance:**
```
Tab: Load Testing
Concurrent Users: 1000
Pattern: Spike Test
Think Time: 2 seconds

Test Scenarios:
- Timeline loading
- Post creation
- Image uploads
- Comments/likes
- Real-time notifications
```

**CSV User Data (social_users.csv):**
```csv
username,email,password,age,location
user001,user001@test.com,pass123,25,NYC
user002,user002@test.com,pass456,30,LA
user003,user003@test.com,pass789,22,Chicago
```

---

## 🛒 E-commerce Specific Examples

### Example 5: Product Catalog Performance

**Test Configuration:**
```
Tab: Performance Test
Base URL: https://shop.com

Test URLs:
- Category pages: /category/electronics
- Product details: /product/laptop-xyz
- Search results: /search?q=smartphone
- Price filtering: /category/phones?price=100-500
```

**Load Simulation:**
```
Concurrent Users: 300
Duration: 1800 seconds (30 minutes)
Think Time: 8 seconds (realistic browsing)
Pattern: Ramp-up
```

**Performance Expectations:**
- Category pages: < 2000ms
- Product pages: < 1500ms
- Search results: < 3000ms
- Filter operations: < 1000ms

---

### Example 6: Checkout Process Testing

**Multi-step Checkout Test:**

**Step 1: Add to Cart**
```
Tab: API Testing
Method: POST
Endpoint: /api/cart/add
Body:
{
  "product_id": "PROD123",
  "quantity": 2,
  "size": "M",
  "color": "blue"
}
```

**Step 2: Checkout Authentication**
```
Tab: Authentication
Login URL: /checkout/login
Process: Guest vs Registered user flows
```

**Step 3: Payment Processing**
```
Load Test Configuration:
- Users: 100 (realistic checkout volume)
- Duration: 600 seconds
- Think Time: 30 seconds (payment consideration time)
- Pattern: Constant Load
```

**Critical Metrics:**
- Cart operations: < 500ms
- Checkout steps: < 2000ms
- Payment processing: < 5000ms
- Order confirmation: < 1000ms

---

## 🏥 Industry-Specific Examples

### Healthcare System Example

**HIPAA-Compliant Performance Testing:**

**Patient Portal Performance:**
```
Tab: Authentication
Login URL: https://portal.hospital.com/login
Security: Two-factor authentication simulation
Compliance: HIPAA data protection

Test Scenarios:
- Patient record access
- Appointment scheduling
- Test results viewing
- Prescription refills
```

**Load Testing:**
```
Concurrent Users: 50 (realistic healthcare volume)
Duration: 3600 seconds (1 hour)
Pattern: Step Load (simulating office hours)
Think Time: 60 seconds (reading medical information)
```

---

### Educational Platform Example

**Learning Management System:**

**Student Performance Test:**
```
Tab: Load Testing
Concurrent Users: 500 (classroom simulation)
Duration: 7200 seconds (2 hours - class duration)
Pattern: Constant Load

Test Activities:
- Course access
- Video streaming
- Assignment submission
- Discussion forums
- Grade viewing
```

**CSV Student Data (students.csv):**
```csv
student_id,email,course_id,semester
STU001,student1@university.edu,CS101,FALL2023
STU002,student2@university.edu,MATH201,FALL2023
STU003,student3@university.edu,ENG101,FALL2023
```

---

## 🔧 Technical Integration Examples

### Example 7: API Gateway Performance

**Microservices Testing:**

**Service Discovery Test:**
```
Tab: API Testing
Method: GET
Endpoint: https://api-gateway.com/services/discovery
Headers:
X-Service-Version: v1
Authorization: Bearer service_token
```

**Load Balancing Verification:**
```
Load Test:
- Users: 1000
- Duration: 1800 seconds
- Pattern: Spike Test
- Monitor: Response distribution across services
```

**Circuit Breaker Testing:**
```
Stress Test:
- Gradually increase load until failure
- Monitor circuit breaker activation
- Test recovery behavior
```

---

### Example 8: CDN Performance Testing

**Global Performance Verification:**

**Multi-Region Testing:**
```
Test Locations (simulate with different user agents):
- North America: Chrome/Windows
- Europe: Firefox/Linux  
- Asia: Safari/Mac
- Mobile: iOS/Android user agents
```

**Content Delivery Test:**
```
Static Assets:
- Images: /assets/images/banner.jpg
- CSS: /assets/css/styles.css
- JavaScript: /assets/js/app.js
- Videos: /assets/videos/intro.mp4

Performance Targets:
- Text content: < 200ms
- Images: < 500ms
- Large files: < 2000ms
```

---

## 📊 Real-World Monitoring Examples

### Example 9: Production Monitoring Setup

**Continuous Performance Monitoring:**

**Daily Health Checks:**
```
Schedule: Every hour
Tests: 3 per endpoint
Timeout: 10 seconds
Alert Threshold: > 2000ms or errors > 0%

Critical Endpoints:
- Homepage
- Login page
- Search functionality
- Checkout process
```

**Weekly Load Tests:**
```
Schedule: Sunday 2 AM
Duration: 30 minutes
Users: 75% of peak capacity
Pattern: Ramp-up

Success Criteria:
- Response time < baseline + 20%
- Error rate < 0.1%
- Throughput within 10% of baseline
```

---

### Example 10: Performance Regression Testing

**CI/CD Integration:**

**Pre-Deployment Testing:**
```
Trigger: Before production deployment
Tests: Critical user journeys
Duration: 5 minutes per test
Criteria: No degradation > 15%

Test Suite:
1. User registration: 30 seconds
2. Login process: 60 seconds  
3. Core features: 180 seconds
4. Data operations: 120 seconds
```

**Post-Deployment Verification:**
```
Trigger: After production deployment
Wait Time: 10 minutes (warm-up)
Duration: 15 minutes
Comparison: Against previous baseline

Rollback Criteria:
- Response time increase > 50%
- Error rate > 1%
- Throughput decrease > 30%
```

---

## 🔍 Debugging Examples

### Common Performance Issues

**Issue 1: Slow Database Queries**
```
Symptoms:
- Response times > 5000ms
- High variation in response times
- Timeouts under load

Test Configuration:
- Single user test first
- Gradually increase load
- Monitor at 1, 5, 10, 25, 50 users
- Identify breaking point
```

**Issue 2: Memory Leaks**
```
Symptoms:
- Performance degrades over time
- Response times increase during test
- Server becomes unresponsive

Test Strategy:
- Long duration test (2+ hours)
- Constant load
- Monitor response time trends
- Look for gradual degradation
```

**Issue 3: Insufficient Caching**
```
Symptoms:
- Consistent high response times
- No improvement with fewer users
- Static content loads slowly

Test Approach:
- Test same URL multiple times
- Compare first vs subsequent requests
- Verify cache headers
- Test with different browsers/user agents
```

---

## 📈 Advanced Analytics Examples

### Performance Trend Analysis

**Monthly Performance Report:**
```
Data Collection:
- Daily automated tests
- Weekly load tests  
- Monthly comprehensive audits

Metrics Tracking:
- Average response time trends
- 95th percentile changes
- Error rate patterns
- Throughput capacity
```

**Capacity Planning:**
```
Growth Simulation:
- Current load: 100 users
- 6-month projection: 300 users
- 12-month projection: 500 users

Test Schedule:
- Baseline: Current capacity
- Growth Test: +50% load
- Future Test: +100% load
- Breaking Point: Find maximum capacity
```

---

This examples file provides practical, ready-to-use scenarios for testing various types of applications and systems. Use these as templates and modify them according to your specific testing needs.
