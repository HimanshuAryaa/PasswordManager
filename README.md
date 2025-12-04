# 🔐 Password Manager (Python GUI Project)

A secure, modern Python Password Manager built with CustomTkinter and MySQL. The app provides user authentication, password storage, and a built-in password generator with customizable options, all displayed in an elegant dark-themed UI.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-5.0+-green.svg)
![MySQL](https://img.shields.io/badge/MySQL-8.0+-orange.svg)
![MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📌 Features

* 👤 **User Authentication System** - Register & Login with secure credentials
* 🔒 **Password Storage** - Save unlimited passwords with account names & usernames
* 🎲 **Built-in Password Generator** - Create strong passwords with customizable length & character sets
* 🗂️ **Multi-User Support** - Each user has isolated password storage
* 📊 **Clean Table View** - View all saved passwords in an organized, scrollable table
* 🛡️ **Duplicate Prevention** - Prevents saving duplicate account entries
* 🎨 **Modern Dark UI** - Built with CustomTkinter for a sleek experience
* ⚡ **Real-time Updates** - Instant refresh after adding new passwords

## 🛠️ Technologies Used

* **Python 3**
* **CustomTkinter** (Modern UI)
* **Tkinter** (Base GUI components)
* **PyMySQL** (Database connection)
* **MySQL** (Database)
* **Random & String** (Password generation)

## 🏗️ Project Structure

```
PasswordManager/
│──assets/                  # Screenshots & images
│     ├── dashboard.png
│     ├── generator.png
│     ├── start.png
│── passwordManager.py      # Main GUI application
│── passwordGenerator.py    # Password generation logic
│── database.py             # Database operations & setup
│── README.md
```

## 🖼️ Screenshots

### 🏠 Login & Registration Page
![start](assets/start.png)
*Side-by-side panels for new user registration and existing user login*

### 🔐 Password Dashboard
![dashboard](assets/dashboard.png)
*Add passwords on the left, view saved passwords in a table on the right*

### 🎲 Password Generator Popup
![generator](assets/generator.png)

*Customizable password generator with length and character options*

## 🚀 How to Run

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/PasswordManager.git
cd PasswordManager
```

2. **Install dependencies:**
```bash
pip install customtkinter pymysql
```

3. **Setup MySQL Database:**
   - Install MySQL server on your machine
   - Update database credentials in `database.py`:
   ```python
   conn = pymysql.connect(host='localhost', port=3306, user='root', passwd='your_password')
   ```

4. **Run the application:**
```bash
python passwordManager.py
```

## 📦 Features Breakdown

### 🔹 User Authentication
- **Register**: Create new account with username and password
- **Login**: Secure login with credential verification
- **Multi-user**: Each user has their own password vault

### 🔹 Password Management
- **Add Passwords**: Store account name, username, and password
- **View Passwords**: Scrollable table displaying all saved credentials
- **Duplicate Check**: Prevents saving same account-username combination

### 🔹 Password Generator
- **Customizable Length**: Set desired password length
- **Character Options**:
  - Include/exclude Digits (0-9)
  - Include/exclude Uppercase letters (A-Z)
  - Include/exclude Lowercase letters (a-z)
  - Include/exclude Special symbols (!@#$%...)
- **Auto-Insert**: Generated password automatically fills the password field
- **Guaranteed Variety**: Ensures at least one character from each selected category

## 🧰 Usage Example

### Register & Login
```
1. Launch app → Registration panel appears
2. Enter username & password (with confirmation)
3. Click "Register"
4. Login with your new credentials
```

### Add a Password
```
1. After login → Dashboard appears
2. Enter Account Name (e.g., "Gmail")
3. Enter Username (e.g., "user@gmail.com")
4. Enter Password or click "Open Password Generator"
5. Click "Save"
```

### Generate Strong Password
```
1. Click "Open Password Generator"
2. Enter desired length (e.g., 16)
3. Select character types (digits, uppercase, etc.)
4. Click "Generate"
5. Password automatically inserted into field
```

## 🗄️ Database Schema

### Users Table
```sql
CREATE TABLE users (
    Id INT PRIMARY KEY AUTO_INCREMENT,
    Username VARCHAR(50) UNIQUE,
    Password VARCHAR(255)
);
```

### Data Table
```sql
CREATE TABLE data (
    Id INT PRIMARY KEY AUTO_INCREMENT,
    UserID INT NOT NULL,
    AccountName VARCHAR(255),
    Username VARCHAR(255),
    Password VARCHAR(255)
);
```

## 🚀 Future Improvements

* 🔐 Add password hashing & encryption
* 📋 Add copy-to-clipboard functionality
* 🔍 Add search/filter passwords
* 📝 Add edit & delete password options
* 📤 Export passwords to encrypted file
* 🔑 Add password strength indicator
* 🌐 Add browser extension integration
* 📱 Add mobile app version

## 👨‍💻 Author

**Himanshu Arya**  
🔗 LinkedIn: [himanshuaryaa](https://linkedin.com/in/himanshuaryaa)  
🐙 GitHub: [HimanshuAryaa](https://github.com/HimanshuAryaa)

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

⭐ If you like this project, don't forget to star the repo!

**⚠️ Disclaimer:** This application is for educational purposes. Always follow security best practices when handling sensitive data.