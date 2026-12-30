# BriefReady

### Nothing gets assumed.

**Turn vague client requests into structured, reviewable project briefs.**

BriefReady is a project briefing tool that transforms unstructured client requests into organized project requirements, actionable deliverables and prioritized clarification questions.

It helps developers identify missing information, distinguish confirmed requirements from assumptions, and establish a clearer understanding of project expectations before development begins.

> **Project Status:** Prototype developed to demonstrate BriefReady's core functionality. The complete application, with additional features and capabilities, is planned for future development.

Developed by **Team 404 Brain Not Found** for the **HackTheFuture Hackathon**.

---

## The Problem

Project requirements often arrive through informal conversations, emails or chat messages. Important details such as features, deadlines, responsibilities and acceptance criteria may be unclear or completely missing.

When developers fill these gaps with assumptions, misunderstandings occur, expectations become misaligned, and unnecessary rework follows.

**BriefReady addresses this problem by making ambiguity visible before development begins.**

## Key Features

- **Original Request Preservation:** Keeps the client's original wording visible alongside the generated analysis, ensuring the source context is never lost.
- **AI-Powered Requirement Extraction:** Uses Google's Gemini API to identify deliverables, features, constraints, deadlines and responsibilities.
- **Requirement Classification:** Categorizes individual requirements as **Confirmed**, **Unclear** or **Missing**, with supporting evidence from the original request.
- **Vague Term Detection:** Identifies ambiguous expressions such as "simple", "soon" and "ASAP" that may lead to different interpretations.
- **Human-in-the-Loop Review:** Allows users to review, approve or reject extracted requirements rather than blindly accepting automated results.
- **Structured Project Brief:** Organizes extracted information into an editable brief and deliverables checklist, with unresolved details explicitly marked **To be confirmed**.
- **Client Clarification Questions:** Generates prioritized questions that help resolve uncertainties before development starts.

## Sample Projects & Demo Mode

BriefReady includes three predefined sample projects to demonstrate its workflow:

- **Bakery**
- **Gym**
- **Tutor**

Select a sample project and click **Analyze & Generate Brief** to explore the application.

**Demo fallback:** Each sample includes prepared fallback results. These are displayed when an API key is unavailable or a Gemini request fails. Sample data is clearly identified within the interface.

For custom project requests, a working Gemini API key is required.

## Accuracy & Reliability

BriefReady follows an evidence-oriented approach to reduce unsupported assumptions.

- Every extracted supporting quote is checked against the original project request using Python.
- If a quote cannot be found in the original request, the corresponding point is marked **Missing**.
- The presence of a matching quote does not automatically establish that the quote supports the requirement.
- Human review remains essential for validating extracted information and approving project requirements.

**The objective is not to eliminate human judgment, but to make better-informed decisions possible.**

## Technology Stack

| Technology | Purpose |
|---|---|
| HTML5 | Application structure |
| CSS3 | Interface styling and responsive design |
| JavaScript | Frontend interactions and dynamic updates |
| Python | Backend logic and validation |
| FastAPI | Backend API framework |
| Pydantic | Data validation and structured models |
| Google Gemini API | AI-powered requirement extraction |

## Getting Started

Follow these instructions to run BriefReady locally on Windows.

### Prerequisites

- Python installed on your system.
- A Google Gemini API key for custom project analysis.
- Git (optional, for cloning the repository).

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/BriefReady.git
cd BriefReady
```

### 2. Create a Virtual Environment

Open Windows PowerShell in the project directory:

```powershell
python -m venv venv
```

### 3. Install Dependencies

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.8-flash
```

Replace the placeholder with your actual Gemini API key.

### 5. Start the Application

Run the FastAPI development server:

```powershell
.\venv\Scripts\python.exe -m uvicorn main:app --reload
```

### 6. Open BriefReady

Visit the following address in your browser:

**http://127.0.0.1:8000**

You can now explore the application locally.

## Project Structure

```text
BriefReady/
│
├── main.py             # Backend logic, Gemini integration,
│                       # quote validation and sample data
│
├── static/
│   └── index.html      # Frontend interface and interactions
│
├── requirements.txt    # Python dependencies
│
├── .env                # Environment variables (not committed)
│
└── README.md           # Project documentation
```

## Privacy & Security

- Custom project requests are sent to Google's Gemini API when an API key is configured.
- Depending on the Google API account and service terms, submitted data may be processed or retained by Google.
- Avoid submitting confidential, sensitive or personally identifiable information.
- Application progress is stored locally in the browser.
- API credentials must be stored in `.env` and must never be committed to the public GitHub repository.
- Ensure `.env` is included in `.gitignore`.

## Future Development

BriefReady is currently a prototype. Future development aims to expand its capabilities through:

- More comprehensive AI-powered requirement analysis.
- Improved ambiguity and contradiction detection.
- Advanced project brief customization.
- Better requirement traceability and review workflows.
- Exportable project briefs and documentation.
- Enhanced project collaboration capabilities.

## Team

**Team 404 Brain Not Found**

Built with the goal of making project requirements clearer, development more predictable and client-developer communication more effective.

---

### BriefReady — Nothing gets assumed. Everything gets clarified.