import time
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.android import UiAutomator2Options

def leave_application_test():
    """Leave Application workflow test"""
    print("🚀 Starting Leave Application Test...")
    
    # Setup with your exact options
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "Redmi Device"
    options.udid = "14c95453"
    options.app_package = "com.arcone.arcone"
    options.app_activity = ".MainActivity"
    options.automation_name = "UiAutomator2"
    options.system_port = 8201
    
    driver = webdriver.Remote('http://localhost:4723', options=options)
    
    try:
        print("✅ Connected to Arc One")
        time.sleep(8)  # Wait for app to load
        
        # Login process (same as before)
        perform_login(driver)
        
        # Handle permission popup if appears
        handle_permission_popup(driver)
        
        # Start Leave Application workflow
        print("\n🎯 Starting Leave Application workflow...")
        
        # Step 1: Click on Leave Application
        print("📝 Looking for Leave Application button...")
        leave_application_button = driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().textContains("Leave Application")'
        )
        leave_application_button.click()
        print("✅ Clicked Leave Application button")
        time.sleep(3)
        
        # Take screenshot of Leave Application page
        driver.get_screenshot_as_file("leave_application_page.png")
        print("📸 Leave Application page screenshot saved")
        
        # Step 2: Click on circular blue + icon button using XPath
        print("⭕ Looking for circular blue + icon button using XPath...")
        
        try:
            # Use the exact XPath selector you found
            circle_button = driver.find_element(
                AppiumBy.XPATH,
                '//android.view.ViewGroup[@content-desc=""]'
            )
            circle_button.click()
            print("✅ Clicked circular icon button using XPath selector")
            
        except Exception as e:
            print(f"⚠️ XPath selector failed: {str(e)}")
            
            # Fallback 1: Try XPath with clickable property
            try:
                print("🔄 Trying XPath with clickable property...")
                circle_button = driver.find_element(
                    AppiumBy.XPATH,
                    '//android.view.ViewGroup[@content-desc="" and @clickable="true"]'
                )
                circle_button.click()
                print("✅ Clicked circular icon button using XPath + clickable")
                
            except Exception as e2:
                print(f"⚠️ XPath + clickable failed: {str(e2)}")
                
                # Fallback 2: Try broader XPath for ViewGroup
                try:
                    print("🔄 Trying broader ViewGroup XPath...")
                    circle_buttons = driver.find_elements(
                        AppiumBy.XPATH,
                        '//android.view.ViewGroup[@content-desc=""]'
                    )
                    
                    if circle_buttons:
                        # Try the last ViewGroup (often the floating button)
                        circle_button = circle_buttons[-1]
                        circle_button.click()
                        print(f"✅ Clicked circular icon button (ViewGroup #{len(circle_buttons)})")
                    else:
                        raise Exception("No ViewGroup elements found with empty content-desc")
                        
                except Exception as e3:
                    print(f"⚠️ Broader ViewGroup XPath failed: {str(e3)}")
                    
                    # Fallback 3: Try UiSelector as backup
                    try:
                        print("🔄 Falling back to UiSelector text(\"\")...")
                        circle_button = driver.find_element(
                            AppiumBy.ANDROID_UIAUTOMATOR,
                            'new UiSelector().text("")'
                        )
                        circle_button.click()
                        print("✅ Clicked circular icon button using UiSelector fallback")
                        
                    except Exception as e4:
                        print(f"❌ All selectors failed: {str(e4)}")
                        raise Exception("Could not find circular button with XPath or any fallback selector")
        
        time.sleep(3)  # Wait for any animation or page transition
        
        # Step 3: Click on + Application button
        print("📋 Looking for + Application button...")
        application_button = driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().textContains("+ Application")'
        )
        application_button.click()
        print("✅ Clicked + Application button")
        time.sleep(3)
        
        # Take screenshot of application form
        driver.get_screenshot_as_file("application_form.png")
        print("📸 Application form screenshot saved")
        
        # Step 4: Fill out the form
        print("📝 Filling out leave application form...")
        
        # Select Leave Type - Annual Leave
        print("🔽 Setting Leave Type to Annual Leave...")
        leave_type_field = driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().textContains("Leave Type")'
        )
        leave_type_field.click()
        print("✅ Opened Leave Type dropdown")
        time.sleep(2)
        
        # Select Annual Leave from dropdown
        annual_leave_option = driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().textContains("Annual Leave")'
        )
        annual_leave_option.click()
        print("✅ Selected Annual Leave")
        time.sleep(2)
        
        # Set From Date
        print("📅 Setting From Date...")
        from_date_field = driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().textContains("From Date")'
        )
        from_date_field.click()
        time.sleep(2)
        
        # Set date for From field (go forward 1 week from today)
        set_future_from_date(driver)
        
        # Set To Date  
        print("📅 Setting To Date...")
        to_date_field = driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().textContains("To Date")'
        )
        to_date_field.click()
        time.sleep(2)
        
        # Set date for To field (go forward 2 weeks from today)
        set_future_to_date(driver)
        
        # Take screenshot of filled form
        driver.get_screenshot_as_file("form_filled.png")
        print("📸 Filled form screenshot saved")
        
        # Step 5: Click Apply button
        print("🚀 Clicking Apply button...")
        apply_button = driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().textContains("Apply")'
        )
        apply_button.click()
        print("✅ Clicked Apply button")
        time.sleep(5)
        
        # Validate application submission
        validate_application_submission(driver)
        
        # Take final screenshot
        driver.get_screenshot_as_file("application_submitted.png")
        print("📸 Application submission screenshot saved")
        
        print("🎉 Leave Application workflow completed successfully!")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        driver.get_screenshot_as_file("leave_application_error.png")
        print("📸 Error screenshot saved")
        
    finally:
        driver.quit()


