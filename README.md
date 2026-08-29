# 🌐 Language Preservation System

A collection of Python-based applications developed for the **Advanced Python Laboratory**, based on the domain of **Language Preservation**.

The repository demonstrates different approaches to building interactive applications in Python, including **PyQt6 desktop GUI development, Streamlit web application development, text file handling, input validation, and CRUD operations**.

The applications are designed around maintaining and managing language-related records such as words, meanings, languages, contributors, and approval status.

---

## 📌 Applications Included

This repository contains three applications:

| Application                        | Technology                | Purpose                                                         |
| ---------------------------------- | ------------------------- | --------------------------------------------------------------- |
| 🖥️ Language Preservation GUI      | PyQt6                     | Desktop-based language record management                        |
| 🌐 Language Preservation Dashboard | Streamlit                 | Interactive language data visualization and exploration         |
| 📁 Language Record Manager         | Streamlit + File Handling | Create, read, append, search, update, delete and backup records |

---

# 🖥️ 1. Language Preservation GUI

### PyQt6 Desktop Application

The first application is a desktop-based GUI developed using **PyQt6**.

It provides an interactive interface for entering and managing language preservation records. The application demonstrates GUI design, input validation, signals and slots, event handling, and dialog boxes.

### ✨ Features

* User-friendly PyQt6 interface
* Language record entry
* Input validation
* Data processing
* Submit functionality
* Clear/reset functionality
* Exit confirmation
* Success, warning and error messages
* Search and display functionality
* User activity reporting
* Event handling
* Signals and slots
* Object-oriented programming

### 📚 Concepts Demonstrated

* PyQt6 Widgets
* Layout Managers
* Signals and Slots
* Event Handling
* Input Validation
* Regular Expressions
* Dialog Boxes
* Classes and Objects
* Inheritance
* Polymorphism
* Exception Handling

### ▶️ Run

Install PyQt6:

```bash
pip install PyQt6
```

Run the application:

```bash
python language_preservation_pyqt6.py
```

---

# 🌐 2. Language Preservation Dashboard

### Streamlit Application

The second application is an interactive **Streamlit web application** for exploring language preservation data.

The application provides a welcome/about page followed by interactive functionality through the sidebar.

### ✨ Features

* Welcome/About page
* Sidebar navigation
* Language data display
* Interactive widgets
* Data filtering
* Meaningful statistics
* Data visualization
* Interactive user controls
* JSON data processing

### 📊 Data

The application uses a JSON dataset containing language records.

Example record:

```json
{
    "id": 1,
    "word": "mane",
    "meaning": "house",
    "language": "Kannada",
    "status": "Approved"
}
```

### 📚 Concepts Demonstrated

* Streamlit
* JSON processing
* Python dictionaries
* Pandas
* Data visualization
* Interactive widgets
* User interaction
* Data filtering

### ▶️ Run

Install the required libraries:

```bash
pip install streamlit pandas
```

Run:

```bash
streamlit run app.py
```

The application will open in the browser.

---

# 📁 3. Language Record Manager

### Streamlit + Text File Handling

The third application combines **Streamlit GUI development with Python text file handling**.

It maintains language preservation records in a text file and provides an interactive interface for performing different file operations.

### ✨ Features

The application supports:

* Create a data file
* Read all records
* Append new records
* Search for records
* Update existing records
* Delete records
* Create a backup copy
* Input validation
* Error handling
* Success and warning messages

### 📂 File Operations

The application demonstrates the use of different file opening modes:

```text
w    → Write
r    → Read
a    → Append
r+   → Read and Write
w+   → Write and Read
```

### 🔧 File Handling Methods

The following Python file methods are demonstrated:

```text
read()
readline()
readlines()
write()
writelines()
seek()
tell()
close()
```

### 🔐 Input Validation

Regular expressions are used where appropriate to validate user input and ensure that records contain valid information.

### 📚 Concepts Demonstrated

* Text file handling
* CRUD operations
* File modes
* File methods
* Regular expressions
* User-defined functions
* Exception handling
* Streamlit
* Modular programming

### ▶️ Run

Install Streamlit:

```bash
pip install streamlit
```

Run the application:

```bash
streamlit run file_operations.py
```

---

# 🗂️ Repository Structure

```text
Language-Preservation/
│
├── README.md
│
├── language_preservation_pyqt6.py
│
├── app.py
│
├── file_operations.py
│
├── language_data.json
│
└── language_records.txt
```

> The exact filenames can be changed according to the files uploaded to the repository.

---

# 🛠️ Technologies Used

| Technology          | Purpose                     |
| ------------------- | --------------------------- |
| Python              | Application development     |
| PyQt6               | Desktop GUI                 |
| Streamlit           | Web-based GUI               |
| Pandas              | Data processing             |
| JSON                | Data storage and processing |
| Regular Expressions | Input validation            |
| Matplotlib          | Data visualization          |
| Git                 | Version control             |
| GitHub              | Source code management      |

---

# 📦 Installation

Clone the repository:

```bash
git clone <YOUR-GITHUB-REPOSITORY-URL>
```

Navigate to the project directory:

```bash
cd Language-Preservation
```

Install the required packages:

```bash
pip install PyQt6 streamlit pandas matplotlib
```

---

# ▶️ Running the Programs

### PyQt6 Application

```bash
python language_preservation_pyqt6.py
```

### Streamlit Application

```bash
streamlit run app.py
```

### File Operations Application

```bash
streamlit run file_operations.py
```

---

# 🎯 Learning Objectives

This repository demonstrates the practical application of Python programming concepts in a real-world domain.

The major learning outcomes include:

* Designing graphical user interfaces
* Developing interactive web applications
* Managing structured and unstructured data
* Performing file operations
* Implementing CRUD functionality
* Validating user input
* Handling exceptions
* Using user-defined functions
* Processing JSON data
* Creating meaningful data visualizations
* Applying object-oriented programming concepts

---

# 🌱 About the Domain

**Language Preservation** focuses on digitally maintaining linguistic information so that words, meanings, and language-related records can be stored, managed, and explored.

The domain was selected because it provides a meaningful real-world application for demonstrating Python programming, data management, GUI development, and interactive data analysis.

---


## ⭐ Advanced Python Laboratory

This repository was developed as part of the **Advanced Python Laboratory** coursework to demonstrate practical implementation of Python programming concepts through domain-based applications.
