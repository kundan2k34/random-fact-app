# Random Fact App

A simple Python application that fetches random facts from a public API and stores them in a text file.  
This project is containerized using Docker.

---

## Features

- Fetch random facts using API
- Save facts into a text file
- Docker support
- Beginner-friendly Python project

---

## Technologies Used

- Python
- Requests Library
- Docker
- REST API

---

## Project Structure

```text
random-fact-app/
│
├──.gitignore
├── Dockerfile
├── README.md
├── app.py
├── facts.txt
└── requirements.txt

Installation

Clone Repository:
git clone https://github.com/kundan2k34/random-fact-app.git

Move into Project Folder:
cd random-fact-app

Install Dependencies:
pip install -r requirements.txt

Run Application:
python app.py

Docker Setup:
Build Docker Image
docker build -t factapp .

Run Docker Container:
docker run factapp

Example Output
Random Fact:
Honey never spoils.

API Used:
https://uselessfacts.jsph.pl/

Author
Kundan Kumar
