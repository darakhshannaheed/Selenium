🔹 presence_of_element क्या है?

👉 Simple:
“Element DOM में aa gaya hai ya nahi” check करता है

⚠️ Important Difference
1. presence_of_element_located
EC.presence_of_element_located((By.ID, "username"))

👉 मतलब:

Element HTML में मौजूद है ✔
BUT visible हो जरूरी नहीं ❌
2. visibility_of_element_located
EC.visibility_of_element_located((By.ID, "username"))

👉 मतलब:

Element मौजूद ✔
Screen पे दिख भी रहा है ✔
3. element_to_be_clickable
EC.element_to_be_clickable((By.ID, "login"))

👉 मतलब:

Visible ✔
Click भी कर सकते हो ✔
🔥 कब क्या use करें?
Situation	Use
बस exist check करना	presence_of_element
visible चाहिए	visibility_of_element
click करना है	element_to_be_clickable



Real Rule (remember this)

👉

Typing → visibility_of_element
Clicking → element_to_be_clickable
⚡ Example (best practice)
search_box = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "q"))
)
🔥 One Line Summary

👉
presence = mila ya nahi
visibility = dikha ya nahi
clickable = use kar sakte ho ya nahi