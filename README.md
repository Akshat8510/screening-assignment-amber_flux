# Agent Discovery & Usage Platform 🚀

A robust FastAPI-based system for registering, searching, and tracking usage for AI agents with built-in idempotency logic.

## 📸 System Preview

### API Status
![API Status](https://github.com/user-attachments/assets/64fef719-2868-41ba-9496-f5a39999a900) 
*The server running successfully on local host.*

### Interactive Documentation (Swagger UI)
![Swagger UI](https://github.com/user-attachments/assets/4f6f7ead-5fc2-4015-8911-89946f02b405)
*Test all endpoints directly via http://127.0.0.1:8000/docs*

---

## 🛠️ Features
- **Agent Registry**: Add agents with automatic tag generation (Bonus).
- **Smart Search**: Case-insensitive search across names and descriptions.
- **Idempotency**: Prevents double-counting of usage through `request_id` tracking.
- **Usage Aggregation**: Real-time summary of units consumed per agent.

## 🚀 How to Run Locally

1. **Clone the repo:**
   ```bash
   git clone https://github.com/Akshat8510/screening-assignment-amber_flux.git
   cd screening-assignment-amber_flux
