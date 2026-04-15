1️⃣ What is Locator?

Locator ek technique hai jisse Selenium web page ke element ko identify karta hai.

Example elements:

Textbox

Button

Link

Image

Checkbox

Dropdown

Automation karne se pehle Selenium ko batana padta hai kaunsa element use karna hai.

2️⃣ Types of Locators in Selenium

Main locators ye hote hain:

ID

Name

Class Name

Tag Name

Link Text

Partial Link Text

XPath

CSS Selector

Automation testing me sabse zyada use hote hain:

ID

Name

XPath

CSS Selector

3️⃣ Locator Example

Example:

from selenium.webdriver.common.by import By

Element find karne ka syntax:

driver.find_element(By.LOCATOR_TYPE, "locator_value")

Example:

driver.find_element(By.ID, "username")
driver.find_element(By.NAME, "email")
driver.find_element(By.CLASS_NAME, "login-btn")
4️⃣ Real Example (Google Search)
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.google.com")

search_box = driver.find_element(By.NAME, "q")

search_box.send_keys("Automation Testing")

driver.quit()

Explanation:

Chrome browser open hua

Google website open hui

Search box locate hua using NAME locator

Text type hua

5️⃣ Important Rule for Locators

Automation testing me locator priority hoti hai:

Best locator order:

1️⃣ ID (most reliable)
2️⃣ Name
3️⃣ CSS Selector
4️⃣ XPath

Class name kabhi kabhi change ho jata hai isliye less reliable hota hai.

6️⃣ Locator Find Kaise Karte Hain (Inspect Tool)

Element ka locator find karne ke liye browser ka Inspect Tool use karte hain.

Steps:

Website open karo

Element par right click karo

Click Inspect

HTML code open hoga

Usme attributes milenge:

Example:

<input name="q" type="text">

Yaha:

name = q

Isliye locator:

driver.find_element(By.NAME, "q")
7️⃣ Practice Task (Very Important)

Ab tum ye practice karo:

Task 1:

Google open karo

Search box inspect karo

Uska locator find karo

Text enter karo

Task 2:

Open https://www.wikipedia.org

Search box find karo

Text enter karo




1. Selenium Locators Recap

Locators ka use webpage ke elements identify karne ke liye hota hai.

Common locators:

Locator	Use
ID	               Unique element find karne ke liye
Name	           Form elements ke liye
Class Name	       Class attribute se element
Tag Name	       HTML tag se element
XPath	           Advanced element search
CSS Selector	   Powerful locator

Most used locators:

ID

Name

XPath

CSS Selector