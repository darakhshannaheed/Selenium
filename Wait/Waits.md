Selenium Waits – Notes
1️⃣ Waits kya hote hain?

Jab website load hone me time leti hai, tab Selenium kabhi-kabhi element ko jaldi find kar leta hai aur error aa jata hai.

Is problem ko solve karne ke liye Waits use karte hain.

Waits Selenium ko bolte hain:

"Element load hone tak thoda wait karo."

2️⃣ Waits ke Types

Selenium me mainly 3 types ke waits hote hain:

Wait Type	Use
Hard Wait	Fixed time wait
Implicit Wait	Global wait
Explicit Wait	Specific element wait
3️⃣ Hard Wait (time.sleep)

Ye simplest wait hai.

import time
time.sleep(5)

Meaning:

Program 5 seconds rukega.

Problem:

Har case me same time wait karega

Professional automation me avoid karte hain

4️⃣ Implicit Wait

Implicit wait Selenium ko bolta hai:

Element milne tak kuch seconds tak wait karo.

Example:

driver.implicitly_wait(10)

Meaning:

Agar element turant nahi mila to Selenium 10 seconds tak wait karega.

Example script:

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.implicitly_wait(10)

driver.get("https://the-internet.herokuapp.com/login")

username = driver.find_element(By.ID, "username")
username.send_keys("tomsmith")

driver.quit()


5️⃣ Explicit Wait (Professional Method)

Explicit wait specific element ke liye wait karta hai.

Example:

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

Example code:

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/login")

wait = WebDriverWait(driver, 10)

username = wait.until(
EC.presence_of_element_located((By.ID, "username"))
)

username.send_keys("tomsmith")

driver.quit()

Meaning:

Selenium 10 seconds tak wait karega jab tak username field appear na ho jaye.

6️⃣ Important Wait Conditions

Common conditions:

Condition	Meaning
presence_of_element_located	Element DOM me present hai
visibility_of_element_located	Element visible hai
element_to_be_clickable	Element clickable hai

Example:

EC.element_to_be_clickable((By.ID, "login"))
7️⃣ Real Automation Rule

Automation testers usually use:

Explicit Wait ✔

Implicit Wait ✔

Hard Wait ❌ (avoid)

8️⃣ Small Practice Example

Practice website:
The Internet

Example script:

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/login")

wait = WebDriverWait(driver, 10)

username = wait.until(
EC.visibility_of_element_located((By.ID, "username"))
)

username.send_keys("tomsmith")

driver.quit()
9️⃣ Tumne Ab Tak Selenium Me Kya Seekh Liya

Darakhshan, ab tak tum:

✔ Browser automation
✔ Element locators
✔ XPath
✔ Login automation
✔ Waits

seekh chuki ho.

Ye Selenium basics ka strong foundation hai.