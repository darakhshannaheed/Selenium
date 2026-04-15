Selenium Automation with Python – Notes (Part 1)
1. What is Selenium

Selenium ek web automation tool hai jo browser ko automatically control karta hai.

Selenium ki help se hum browser me ye kaam automate kar sakte hain:

Browser open karna

Website open karna

Web elements find karna

Text type karna

Buttons click karna

Forms submit karna

Automation testing ka main purpose hai manual testing ka time bachana aur repetitive tasks automate karna.

2. Required Libraries

Selenium use karne ke liye Python me kuch libraries import karni padti hain.

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

Explanation:

webdriver → browser control karta hai

By → webpage elements locate karne ke liye use hota hai

time → delay add karne ke liye use hota hai

3. Browser Launch Karna

Browser open karne ke liye WebDriver use karte hain.

driver = webdriver.Chrome()

Explanation:

Ye command Chrome browser launch karta hai.

driver variable browser session ko store karta hai.

Automation me saare actions driver ke through hote hain.

4. Website Open Karna

Website open karne ke liye get() method use karte hain.

driver.get("https://www.wikipedia.org")

Explanation:

get() method browser me specified URL open karta hai.

Example output:

Browser open hoga aur Wikipedia homepage load ho jayega.

5. Element Locate Karna (Locator Concept)

Webpage me bahut elements hote hain jaise:

textbox

button

link

image

Selenium ko batana padta hai kaunsa element use karna hai.

Is process ko locator kehte hain.

Example:

search_box = driver.find_element(By.ID, "searchInput")

Explanation:

find_element() webpage me element search karta hai

By.ID locator type hai

"searchInput" element ka ID attribute hai

HTML example:

<input id="searchInput" name="search">

Yaha attribute hai:

id = searchInput

Isliye locator use kiya:

By.ID, "searchInput"
6. Text Type Karna

Element milne ke baad us par actions perform kar sakte hain.

Textbox me text type karne ke liye:

search_box.send_keys("Python programming")

Explanation:

send_keys() keyboard typing simulate karta hai.

Output:

Search box me Python programming type ho jayega.

7. Delay Add Karna

Kabhi-kabhi page load hone me time lagta hai.

Isliye delay add karte hain.

time.sleep(3)

Explanation:

Program 3 seconds wait karega.

Automation practice me ye helpful hota hai.

8. Browser Close Karna

Automation complete hone ke baad browser close karna important hai.

driver.quit()

Explanation:

Browser session close ho jata hai

WebDriver stop ho jata hai

9. Complete Example Code
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.wikipedia.org")

time.sleep(3)

search_box = driver.find_element(By.ID, "searchInput")

search_box.send_keys("Python programming")

time.sleep(5)

driver.quit()
10. Program Execution Flow

Script run hone par ye steps follow hote hain:

Python script start hoti hai

Chrome browser open hota hai

Wikipedia website open hoti hai

Selenium search box locate karta hai

Search box me text type hota hai

Program 5 seconds wait karta hai

Browser close ho jata hai