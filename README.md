# 📱 DailyDo – Todo App (React Native + FastAPI)

A full-stack Todo Mobile Application built using **React Native (Expo)** and **FastAPI**.  
This assignment demonstrates:

- 🔐 Authentication (Signup + Login with JWT)
- 📡 API Integration (Secure token-based requests)
- 🧭 Navigation (React Navigation Bottom Tabs)
- 📝 Task Management (Create, list, toggle todos)
- 👤 User Profile (Fetch user details using token)


---

## 🚀 Tech Stack

### Frontend
- React Native (Expo)
- React Navigation
- Axios (API integration)
- AsyncStorage (token persistence)
- Vector Icons (UI enhancement)

### Backend
- FastAPI
- SQLAlchemy ORM
- JWT Authentication
- SQLite (local database)

---

## 🎯 Features

### 🔐 **Authentication**
- Signup
- Login
- JWT token stored securely
- Auto-login using stored token

### 📝 **Todo Features**
- Add new todos
- Fetch all todos
- Toggle completion
- Pull-to-refresh

### 👤 **Profile**
- View logged-in user details

### 🧭 **Navigation**
- Bottom Tab Navigation (Dashboard + Profile)

---

## 📸 App Screenshots

### Login Screen
![Login](./assets/screenshots/login.jpg)

### Signup Screen
![Signup](./assets/screenshots/signup.jpg)

### Dashboard
![Dashboard](./assets/screenshots/dashboard.jpg)
![Dashboard](./assets/screenshots/dashboard2.jpg)

### Profile
![Profile](./assets/screenshots/profile1.jpg)
![Profile](./assets/screenshots/profile2.jpg)

```

# 🛠 Installation & Setup
1. Clone the repo
```bash
git clone https://github.com/Vaibhav0x/DailyDo_backend.git
cd todo-app
```

2. 📱 Frontend Setup (React Native Expo)
```bash
#Install dependencies
npm install

#Start the app
npx expo start
```

Scan QR using Expo Go app.

3. 🖥 Backend Setup (FastAPI)
```bash
#Install dependencies
pip install -r requirements.txt

#Run FastAPI
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at:

**http://127.0.0.1:8000**

4. 🔗 API Endpoints
- Signup & Login: 
POST:/auth/signup   :Register user
POST:/auth/login    :Login & get token

- User
GET:/users/me	:Get current user

Todos
GET:/todos/	    :Get all todos
POST:/todos/	:Create todo
PUT:/todos/{id}/toggle	:Toggle todo completion


# 🧪 Testing

- Use Postman / Swagger docs to verify backend.
- Use Expo Go to run app and test all flows.

# 📜 License

- You are free to use, improve, and extend it.

