# FastAPI Chat Application (WebSocket + Frontend)

This project is a real-time **Chat Application** built using **FastAPI** with **WebSockets** for instant communication and a simple **frontend (HTML, CSS, JavaScript)** for user interaction.
It demonstrates how to move beyond basic REST APIs and build **real-time systems** where data is pushed instantly between clients without refreshing the page.
---

## 🚀 Overview

This project focuses on building a live chat system where multiple users can connect and exchange messages in real time.
It covers:
* Real-time communication using WebSockets
* Backend handling of multiple client connections
* Frontend integration with WebSocket APIs
* Broadcasting messages to all connected users
---

## ⚙️ Features

* Real-time messaging (no page reload required)
* Multiple users can connect simultaneously
* Instant message broadcasting
* WebSocket connection handling
* Simple and interactive frontend UI
* Lightweight and fast backend using FastAPI
---

## 🛠️ Tech Stack
* **Backend**: FastAPI
* **Language**: Python
* **Frontend**: HTML, CSS, JavaScript
* **Protocol**: WebSockets
* **Server**: Uvicorn
---

## 📌 How It Works

1. Client connects to the server using WebSocket
2. Server stores active connections
3. When a user sends a message:

   * Server receives it
   * Broadcasts it to all connected clients
4. All users see messages instantly
---

## ▶️ How to Run

1. Run the server:

   ```
   uvicorn main:app --reload
   ```
2. Open in browser:

   ```
   http://127.0.0.1:8000
   ```
---

## 🧠 What This Project Teaches

Most beginners only build CRUD APIs. That’s not enough.
This project forces you to understand:

* Difference between HTTP (request-response) and WebSockets (real-time)
* Managing multiple client connections
* Broadcasting data efficiently
* Integrating backend with frontend
---

## 💥 Reality Check

This is a basic real-time system, not production-ready:

* No authentication → anyone can join
* No message storage → chats are lost on refresh
* No scaling → breaks with many users

If you want real-world chat systems, you need:

* Redis / message queues
* Persistent databases
* Authentication and security

---

## 📎 Conclusion

This project demonstrates how to build a real-time chat application using FastAPI and WebSockets with a simple frontend. It’s a strong step forward from basic APIs and introduces core concepts used in modern real-time applications.
