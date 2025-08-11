from appium import webdriver
from datetime import datetime, timedelta
from pages.attendance_page import AttendancePage

# -------------------------
# Test Data (inside this file)
# -------------------------
to_date = datetime.today()
from_date = to_date - timedelta(days=30)
from_date_str = from_date.strftime("%d-%b-%Y")
to_date_str = to_date.strftime("%d-%b-%Y")
status_filter = "On Leave"

# -------------------------
# Appium Capabilities
# -------------------------
caps = {
    "platformName": "Android",
    "deviceName": "Android Emulator",  # Or your real device name
    "appPackage": "com.abccompany.app",
    "appActivity": "com.abccompany.app.MainActivity",
    "automationName": "UiAutomator2",
    "noReset": True
}

# -------------------------
# Test Execution
# -------------------------
driver = webdriver.Remote("http://localhost:4723/wd/hub", caps)
driver.implicitly_wait(10)

attendance_page = AttendancePage(driver)

attendance_page.navigate_to_attendance()
attendance_page.set_date_range(from_date_str, to_date_str)
attendance_page.filter_by_status(status_filter)

results = attendance_page.get_results()
assert len(results) > 0, f"No attendance records found for {status_filter}"

driver.save_screenshot("attendance_search_results.png")
driver.quit()
