Automated Testing of the Web Application - SauceDemo
📌 Project Objective
The objective of this project is to automate the testing of the demo e‑commerce web application, ensuring core functionalities like login, product selection, cart operations, and checkout processes work as expected.
The automation framework simulates user interactions such as logging in with different user roles, navigating the product catalog, adding items to the cart, and completing the purchase flow. Validation of web behavior, dynamic UI content, and overall system response is carried out through structured test scenarios.

🎯 Scope
Simulate real‑time user behavior for various types of users
Validate functional flows including login, cart management, and checkout
Randomly interact with product listings to simulate diverse purchase paths
Ensure correctness of UI content, product data, and order summary
Generate readable reports upon execution
⚙️ Preconditions
Tests include both positive and negative test data
Data‑driven and keyword‑driven strategies followed for flexibility
Proper handling of dynamic waits for enhanced test stability
📂 Project Structure
Project_1/ │── pages/ # Page Object classes │── tests/ # Test cases │── reports/ # Generated HTML reports │── conftest.py # Pytest fixtures │── requirements.txt │── README.md

🧪 Test Suite
Test‑Case‑1: Login with various predefined users
Scenario: Login with different predefined usernames (standard user, performance glitch user, locked‑out user, etc.)
Expected Result: Each user's access level and system response should behave as expected.
Test‑Case‑2: Login with invalid credentials
Scenario: Attempt to log in using non‑standard credentials
Expected Result: Access should be denied or granted based on user authorization rules.
Test‑Case‑3: Validate logout functionality
Scenario: Check logout button visibility and behavior
Expected Result: User should be redirected to the login screen upon logout.
Test‑Case‑4: Check cart icon visibility
Scenario: Verify cart icon visibility post login
Expected Result: Cart icon should be accessible at all times after login.
Test‑Case‑5: Random selection of products and data extraction
Scenario: Randomly select 4 out of 6 products and fetch names/prices
Expected Result: Selected product data should be logged accurately.
Test‑Case‑6: Add selected products to cart and validate
Scenario: Add 4 randomly selected products into the cart
Expected Result: Cart icon should show count of 4, and items should be listed.
Test‑Case‑7: Validate product details inside the cart
Scenario: Navigate to cart and fetch product details
Expected Result: Cart items should match what was added.
Test‑Case‑8: Complete checkout and validate order
Scenario: Proceed to checkout, fill user details, capture screenshot, finalize order
Expected Result: Order summary should reflect correct product data and confirmation message should appear.
Test‑Case‑9: Validate sorting functionality
Scenario: Change sorting option (e.g., Price low→high, Name Z→A)
Expected Result: Products should be sorted correctly based on selected criteria.
Test‑Case‑10: Validate "Reset App State"
Scenario: Add products, then reset app state
Expected Result: Cart should be cleared and app reset to default state.
📝 Coding Practices
Object‑oriented programming principles applied
Proper exception handling for resilience
Meaningful comments and docstrings included
Browser closes automatically after all test cases
Code readability and reusability maintained
▶️ Running Tests
Run all tests:

pytest tests --html=reports/report.html --self-contained-html