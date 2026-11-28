<div align="center">

# 🛠️ Ollama IT Helpdesk AI Assistant

### A private, local AI helpdesk agent that checks laptop details, creates support tickets and tracks ticket status. Runs on your phone via a **QR code scan**.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Flet](https://img.shields.io/badge/Flet-Mobile%20%7C%20Desktop%20%7C%20Web-02569B?logo=flutter&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Llama%203.1%208B-000000)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite&logoColor=white)
![Local AI](https://img.shields.io/badge/AI-100%25%20Local-2E8B57)

</div>

---

## 📑 Table of Contents

- [✨ Features](#-features)
- [🧭 How It Works](#-how-it-works)
- [🧰 Tech Stack](#-tech-stack)
- [📂 Project Structure](#-project-structure)
- [🧠 The Three AI Tools](#-the-three-ai-tools)
- [🗄️ Database and Sample Data](#️-database-and-sample-data)
- [🚀 Getting Started (Step by Step)](#-getting-started-step-by-step)
- [📱 Run on Your Phone with a QR Code](#-run-on-your-phone-with-a-qr-code)
- [💬 Example Conversations](#-example-conversations)
- [⚙️ Configuration](#️-configuration)
- [🧯 Troubleshooting](#-troubleshooting)
- [⚠️ Limitations](#️-limitations)
- [🗺️ Ideas for Improvement](#️-ideas-for-improvement)
- [📄 License](#-license)

---

## ✨ Features

| | Feature | Description |
|---|---|---|
| 💬 | **Natural-language helpdesk** | Employees describe their problem in plain English and the AI decides what to do. |
| 💻 | **Laptop lookup** | Retrieve the brand, model, serial number and status of an employee's laptop. |
| 🎫 | **Ticket creation** | Create an IT support ticket with a description and a priority (Low, Medium or High). |
| 🔎 | **Ticket tracking** | Check the status of any ticket by its number. |
| 🔒 | **100% local AI** | Runs on Ollama on your own computer. No cloud AI service and no API key. |
| 📱 | **Phone-ready** | Scan a QR code and use the app on your phone through the Flet mobile app. |
| 🖥️ | **Also runs on desktop and web** | The same code works as a desktop window or in a browser. |
| 🛡️ | **Guarded answers** | The AI must use tools for database facts and must never invent employee data, ticket IDs or statuses. |

---

## 🧭 How It Works

```mermaid
flowchart LR
    P["📱 Phone<br/>Flet app (display only)"] <-->|"same Wi-Fi"| M["main.py<br/>Flet interface<br/>(runs on your computer)"]
    M --> A["ai_agent.py<br/>chat_with_agent()"]
    A <--> O["🦙 Ollama<br/>llama3.1:8b"]
    A --> T["helpdesk_tools.py<br/>3 tools"]
    T <--> D[("SQLite<br/>helpdesk.db")]
```

1. You type a message on your phone (or desktop).
2. `main.py` sends the conversation to `chat_with_agent()` in a background thread, so the screen never freezes.
3. The agent sends the conversation, the system rules and the three tool definitions to the **Llama 3.1** model running in Ollama.
4. If the model wants data, it asks for a tool. Python runs that tool against the SQLite database and returns the result.
5. The model explains the result in friendly language. This loop repeats up to **5 times** per message.

> 💡 **Important:** when you use the QR code, the **app logic, database and AI all run on your computer**. Your phone is only the screen. So your computer must stay on, and Ollama must be running on it.

---

## 🧰 Tech Stack

| Tool | Used for |
|---|---|
| **Python** | Application logic |
| **Flet** | User interface for mobile, desktop and web from one Python codebase |
| **Ollama** + **Llama 3.1 8B** | Local large language model with tool calling |
| **ollama** (Python package) | Talking to the Ollama server |
| **SQLite** | Storing employees and tickets |

---

## 📂 Project Structure

```text
ollama-helpdesk-ai-assistant/
├── main.py              # 🖥️ Flet chat interface (entry point)
├── ai_agent.py          # 🤖 System prompt, tool definitions and the tool-calling loop
├── helpdesk_tools.py    # 🛠️ The 3 tools that read and write the database
├── database.py          # 🗄️ Tables and sample employees
├── config.py            # ⚙️ Model name, Ollama address, database path
├── requirements.txt     # 📋 Dependencies
├── .gitignore           # 🚫 Keeps the database and private files out of GitHub
└── README.md
```

`helpdesk.db` is created automatically the first time the database is initialised.

---

## 🧠 The Three AI Tools

| Tool | Inputs | What it does |
|---|---|---|
| `check_laptop_details` | `employee_id` | Returns the employee's name, department, laptop brand, model, serial number and status. |
| `create_support_ticket` | `employee_id`, `issue_description`, `priority` | Saves a new ticket as **Open** and returns its ticket number. |
| `check_ticket_status` | `ticket_id` | Returns the ticket's details, priority, status and creation time. |

### Rules the AI follows

- Ask for the employee ID if it is missing.
- Never invent employee information, ticket IDs or statuses.
- Collect an employee ID and a clear issue description before creating a ticket.
- Use **Medium** priority when you don't say otherwise.
- Explain any error from a tool clearly.

---

## 🗄️ Database and Sample Data

### Tables

| Table | Columns |
|---|---|
| `employees` | `employee_id` (primary key), `employee_name`, `department`, `laptop_brand`, `laptop_model`, `serial_number`, `laptop_status` |
| `support_tickets` | `ticket_id` (auto number), `employee_id` (linked to employees), `issue_description`, `priority`, `status` (default Open), `created_at` |

### Sample employees

| Employee ID | Name | Department | Laptop | Status |
|---|---|---|---|---|
| `EMP101` | Rahul Sharma | IT | Dell Latitude 5420 | Active |
| `EMP102` | Priya Das | Finance | HP EliteBook 840 | Active |
| `EMP103` | Amit Roy | HR | Lenovo ThinkPad E14 | Under Maintenance |

---

## 🚀 Getting Started (Step by Step)

### ✅ Prerequisites

- **Python 3.10 or newer**
- **pip**
- **Ollama** installed on your computer: [ollama.com/download](https://ollama.com/download)
- Enough free memory for an 8-billion-parameter model (about **8 GB of RAM** is a sensible minimum; a download of roughly 5 GB)

---

### Step 1 · Get the project

```bash
git clone <your-repository-url>
cd ollama-helpdesk-ai-assistant
```

Or download the ZIP and extract it.

---

### Step 2 · Create a virtual environment

**Windows (PowerShell)**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

✅ You should see `(.venv)` at the start of your prompt.

---

### Step 3 · Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

### Step 4 · Download the AI model 🦙

Make sure Ollama is installed and running, then pull the model used by this project:

```bash
ollama pull llama3.1:8b
```

Check that it's available:

```bash
ollama list
```

---

### Step 5 · Create the database 🗄️

```bash
python database.py
```

You should see:

```text
Database initialized successfully.
```

This creates `helpdesk.db` with the three sample employees. It is safe to run again; existing employees are not duplicated.

---

### Step 6 · Launch the app 🚀

**On your computer (desktop window)**

```bash
flet run main.py
```

**In your browser**

```bash
flet run --web main.py
```

Want it on your phone? Continue to the next section.

---

## 📱 Run on Your Phone with a QR Code

Flet has a free companion app that shows your project on a phone while the code runs on your computer.

### What you need

- Your **phone and computer on the same Wi-Fi or local network**
- The **Flet app** on your phone:
  - 🤖 Android: install **Flet** from the Google Play Store
  - 🍎 iPhone / iPad: install **Flet** from the App Store
- **Ollama running** on your computer (Step 4 done)
- The database created (Step 5 done)

### Steps

1. In your project folder, with the virtual environment active, run:

   **Android**
   ```bash
   flet run --android main.py
   ```

   **iPhone / iPad**
   ```bash
   flet run --ios main.py
   ```

2. A **QR code** appears in your terminal.
3. Open your phone's **Camera** app and point it at the QR code.
4. Tap the link that appears. It opens the project inside the **Flet** app.
5. Start chatting with your helpdesk assistant! 🎉

### Handy tips

| Tip | Detail |
|---|---|
| 🔄 **Live updates** | Edit and save your code and the phone refreshes automatically. |
| ➕ **Manual connection** | If the camera doesn't open the link, tap the **+** button in the Flet app and type the project URL shown in your terminal. |
| 🏠 **Back to the home screen (Android)** | Long-press with three fingers or shake the phone. |
| 🔌 **Keep the computer on** | Closing the terminal or putting the computer to sleep stops the app. |

---

## 💬 Example Conversations

| You say | What happens |
|---|---|
| *"What laptop does EMP101 have?"* | Runs `check_laptop_details` and shows the Dell Latitude 5420 details. |
| *"Check my laptop."* | The AI asks for your employee ID first. |
| *"My laptop screen is flickering. I'm EMP102."* | The AI creates a ticket with Medium priority and tells you the ticket number. |
| *"This is urgent, EMP103's laptop won't start. High priority please."* | Creates a High priority ticket. |
| *"What's the status of ticket 1?"* | Runs `check_ticket_status` and reports the details. |
| *"Check ticket 999."* | Reports clearly that no such ticket exists. |

> 💡 The send button (paper plane) sends your message. The text box allows several lines.

---

## ⚙️ Configuration

All settings are in `config.py`:

| Setting | Default | Meaning |
|---|---|---|
| `OLLAMA_MODEL` | `llama3.1:8b` | The model used. Any Ollama model that supports tool calling can be used (pull it first). |
| `OLLAMA_HOST` | `http://localhost:11434` | Where Ollama runs. Can be overridden with the `OLLAMA_HOST` environment variable. |
| `DATABASE_PATH` | `helpdesk.db` in the project folder | Where the SQLite file is stored. |
| `MAX_HISTORY_MESSAGES` | `20` | How many recent messages the AI remembers. |

### Adding more employees

Add rows to the `sample_employees` list in `database.py`, then run `python database.py` again. Existing employees are kept.

---

## 🧯 Troubleshooting

| Problem | Fix |
|---|---|
| "Unable to connect to the AI service" | Start Ollama (open the Ollama app or run `ollama serve`) and try again. |
| `model "llama3.1:8b" not found` | Run `ollama pull llama3.1:8b`. |
| `no such table: employees` | Run `python database.py` to create the tables. |
| No QR code appears | Use `flet run --android main.py` or `flet run --ios main.py`. Plain `flet run main.py` opens a desktop window. |
| Phone can't connect after scanning | Make sure phone and computer share the **same Wi-Fi**. Guest networks and some office or college Wi-Fi block device-to-device traffic. A phone hotspot shared with the computer works well. |
| Connection blocked on Windows | Allow Python through Windows Firewall when prompted (private networks). |
| VPN is active | Turn off the VPN on the computer and phone while testing. |
| Camera doesn't open the link | Use the **+** button in the Flet app and enter the URL shown in the terminal. |
| `AttributeError: module 'flet' has no attribute 'run'` | Your Flet version is too old for this code. Upgrade with `pip install --upgrade flet`. |
| Slow replies | An 8B model on CPU can take a while. Close other heavy programs or try a smaller model. |
| AI picks the wrong tool or ignores a rule | Small models are less reliable. Rephrase the request, or try a larger model that supports tools. |
| `flet` command not found | Use `python -m flet run main.py`, or check that the virtual environment is active. |

---

## ⚠️ Limitations

- 🔓 **No login.** Anyone who can use the app can look up any employee's laptop details by ID and create tickets. This is a demo, not a secure production system.
- 💻 **The computer does the work.** In QR-code mode, the phone is only a display, so the computer must stay on, awake and on the same network.
- 🧠 **Conversation history isn't saved.** The chat is kept in memory and clears when the app restarts. The database (employees and tickets) is permanent.
- 🎫 **Tickets can't be updated or closed** from the app. New tickets stay "Open", and there is no tool to list all tickets.
- 🤖 **Small local models can make mistakes**, such as misreading a request or skipping a rule. Always verify important information.
- 📦 **Building a standalone phone app is a different setup.** A packaged APK or IPA would run on the phone itself, where `localhost` points to the phone, not your computer, so you would need to point `OLLAMA_HOST` at a reachable machine and handle the database location.
- 🎓 Sample data only: three employees.

---

## 🗺️ Ideas for Improvement

- [ ] Add employee login or PIN verification before showing laptop details
- [ ] Add tools to list a user's tickets, update status and close tickets
- [ ] Add more IT tools (password reset guidance, software requests, asset inventory)
- [ ] Add a knowledge base the AI can search for common fixes
- [ ] Save chat history per user
- [ ] Stream the AI's reply word by word
- [ ] Let users pick the model from a settings menu
- [ ] Add an admin dashboard for IT staff to see all tickets
- [ ] Add automated tests for the three tools
- [ ] Package as a standalone Android app with `flet build apk`

---

## 📄 License

No license is currently specified. Add a `LICENSE` file (for example MIT) before sharing or redistributing the project.

---

<div align="center">

**Built with Flet 🐦 · Powered by Ollama 🦙 · Your data stays on your machine 🔒**

⭐ If this project helped you, consider giving it a star!

</div>