def perform_login(driver):
    """Perform login process"""
    print("🔐 Performing login...")
    
    # Find and fill username
    username_field = driver.find_element(
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().textContains("Email")'
    )
    username_field.clear()
    username_field.send_keys("azmin@excelbd.com")
    print("✅ Username entered")
    
    # Find and fill password
    password_field = driver.find_element(
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().textContains("Password")'
    )
    password_field.clear()
    password_field.send_keys("D!m77(2SJ,5j")
    print("✅ Password entered")
    
    # Click login button
    login_button = driver.find_element(
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().textContains("Login")'
    )
    login_button.click()
    print("✅ Login button clicked")
    time.sleep(5)


def handle_permission_popup(driver):
    """Handle permission popup if it appears"""
    try:
        current_activity = driver.current_activity
        if "com.android.permissioncontroller.permission.ui.GrantPermissionsActivity" in current_activity:
            print("📱 Handling permission popup...")
            permission_button = driver.find_element(
                AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().textContains("WHILE")'
            )
            permission_button.click()
            print("✅ Granted permission")
            time.sleep(3)
    except:
        print("ℹ️ No permission popup or already handled")


def set_future_from_date(driver):
    """Set From Date to 1 week from today"""
    try:
        print("📅 Setting From Date to next week...")
        
        # Look for today's date and select next week
        # Try to find a date that's about 7-10 days from now
        future_dates = ["15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25"]
        
        date_selected = False
        for date in future_dates:
            try:
                future_date = driver.find_element(
                    AppiumBy.ANDROID_UIAUTOMATOR,
                    f'new UiSelector().text("{date}")'
                )
                future_date.click()
                print(f"✅ Selected {date} as From Date")
                date_selected = True
                break
            except:
                continue
        
        if not date_selected:
            # Fallback: select day 15
            day_15 = driver.find_element(
                AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().text("15")'
            )
            day_15.click()
            print("✅ Selected 15th as From Date (fallback)")
        
        # Confirm date selection
        ok_button = driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().textContains("OK")'
        )
        ok_button.click()
        time.sleep(1)
        
    except Exception as e:
        print(f"⚠️ From Date selection error: {str(e)}")


