# 🔐 Password Cracking & Credential Attack Suite

A comprehensive cybersecurity project designed to simulate real-world password attacks and analyze credential security in a controlled and ethical environment.

This toolkit demonstrates how attackers attempt to crack passwords and how defenders can evaluate and strengthen authentication systems.

---

## 🎯 Project Objective

Weak passwords are one of the most exploited vulnerabilities in cybersecurity. This project aims to:

- Understand password cracking techniques
- Simulate dictionary and brute-force attacks
- Analyze password strength using entropy
- Demonstrate secure password practices
- Provide a practical learning environment for cybersecurity students

---

## 🚀 Features

### 🔹 Dictionary Attack
- Generates custom wordlists using:
  - Name + DOB combinations
  - Common patterns and mutations
- Attempts password cracking using generated wordlists
- Optimized with progress tracking

---

### 🔹 Brute Force Attack
- Simulates brute-force password cracking
- Supports configurable password length range
- Real-time progress bar visualization
- Performance-safe limits to avoid system crashes

---

### 🔹 Password Strength Analyzer
- Evaluates:
  - Length
  - Character diversity
  - Entropy (mathematical strength)
- Classifies passwords:
  - Weak
  - Medium
  - Strong

---

### 🔹 Hashing System
- Uses SHA-256 hashing
- Demonstrates secure password storage concepts

---

### 🔹 Linux Hash Extraction (Demo)
- Reads `/etc/shadow` file (requires sudo)
- Demonstrates how password hashes are stored in Linux systems

---

### 🔹 Report Generation
- Generates structured output including:
  - Password cracked status
  - Time taken
  - Strength rating
  - Entropy value

---

## 🛠️ Technologies Used

- **Python 3**
- Standard Libraries:
  - `itertools`
  - `hashlib`
  - `time`
  - `math`
  - `os`

---

## ⚙️ Installation & Setup

```bash
git clone https://github.com/alberttomjoby-alt/password-cracking-suite.git
cd password-cracking-suite
python3 main.py
