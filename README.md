# Privacy Guardian

### AI-Powered Data Leakage Detection and Prevention System

Privacy Guardian is a full-stack cybersecurity project designed to identify sensitive information in documents, calculate privacy risk scores, and help users selectively redact confidential information before sharing.

## Project Objectives

- Detect personally identifiable information (PII).
- Identify sensitive information in uploaded documents.
- Calculate document privacy risk scores.
- Allow users to selectively redact sensitive information.
- Generate privacy-protected documents.
- Provide a dashboard and scan history.

## Technology Stack

### Frontend
- React.js
- Vite
- JavaScript
- CSS
- Axios
- React Router

### Backend
- Node.js
- Express.js
- MongoDB
- Mongoose
- JWT Authentication
- bcryptjs
- Multer

### AI Engine
- Python
- FastAPI
- Microsoft Presidio
- spaCy
- Regular Expressions

## Project Structure

```text
privacy-guardian/
├── frontend/
├── backend/
├── ai-engine/
├── docs/
├── sample-documents/
├── .gitignore
└── README.md
```

## Current Features

- Backend server setup
- MongoDB connection
- User registration and login
- JWT authentication
- Protected user profile
- PDF and TXT document upload
- User-specific document listing
- Document deletion

## Upcoming Features

- PDF and TXT text extraction
- AI-based PII detection
- Custom sensitive data detection
- Privacy risk scoring
- Selective data redaction
- Protected PDF generation
- Analytics dashboard
- Scan history
- Free deployment

## Installation

Clone the repository:

```bash
git clone https://github.com/archanagowda2302-debug/privacy-guardian.git
```

### Backend Setup

```bash
cd backend
npm install
```

Create a `.env` file inside the backend folder:

```env
PORT=5000
MONGO_URI=your_mongodb_connection_string
JWT_SECRET=your_secret_key
```

Start the backend:

```bash
npm run dev
```

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

### AI Engine Setup

AI engine dependencies and setup instructions will be added as the Python service is implemented.

## Security Notes

- Passwords are stored as bcrypt hashes.
- JWT is used for protected API access.
- Environment variables are excluded from Git.
- Uploaded documents are excluded from Git.
- Sensitive information detection requires user review.

## Project Status

Currently under development.

## Author

P. Archana

## License

This project is developed for academic and educational purposes.
