Selenium Automation Testing with Python – Basic Notes
1. Introduction to Selenium

Selenium is a web automation tool used for testing web applications. It allows testers to automate actions that a real user performs on a website through a browser.

Selenium can perform tasks such as:

Opening a web browser

Navigating to a website

Finding elements on a webpage

Typing text into input fields

Clicking buttons or links

Submitting forms

Automation testing helps save time and reduces manual effort when the same test cases need to be executed multiple times.

2. Using Python with Selenium

Python is a programming language that can be used to write automation scripts with Selenium.

In Selenium automation, we write Python code that sends instructions to the browser.

Example instructions include:

Open a browser

Go to a specific website

Find a particular element on the page

Perform actions such as typing or clicking

Python is widely used for automation because it is simple, readable, and easy to learn.

3. What is WebDriver?

WebDriver is a component of Selenium that allows communication between the automation script and the web browser.

In simple words, WebDriver acts as a bridge between the Python code and the browser.

Flow of execution:

""" Python Script → Selenium WebDriver → Browser Driver → Web Browser"""
Python Script → Selenium WebDriver → Browser Driver → Web Browser
For example, when we use Google Chrome, Selenium communicates with Chrome through ChromeDriver.

WebDriver makes it possible to control the browser programmatically.

4. Importing Required Libraries

Before writing Selenium automation code, we need to import the required libraries.

Example:

from selenium import webdriver
from selenium.webdriver.common.by import By

Explanation:

webdriver is used to control the browser.

By is used to locate elements on a webpage.

These libraries allow Selenium to interact with web elements.

5. Launching the Browser

To start automation, we first need to open a browser.

Example:

driver = webdriver.Chrome()

Explanation:

This command launches the Chrome browser.

The variable driver stores the browser session.

All browser actions will be performed using this driver.

6. Opening a Website

After launching the browser, we open a website using the get() method.

Example:

driver.get("https://www.google.com")

Explanation:

The get() function loads the specified URL in the browser.

In this example, the Google homepage will open.

7. Locating Web Elements

A webpage contains many elements such as text boxes, buttons, links, images, etc.

To interact with any element, Selenium must first locate it.

This is done using locators.

Example:

search_box = driver.find_element(By.NAME, "q")

Explanation:

find_element() searches for an element on the webpage.

By.NAME indicates that we are locating the element using its name attribute.

"q" is the value of the name attribute of Google's search box.

The element is stored in the variable search_box.

8. Sending Text to an Input Field

After locating the element, we can perform actions on it.

Example:

search_box.send_keys("Selenium Python")

Explanation:

send_keys() simulates keyboard typing.

The text Selenium Python will be entered into the search box.

This action behaves exactly like a user typing text on the keyboard.

9. Closing the Browser

Once the automation task is complete, we should close the browser.

Example:

driver.quit()

Explanation:

quit() closes the entire browser session.

It also stops the WebDriver.

This is important to free system resources.

10. Complete Example Program

Below is a simple Selenium automation script:

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.google.com")

search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Selenium Python")

driver.quit()
11. Execution Flow of the Program

When this script runs, the following steps occur:

Python starts executing the script.

Chrome browser is launched.

The Google website is opened.

Selenium locates the search box using the name locator.

The text "Selenium Python" is typed into the search box.

The browser session is closed.

12. Why Automation Testing is Used

Automation testing is used because it:

Reduces manual testing effort

Saves time in repetitive testing

Improves testing accuracy

Allows faster regression testing

Helps in continuous integration and continuous testing

Automation tools like Selenium are widely used in software testing to ensure that web applications function correctly.