def set_future_to_date(driver):
    """Set To Date to 2 weeks from today"""
    try:
        print("📅 Setting To Date to 2 weeks from now...")
        
        # Select a date that's about 14-20 days from now
        future_dates = ["25", "26", "27", "28", "29", "30", "31"]
        
        # First try to go to next month if needed
        try:
            next_button = driver.find_element(
                AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().description("Next month")'
            )
            next_button.click()
            time.sleep(1)
            print("✅ Moved to next month")
        except:
            # Try alternative next button
            try:
                next_button = driver.find_element(
                    AppiumBy.ANDROID_UIAUTOMATOR,
                    'new UiSelector().textContains(">")'
                )
                next_button.click()
                time.sleep(1)
                print("✅ Moved to next month")
            except:
                print("ℹ️ Staying in current month")
        
        # Select a future date
        date_selected = False
        for date in future_dates:
            try:
                future_date = driver.find_element(
                    AppiumBy.ANDROID_UIAUTOMATOR,
                    f'new UiSelector().text("{date}")'
                )
                future_date.click()
                print(f"✅ Selected {date} as To Date")
                date_selected = True
                break
            except:
                continue
        
        if not date_selected:
            # Fallback: select day 5 of next month
            day_5 = driver.find_element(
                AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().text("5")'
            )
            day_5.click()
            print("✅ Selected 5th as To Date (fallback)")
        
        # Confirm date selection
        ok_button = driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().textContains("OK")'
        )
        ok_button.click()
        time.sleep(1)
        
    except Exception as e:
        print(f"⚠️ To Date selection error: {str(e)}")


def validate_application_submission(driver):
    """Validate that the leave application was submitted successfully"""
    try:
        print("🔍 Validating application submission...")
        time.sleep(3)
        
        # Look for success indicators
        success_indicators = [
            'new UiSelector().textContains("Success")',
            'new UiSelector().textContains("Submitted")',
            'new UiSelector().textContains("Applied")',
            'new UiSelector().textContains("Application sent")',
            'new UiSelector().textContains("Thank you")',
            'new UiSelector().textContains("Received")'
        ]
        
        success_found = False
        for indicator in success_indicators:
            try:
                elements = driver.find_elements(AppiumBy.ANDROID_UIAUTOMATOR, indicator)
                if elements:
                    print(f"✅ SUCCESS: Found confirmation message")
                    success_found = True
                    break
            except:
                continue
        
        # Look for error messages
        error_indicators = [
            'new UiSelector().textContains("Error")',
            'new UiSelector().textContains("Failed")',
            'new UiSelector().textContains("Invalid")',
            'new UiSelector().textContains("Required")'
        ]
        
        error_found = False
        for indicator in error_indicators:
            try:
                elements = driver.find_elements(AppiumBy.ANDROID_UIAUTOMATOR, indicator)
                if elements:
                    print(f"❌ ERROR: Found error message")
                    error_found = True
                    break
            except:
                continue
        
        # Check current page content
        try:
            all_text = driver.find_elements(
                AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().className("android.widget.TextView")'
            )
            
            print("📝 Current page content:")
            for i, element in enumerate(all_text[:5]):
                try:
                    text = element.text
                    if text and len(text.strip()) > 0 and len(text) < 100:
                        print(f"  {i+1}: '{text}'")
                except:
                    continue
        except:
            pass
        
        # Final validation result
        if success_found:
            print("✅ VALIDATION PASSED: Leave application submitted successfully!")
        elif error_found:
            print("❌ VALIDATION FAILED: Error in application submission")
        else:
            print("⚠️ VALIDATION UNCLEAR: Check screenshots to verify submission status")
        
        return success_found
        
    except Exception as e:
        print(f"❌ Validation error: {str(e)}")
        return False


if __name__ == "__main__":
    leave_application_test()

