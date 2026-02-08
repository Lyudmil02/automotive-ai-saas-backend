# Automotive Diagnostic AI - SaaS Backend

## Overview
Production-style SaaS backend that analyzes vehicle symptoms and diagnostic inputs using AI, translating technical data into clear, human-readable guidance with severity and safety assessment.

This project is designed as an MVP backend for real-world use, ready to be connected to a frontend or external services.

---

## Problem
- Drivers don’t understand OBD error codes
- Existing diagnostic tools are too technical
- No clear guidance on urgency or safety

---

## Solution
An AI-powered backend service that:
- Accepts vehicle symptoms or diagnostic inputs
- Uses AI to generate structured analysis
- Assigns severity and safety levels
- Stores user-specific diagnostic history

---

## Key Features
- JWT authentication with refresh tokens
- AI-powered automotive issue analysis
- Structured severity & safety scoring
- User-specific diagnostic report history
- REST API ready for frontend integration

---

## Tech Stack
- Python
- FastAPI
- PostgreSQL / SQLite
- Async SQLAlchemy
- OpenAI API
- JWT Authentication

---

## What I Built
- SaaS-ready backend architecture
- Secure authentication system
- AI integration with structured outputs
- Business logic for severity and safety evaluation
- Persistent storage for user reports
- Clean REST API design

---

## Basic Flow
Client -> Authentication -> Diagnose Request -> AI Analysis -> Save Report -> API Response

---

## Example API Response
```json
{
  "issue": "Engine misfire detected",
  "severity": "High",
  "safety_level": "Unsafe to drive",
  "recommendation": "Stop driving and inspect the ignition system immediately."
}
