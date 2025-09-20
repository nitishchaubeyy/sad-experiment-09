# Experiment 9: Session Management for Web Applications

This project is a simple Flask web application built to demonstrate the principles of session management.

## Functionality

The application provides a basic login system to showcase how a user's state can be maintained across multiple requests.

1.  **Login (`/login`):** A user can log in with the credentials `admin` and `password`. Upon successful login, a server-side session is created.
2.  **Dashboard (`/dashboard`):** This is a protected route. It can only be accessed if a user has a valid session. If an unauthenticated user tries to access it, they are redirected to the login page.
3.  **Logout (`/logout`):** This route destroys the session, effectively logging the user out.

## Proof of Execution

The following screenshots demonstrate the application working as expected.

### 1. The Login Page
![Login Page](login.png)

---

### 2. Successful Login to the Dashboard
![Dashboard Page](dashboard.png)

---

### 3. Session Protection Proof
This screenshot proves that a logged-out user cannot access the protected `/dashboard` route and is correctly redirected back to the login page.
![Proof of Protection](proof.png)