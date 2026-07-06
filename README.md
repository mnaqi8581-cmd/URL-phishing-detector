URL Phishing Detector.

Overview -
The URL Phishing Detector is a web application built using Python and Flask that helps users identify potentially malicious or phishing URLs. The application analyzes the submitted URL using rule-based detection techniques and classifies it as Safe or Phishing. Every scan is stored in a SQLite database, allowing users to review previous results.

Features -
- Detects suspicious and phishing URLs using rule-based analysis.
- Simple and user-friendly web interface.
- Displays the phishing detection result instantly.
- Maintains scan history using SQLite.
- Lightweight and easy to set up.

Technologies Used -
- Python
- Flask
- HTML
- CSS
- SQLite

Project Structure - 

URL-Phishing-Detector/
│
├── app.py
├── detector.py
├── phishing.db
├── templates/
│   ├── index.html
│   └── history.html
├── static/
└── README.md

How It Works- 
1. The user enters a URL.
2. The application analyzes the URL using predefined phishing detection rules.
3. A phishing score is calculated based on suspicious characteristics.
4. The URL is classified as Safe or Phishing.
5. The result is displayed and stored in the database for future reference.


Installation - 
1. Clone the repository. git clone <repository-url>

2. Navigate to the project folder. cd URL-Phishing-Detector

3. Install the required dependencies. pip install flask

4. Run the application. python app.py

5. Open your browser and visit:http://127.0.0.1:5000

   
Future Enhancements- 
- Machine Learning-based phishing detection.
- URL reputation lookup.
- Domain WHOIS analysis.
- Real-time blacklist integration.
- User authentication and dashboard.
- Export scan reports.

Developed as a cybersecurity learning project to understand phishing detection techniques using Python and Flask.

## Author
**Mohammad Naqi Haider**

Aspiring Cybersecurity Professional with an interest in Application Security, Secure Software Development, and Vulnerability Assessment.
