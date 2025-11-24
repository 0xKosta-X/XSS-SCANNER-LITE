🕵️‍♂️ XSS-Scanner-Lite

A fast, lightweight reflected XSS detection tool written in Python.








🚀 Features

🔍 Detects reflected XSS vulnerabilities

⚡ Extremely lightweight & fast

🔧 Simple command-line usage

🛡️ Uses URL encoding to avoid filter blocks

🌐 Works on any GET-based input parameter

📦 Installation

Make sure Python is installed.

git clone https://github.com/0xKosta-X/xss-scanner-lite.git

cd xss-scanner-lite

▶️ Usage

Run the script with a URL that contains a query parameter:

python main.py "https://example.com/search?q="


Example:

python main.py "https://testphp.vulnweb.com/listproducts.php?cat="

🧠 How It Works

Injects a JavaScript payload into the target parameter

Sends an HTTP GET request

Scans the response for payload reflection

Flags it as vulnerable or safe

🔬 Sample Output
[+] Possible XSS vulnerability found!
Payload reflected successfully.


or:

[-] No reflected XSS found.

📁 Project Structure
xss-scanner-lite/
│── main.py
│── README.md
│── LICENSE
│── .gitignore

📝 License

This project is licensed under the MIT License — free to use, modify, and share.

🧑‍💻 Author

0xKosta-X
Cybersecurity • Python • Pentesting Tools