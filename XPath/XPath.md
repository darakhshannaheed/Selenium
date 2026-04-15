1. XPath kya hota hai?

XPath (XML Path) ek locator technique hai jo webpage ke HTML structure ke through element ko find karta hai.

Jab:

ID available nahi hota

Name available nahi hota

tab automation testers XPath use karte hain.

2. XPath kyun use karte hain?

XPath use karte hain jab:

Element ka ID nahi hota

Element dynamic hota hai

Complex HTML structure hota hai

Automation testing me XPath bahut common locator hai.

3. XPath ka Basic Syntax

Basic XPath syntax:

//tagname[@attribute='value']

Example:

//input[@id='username']

Meaning:

// → document me kahin bhi search karo

input → HTML tag

@id → attribute

username → attribute value

4. Example Website

Practice ke liye ye website use karte hain:

The Internet

Login page open karo:

https://the-internet.herokuapp.com/login
5. Username Field XPath

Inspect karne par HTML aisa milega:

<input id="username" name="username">

XPath:

//input[@id='username']
6. Password Field XPath

HTML:

<input id="password" name="password">

XPath:

//input[@id='password']
7. Login Button XPath

HTML:

<button type="submit">Login</button>

XPath:

//button[@type='submit']
8. Complete Selenium Script Using XPath
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/login")

time.sleep(2)

username = driver.find_element(By.XPATH, "//input[@id='username']")
username.send_keys("tomsmith")

password = driver.find_element(By.XPATH, "//input[@id='password']")
password.send_keys("SuperSecretPassword!")

login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
login_button.click()

time.sleep(5)

driver.quit()
9. Script Execution

Script run hone par:

Browser open hoga

Login page open hoga

Username automatically type hoga

Password automatically type hoga

Login button click hoga

Login successful page open hoga

10. XPath ka Golden Rule

XPath ka main structure hota hai:

//tagname[@attribute='value']

Example:

//input[@name='username']


Selenium XPath – Advanced Basics Notes
1. XPath Types

XPath mainly 2 types ka hota hai:

1️⃣ Absolute XPath

Absolute XPath HTML root se start hota hai.

Example:

/html/body/div/form/input

Problem:

Bahut long hota hai

Page change hone par break ho jata hai

Isliye automation testing me rarely use hota hai.

2️⃣ Relative XPath

Relative XPath document me kahin se bhi start ho sakta hai.

Example:

//input[@id='username']

Automation testing me mostly Relative XPath use hota hai.

2. XPath with Attribute

Sabse common XPath ye hota hai:

//tagname[@attribute='value']

Example:

//input[@name='username']

Meaning:

input → HTML tag

name → attribute

username → attribute value

3. XPath Using contains()

Kabhi attribute dynamic hota hai, tab contains() use karte hain.

Example HTML:

<input id="user_12345">

XPath:

//input[contains(@id,'user')]

Meaning:

Element dhundo jiska id me "user" word ho.

4. XPath Using text()

Agar element me text value ho to text() use kar sakte hain.

Example HTML:

<button>Login</button>

XPath:

//button[text()='Login']

Meaning:

Button dhundo jiska text Login hai.

5. XPath Using Multiple Attributes

Kabhi element ko exact identify karne ke liye multiple attributes use karte hain.

Example:

//input[@id='username' and @name='username']
6. Example Website Practice

Practice ke liye login page use karo:

The Internet

Page:

https://the-internet.herokuapp.com/login
7. XPath Automation Script
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/login")

time.sleep(2)

username = driver.find_element(By.XPATH, "//input[@id='username']")
username.send_keys("tomsmith")

password = driver.find_element(By.XPATH, "//input[@id='password']")
password.send_keys("SuperSecretPassword!")

login_btn = driver.find_element(By.XPATH, "//button[text()='Login']")
login_btn.click()

time.sleep(5)

driver.quit()
8. XPath Cheat Sheet (Important)
XPath Type	Example
Attribute XPath	//input[@id='username']
contains XPath	//input[contains(@id,'user')]
text XPath	//button[text()='Login']
multiple attribute	//input[@id='username' and @name='username']
9. Real Automation Rule

Automation testers generally use this priority:

1️⃣ ID locator
2️⃣ Name locator
3️⃣ XPath
4️⃣ CSS Selector

XPath tab use karte hain jab simple locators kaam nahi karte.