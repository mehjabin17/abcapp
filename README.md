Arc One Appium Automation
Automated testing scripts for Arc One mobile application using Python and Appium. This project includes automated workflows for attendance checking and leave application submission.
📋 Table of Contents
Overview
Prerequisites
Installation
Configuration
Available Scripts
Usage
Troubleshooting
Contributing
🎯 Overview
This automation suite provides two main functionalities:
Attendance Check: Automatically logs into Arc One, navigates to attendance records, filters by date range and status
Leave Application: Automatically submits leave applications with specified dates and leave types
Features
✅ Automated login with credentials
✅ Permission handling for Android apps
✅ Date picker navigation and selection
✅ Form filling and submission
✅ Screenshot capture for documentation
✅ Comprehensive error handling
✅ Detailed logging and validation
🔧 Prerequisites
Software Requirements
Python 3.7+
Node.js 14+
Appium Server 2.x
Android SDK (with platform-tools)
Android device with USB debugging enabled
Hardware Requirements
Android device (Redmi Note 8 or similar)
USB cable for device connection
Windows/macOS/Linux development machine
📦 Installation
Step 1: Install Python Dependencies
# Create virtual environment (recommended)
python -m venv appium_env
appium_env\Scripts\activate  # Windows
# source appium_env/bin/activate  # macOS/Linux

# Install required packages
pip install Appium-Python-Client==3.1.0
pip install selenium==4.15.0
pip install pytest==7.4.0
pip install pillow==10.0.0
pip install python-dateutil==2.8.2

Step 2: Install Appium
# Install Appium globally
npm install -g appium

# Install UiAutomator2 driver
appium driver install uiautomator2

# Verify installation
appium driver list --installed

Step 3: Setup Android Environment
# Set ANDROID_HOME environment variable
# Windows: Add to System Environment Variables
# ANDROID_HOME = C:\Users\[USERNAME]\AppData\Local\Android\Sdk

# Verify ADB is working
adb devices

Step 4: Enable Developer Options on Android Device
Settings → About phone → Tap Build number 7 times
Settings → Developer options → Enable USB debugging
Connect device and allow USB debugging when prompted
⚙️ Configuration
Device Configuration
Update the device configuration in both scripts:
options.udid = "YOUR_DEVICE_ID"  # Get from: adb devices
options.device_name = "Your Device Name"

App Configuration
The scripts are configured for Arc One app:
options.app_package = "com.arcone.arcone"
options.app_activity = ".MainActivity"

Login Credentials
Update credentials in the scripts:
username = "your_email@company.com"
password = "your_password"

📱 Available Scripts
1. Attendance Check Script (arc_one_login_test.py)
Purpose: Check attendance records with date filtering
Features:
Automated login
Navigate to "My Attendance"
Set date range (3 months back)
Filter by "On Leave" status
Validate and capture results
Usage:
# Start Appium server
appium --port 4723

# Run attendance check
python arc_one_login_test.py

Screenshots Generated:
permission_dialog.png - Permission popup
login_complete.png - After successful login
attendance_page.png - My Attendance page
attendance_results.png - Final filtered results
2. Leave Application Script (leave_application_test.py)
Purpose: Submit leave applications automatically
Features:
Automated login
Navigate to "Leave Application"
Click circular add button
Fill application form
Select leave type (Annual Leave)
Set future dates
Submit application
Usage:
# Start Appium server
appium --port 4723

# Run leave application
python leave_application_test.py

Screenshots Generated:
leave_application_page.png - Leave application main page
application_form.png - Application form
form_filled.png - Completed form
application_submitted.png - Submission confirmation
🚀 Usage
Basic Workflow
Setup Environment:

 # Activate virtual environment
appium_env\Scripts\activate

# Start Appium server
appium --port 4723


Connect Device:

 # Verify device connection
adb devices

# Should show your device as "device" (not "unauthorized")


Run Scripts:

 # For attendance checking
python arc_one_login_test.py

# For leave application
python leave_application_test.py


