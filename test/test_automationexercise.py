import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# put your real credentials here (those that work on the site)
VALID_EMAIL = "testidq@gmail.com"
VALID_PASSWORD = "Test1234"


class TestAutomationTask:
    base_url = "https://automationexercise.com/"

    @pytest.fixture
    def driver(self):
        """Setup and teardown for the WebDriver"""
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
        driver.maximize_window()
        yield driver
        driver.quit()

    def test_validate_homepage(self, driver):
        """
        Test to validate the homepage elements and styling.

        This test performs the following validations:
        1. Opens the homepage
        2. Verifies that the 'Home' navigation link is visible
        3. Checks that the 'Home' link is styled in orange

        Expected Results:
        - The 'Home' navigation item is displayed
        - The style attribute contains 'orange'
        """
        driver.get(self.base_url)
        home_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//a[contains(text(), 'Home')]")
            )
        )
        assert home_element.is_displayed()
        assert "orange" in home_element.get_attribute("style")

    def test_login_user_with_incorrect_credentials(self, driver):
        """
        Test to verify the login with incorrect credentials.

        This test performs the following validations:
        1. Opens the homepage
        2. Navigates to the Login / Signup page
        3. Waits for the 'Login to your account' header
        4. Enters an incorrect email and password
        5. Clicks the Login button
        6. Verifies that the error message is displayed

        Expected Results:
        - The user is not logged in
        - The error message 'Your email or password is incorrect!' is visible
        """
        driver.get(self.base_url)

        driver.find_element(By.LINK_TEXT, "Signup / Login").click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//h2[contains(text(), 'Login to your account')]")
            )
        )

        driver.find_element(By.XPATH, "//input[@data-qa='login-email']").send_keys(
            "invalid@example.com"
        )
        driver.find_element(By.XPATH, "//input[@data-qa='login-password']").send_keys(
            "WrongPass123"
        )

        driver.find_element(By.XPATH, "//button[@data-qa='login-button']").click()

        error_msg = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(text(), 'Your email or password is incorrect!')]")
            )
        )
        assert error_msg.is_displayed()

    def test_login_user_with_correct_credentials(self, driver):
        """
        Test to verify the login with correct credentials.

        This test performs the following validations:
        1. Opens the homepage
        2. Navigates to the Login / Signup page
        3. Waits for the login form to be visible
        4. Enters valid email and password
        5. Clicks the Login button
        6. Verifies that 'Logged in as' is visible

        Expected Results:
        - The user is logged in successfully
        - The 'Logged in as' text is displayed on the page
        """
        driver.get(self.base_url)

        login_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Signup / Login"))
        )
        login_link.click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//h2[contains(text(), 'Login to your account')]")
            )
        )

        email_input = driver.find_element(By.XPATH, "//input[@data-qa='login-email']")
        password_input = driver.find_element(By.XPATH, "//input[@data-qa='login-password']")

        email_input.clear()
        password_input.clear()

        email_input.send_keys(VALID_EMAIL)
        password_input.send_keys(VALID_PASSWORD)

        login_button = driver.find_element(By.XPATH, "//button[@data-qa='login-button']")
        login_button.click()

        logged_in_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//a[contains(text(), 'Logged in as')]")
            )
        )

        assert logged_in_element.is_displayed()

    def test_logout_user(self, driver):
        """
        Test to verify the logout functionality.

        This test performs the following validations:
        1. Opens the homepage
        2. Logs in with valid credentials
        3. Verifies that 'Logged in as' is visible
        4. Clicks the Logout button
        5. Verifies that the user is redirected to the login page

        Expected Results:
        - User successfully logs in
        - 'Logged in as' text is visible
        - After logout, user is redirected back to the Login / Signup page
        """
        driver.get(self.base_url)

        driver.find_element(By.LINK_TEXT, "Signup / Login").click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//h2[contains(text(), 'Login to your account')]")
            )
        )

        driver.find_element(By.XPATH, "//input[@data-qa='login-email']").send_keys(
            VALID_EMAIL
        )
        driver.find_element(By.XPATH, "//input[@data-qa='login-password']").send_keys(
            VALID_PASSWORD
        )
        driver.find_element(By.XPATH, "//button[@data-qa='login-button']").click()

        logged_in_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//a[contains(text(), 'Logged in as')]")
            )
        )
        assert logged_in_element.is_displayed()

        logout_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Logout')]"))
        )
        logout_button.click()

        login_header = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//h2[contains(text(), 'Login to your account')]")
            )
        )
        assert login_header.is_displayed()

    def test_verify_test_cases_page(self, driver):
        """
        Test to verify navigation to the Test Cases page.

        This test performs the following validations:
        1. Opens the homepage
        2. Clicks the 'Test Cases' link in the navigation bar
        3. Waits for the URL to contain 'test_cases'

        Expected Results:
        - Browser navigates to the Test Cases page
        - The current URL contains 'test_cases'
        """
        driver.get(self.base_url)

        test_cases_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Test Cases"))
        )
        test_cases_link.click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("test_cases")
        )

        assert "test_cases" in driver.current_url

    def test_contact_us_form(self, driver):
        """
        Test to verify the Contact Us form submission.

        This test performs the following validations:
        1. Opens the homepage
        2. Navigates to the Contact Us page
        3. Verifies the 'Get In Touch' heading is visible
        4. Fills out the Name, Email, Subject, and Message fields
        5. Clicks the Submit button
        6. Accepts the confirmation alert
        7. Waits for the success message to appear

        Expected Results:
        - The Contact Us form is submitted successfully
        - The success message 'Success! Your details have been submitted successfully.' is visible
        """
        driver.get(self.base_url)

        contact_us_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Contact us"))
        )
        contact_us_link.click()

        get_in_touch_heading = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//h2[contains(text(), 'Get In Touch')]")
            )
        )
        assert get_in_touch_heading.is_displayed()

        driver.find_element(By.NAME, "name").send_keys("Test User")
        driver.find_element(By.NAME, "email").send_keys("testuser@example.com")
        driver.find_element(By.NAME, "subject").send_keys("Automation Test")
        driver.find_element(By.ID, "message").send_keys("This is an automated test message.")

        driver.find_element(By.NAME, "submit").click()

        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        alert.accept()

        success_message = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(text(), 'Success! Your details have been submitted successfully.')]")
            )
        )
        assert success_message.is_displayed()

    def test_verify_product_quantity_in_cart(self, driver):
        """
        Test to verify that the selected product quantity is correctly shown in the cart.

        This test performs the following validations:
        1. Opens the products page
        2. Selects a product and opens its detail page
        3. Sets the product quantity to 2
        4. Adds the product to the cart
        5. Navigates to the cart page
        6. Verifies that the quantity shown in the cart is 2

        Expected Results:
        - The product is added to the cart with the correct quantity
        - The cart shows quantity '2' for the selected product
        """
        driver.get(f"{self.base_url}products")

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "product-image-wrapper"))
        )

        view_product_btn = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//a[contains(text(), 'View Product')]")
            )
        )
        driver.execute_script("arguments[0].scrollIntoView(true);", view_product_btn)
        driver.execute_script("arguments[0].click();", view_product_btn)

        quantity_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "quantity"))
        )
        quantity_input.clear()
        quantity_input.send_keys("2")

        add_to_cart_btn = driver.find_element(
            By.XPATH, "//button[contains(text(), 'Add to cart')]"
        )
        add_to_cart_btn.click()

        view_cart_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT, "View Cart"))
        )
        view_cart_btn.click()

        cart_quantity = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//button[@class='disabled' and @type='button']")
            )
        )
        assert cart_quantity.text == "2"

    def test_search_product(self, driver):
        """
        Test to verify the product search functionality.

        This test performs the following validations:
        1. Opens the Products page
        2. Enters a keyword into the search input field
        3. Clicks the Search button
        4. Waits for the search results to appear
        5. Verifies that the search results contain the searched keyword

        Expected Results:
        - Search results are displayed
        - At least one found product contains the keyword in its name or description
        """
        driver.get(f"{self.base_url}products")

        search_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "search_product"))
        )

        keyword = "dress"
        search_input.send_keys(keyword)

        search_button = driver.find_element(By.ID, "submit_search")
        search_button.click()

        results = WebDriverWait(driver, 10).until(
            EC.visibility_of_all_elements_located(
                (By.CLASS_NAME, "product-image-wrapper")
            )
        )

        assert len(results) > 0

        keyword_lower = keyword.lower()
        any_match = any(keyword_lower in item.text.lower() for item in results)

        assert any_match