Advanced Usage
Custom Date Ranges
For attendance check, modify date calculation:
# In arc_one_login_test.py
# Current: Goes back 3 months
for month in range(3):  # Change this number

# For specific dates, modify the date selection functions

Different Leave Types
For leave application, change leave type:
# In leave_application_test.py
# Current: "Annual Leave"
# Change to: "Sick Leave", "Personal Leave", etc.
annual_leave_option = driver.find_element(
    AppiumBy.ANDROID_UIAUTOMATOR,
    'new UiSelector().textContains("Sick Leave")'  # Change here
)

Custom Date Selection
For leave application dates:
# Modify these functions in leave_application_test.py
def set_future_from_date(driver):
    # Customize start date logic
    
def set_future_to_date(driver):
    # Customize end date logic

🐛 Troubleshooting
Common Issues
1. Device Not Found
Error: List of devices attached (empty)

Solution:
Check USB cable connection
Enable USB debugging in Developer Options
Run adb devices and authorize device
Try different USB port
2. Appium Connection Failed
Error: Could not connect to server

Solution:
Verify Appium server is running: appium --port 4723
Check port 4723 is not in use: netstat -an | findstr 4723
Restart Appium server
3. Element Not Found
Error: Element not found

Solution:
Take screenshot to verify current page
Update element selectors if UI changed
Increase wait times for slow loading
Check if app version updated
4. Permission Popup Issues
Error: Permission dialog handling failed

Solution:
Manually grant permissions once
Update permission text selectors
Check Android version compatibility
5. Login Fails
Error: Login credentials not accepted

Solution:
Verify credentials are correct
Check if account is locked
Ensure app is latest version
Clear app data if needed
Debug Mode
Enable debug logging:
# Add to script start
import logging
logging.basicConfig(level=logging.DEBUG)

# Or start Appium with debug logs
appium --port 4723 --log-level debug

Element Inspection
Use Appium Inspector for element debugging:
Download from: https://github.com/appium/appium-inspector/releases
Configure with same capabilities as scripts
Inspect elements to verify selectors
📊 Script Output
Successful Run Example
🚀 Starting Arc One Login Test...
✅ Connected to Arc One
👤 Finding username field...
✅ Username entered
🔒 Finding password field...
✅ Password entered
🚀 Finding login button...
✅ Login button clicked
🔍 Checking for login success...
🎉 LOGIN SUCCESSFUL! Permission dialog appeared
📱 Handling permission popup...
✅ Granted 'WHILE USING THIS APP' permission
🎯 Starting My Attendance workflow...
📅 Looking for My Attendance button...
✅ Clicked My Attendance button
📅 Going back 3 months and selecting first date...
✅ Selected 1st day of the month
📅 Going back 3 months and selecting last date...
✅ Selected 31st day (last day of the month)
🔽 Setting status to 'On Leave'...
✅ Selected 'On Leave' status
🔍 Validating that test results appear...
✅ RESULTS VALIDATED: Test results are displayed
🎉 My Attendance workflow completed successfully!

🔐 Security Notes
Credentials: Store credentials securely, consider using environment variables
Screenshots: May contain sensitive information, handle appropriately
Device: Use dedicated test device when possible
Network: Ensure secure network connection
📝 Maintenance
Regular Updates
Update selectors if app UI changes
Verify credentials periodically
Update dependencies regularly
Test on new Android versions
Monitoring
Check screenshots for UI changes
Monitor success rates over time
Update wait times if app becomes slower
Validate results accuracy
🤝 Contributing
Fork the repository
Create feature branch (git checkout -b feature/new-feature)
Test thoroughly on your device
Update documentation as needed
Submit pull request
📄 License
This project is for educational and testing purposes. Ensure compliance with your organization's automation policies.
📞 Support
For issues and questions:
Check troubleshooting section above
Verify all prerequisites are met
Test with Appium Inspector first
Check Appium and device logs

Note: This automation is designed for Arc One version as of August 2025. UI changes in future versions may require selector updates.

