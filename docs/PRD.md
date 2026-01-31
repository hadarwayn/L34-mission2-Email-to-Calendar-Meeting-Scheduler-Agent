# PRD — Email-to-Calendar Meeting Scheduler Agent

## L34 — Mission 2 | AI Developer Expert Course

**Version:** 2.0  
**Last Updated:** January 2026  
**Status:** Ready for Implementation Approval

---

## 📋 Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Problem Statement](#2-problem-statement)
3. [Real-World Analogy](#3-real-world-analogy)
4. [Target Audience & Use Cases](#4-target-audience--use-cases)
5. [System Architecture](#5-system-architecture)
6. [Data Flow & State Transitions](#6-data-flow--state-transitions)
7. [Functional Requirements](#7-functional-requirements)
8. [Non-Functional Requirements](#8-non-functional-requirements)
9. [Technical Specifications](#9-technical-specifications)
10. [Security Architecture](#10-security-architecture)
11. [API Integration Details](#11-api-integration-details)
12. [Error Handling Strategy](#12-error-handling-strategy)
13. [Success Criteria & Benchmarks](#13-success-criteria--benchmarks)
14. [Risk Assessment & Mitigation](#14-risk-assessment--mitigation)
15. [Educational README Specification](#15-educational-readme-specification)
16. [Definition of Done (DoD)](#16-definition-of-done-dod)
17. [Learning Objectives](#17-learning-objectives)
18. [Future Extensions — The Innovation Roadmap 🚀](#18-future-extensions--the-innovation-roadmap-)
19. [Glossary](#19-glossary)

---

## 1. Executive Summary

### 1.1 Project Identity

| Attribute | Value |
|-----------|-------|
| **Project Name** | Email-to-Calendar Meeting Scheduler Agent |
| **Course Context** | AI Developer Expert — L34 Mission 2 |
| **Project Type** | Autonomous AI Agent with Cloud Integration |
| **Primary Language** | Python 3.10+ |
| **AI Engine** | Claude API (Anthropic) |
| **Cloud Platform** | Google Cloud (Gmail API + Calendar API) |

### 1.2 One-Line Description

An intelligent, autonomous Python agent that transforms unstructured meeting request emails into structured calendar events while maintaining professional communication — all without human intervention.

### 1.3 Why This Project Matters

This project sits at the intersection of three critical modern development skills:

```
┌─────────────────────────────────────────────────────────────────┐
│                    SKILL INTERSECTION                           │
│                                                                 │
│         ┌──────────────┐                                       │
│         │  LLM/AI      │                                       │
│         │  Integration │                                       │
│         └──────┬───────┘                                       │
│                │                                                │
│    ┌───────────┼───────────┐                                   │
│    │           │           │                                    │
│    ▼           ▼           ▼                                    │
│ ┌──────┐  ┌──────────┐  ┌──────────┐                          │
│ │Cloud │  │Autonomous│  │Security  │                          │
│ │APIs  │◄─┤  Agent   ├─►│Best      │                          │
│ │      │  │  Design  │  │Practices │                          │
│ └──────┘  └──────────┘  └──────────┘                          │
│                │                                                │
│                ▼                                                │
│    ┌─────────────────────────┐                                 │
│    │  THIS PROJECT COMBINES  │                                 │
│    │     ALL THREE SKILLS    │                                 │
│    └─────────────────────────┘                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 2. Problem Statement

### 2.1 The Pain Point

Every day, professionals receive dozens of emails containing meeting requests in various formats:

**Formal requests:**
> "Dear Team, I would like to schedule a project review meeting on Tuesday at 2 PM for approximately one hour."

**Casual requests:**
> "Hey! Can we chat tomorrow around lunch? Maybe 30 mins?"

**Vague requests:**
> "Let's sync sometime this week about the Q2 roadmap."

### 2.2 The Manual Workflow (What Humans Do Today)

```
┌─────────────────────────────────────────────────────────────────┐
│                 CURRENT MANUAL PROCESS                          │
│                                                                 │
│  📧 Read Email                                                  │
│      │                                                          │
│      ▼                                                          │
│  🧠 Mentally Extract:                                           │
│      • What's the meeting about?                               │
│      • When exactly?                                           │
│      • How long?                                               │
│      • Who should attend?                                      │
│      │                                                          │
│      ▼                                                          │
│  📅 Open Calendar                                               │
│      │                                                          │
│      ▼                                                          │
│  ✏️ Manually Create Event                                       │
│      │                                                          │
│      ▼                                                          │
│  ↩️ Switch Back to Email                                        │
│      │                                                          │
│      ▼                                                          │
│  ✍️ Write Reply                                                 │
│      │                                                          │
│      ▼                                                          │
│  ⏱️ Total Time: 3-5 minutes PER EMAIL                          │
└─────────────────────────────────────────────────────────────────┘
```

**Problems with manual approach:**
- **Time-consuming:** 3-5 minutes per meeting request
- **Error-prone:** Typos in dates, forgotten participants
- **Context-switching:** Jumping between email and calendar breaks focus
- **Inconsistent:** Reply quality varies based on mood and time
- **Scalable nightmare:** 10 meeting emails = 30-50 minutes of admin work

### 2.3 The Solution (What Our Agent Does)

```
┌─────────────────────────────────────────────────────────────────┐
│                 AUTOMATED AGENT PROCESS                         │
│                                                                 │
│  📧 Agent Detects New Email                                     │
│      │                                                          │
│      ▼ (automatic)                                              │
│  🤖 AI Extracts Meeting Details                                 │
│      │                                                          │
│      ▼ (automatic)                                              │
│  📅 Calendar Event Created                                      │
│      │                                                          │
│      ▼ (automatic)                                              │
│  ✍️ Professional Draft Reply Generated                          │
│      │                                                          │
│      ▼ (automatic)                                              │
│  ✅ Email Marked as Processed                                   │
│      │                                                          │
│  ⏱️ Total Time: 5-10 seconds PER EMAIL                         │
│  👤 Human Effort: ZERO                                          │
└─────────────────────────────────────────────────────────────────┘
```

---

## 3. Real-World Analogy

### 3.1 The Personal Assistant Metaphor

**Imagine you hire a personal assistant.** Here's what a great assistant does:

| Assistant Action | Our Agent Equivalent |
|-----------------|---------------------|
| Checks your mailbox regularly | Polls Gmail every 30 seconds |
| Reads incoming letters | Fetches unread emails via API |
| Understands meeting requests | Claude AI extracts meeting details |
| Writes events on your calendar | Creates Google Calendar events |
| Drafts reply letters for your signature | Creates Gmail draft replies |
| Files processed mail | Marks emails as "Read" |
| Never forgets or makes duplicates | Idempotent processing logic |

### 3.2 For a 15-Year-Old

Think of this agent like a **super-smart robot secretary** that:

1. **Watches your inbox** like a hawk 🦅
2. **Reads emails** and thinks: "Is this about a meeting?"
3. **If yes:** Figures out WHEN, WHERE, WHO, and WHAT
4. **Creates a calendar reminder** so you don't forget
5. **Writes a polite reply** (but lets YOU send it)
6. **Marks the email as done** so it doesn't repeat itself

All of this happens **automatically, every 30 seconds, while you sleep** ⚡

---

## 4. Target Audience & Use Cases

### 4.1 Primary Audience

| Audience | Why They Care |
|----------|---------------|
| **AI Developer Students** | Learn LLM + API integration patterns |
| **Python Developers** | Master autonomous agent architecture |
| **Startup Engineers** | Understand email automation at scale |
| **DevOps Learners** | Practice secure credential management |

### 4.2 Real-World Use Cases

#### Use Case 1: Busy Executive
**Persona:** Sarah, VP of Engineering  
**Pain:** Receives 50+ emails daily, 10-15 are meeting requests  
**Benefit:** Agent handles scheduling, she just reviews drafts before sending

#### Use Case 2: Freelance Consultant
**Persona:** Marcus, Independent Consultant  
**Pain:** Client meeting requests come at all hours, easy to miss  
**Benefit:** Agent ensures no meeting request falls through cracks

#### Use Case 3: Student Project Coordinator
**Persona:** Aisha, University Club President  
**Pain:** Coordinating 20+ student schedules via email chaos  
**Benefit:** Agent creates events automatically, she focuses on leading

---

## 5. System Architecture

### 5.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         SYSTEM ARCHITECTURE                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                        EXTERNAL SERVICES                         │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐ │   │
│  │  │   Gmail     │  │   Google    │  │      Claude API         │ │   │
│  │  │   API       │  │   Calendar  │  │      (Anthropic)        │ │   │
│  │  │             │  │   API       │  │                         │ │   │
│  │  └──────┬──────┘  └──────┬──────┘  └────────────┬────────────┘ │   │
│  └─────────┼────────────────┼──────────────────────┼──────────────┘   │
│            │                │                      │                   │
│            ▼                ▼                      ▼                   │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                     INTEGRATION LAYER                            │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐ │   │
│  │  │   Gmail     │  │  Calendar   │  │      Claude             │ │   │
│  │  │   Client    │  │  Client     │  │      Client             │ │   │
│  │  └──────┬──────┘  └──────┬──────┘  └────────────┬────────────┘ │   │
│  └─────────┼────────────────┼──────────────────────┼──────────────┘   │
│            │                │                      │                   │
│            └────────────────┼──────────────────────┘                   │
│                             │                                          │
│                             ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                      CORE AGENT LOGIC                            │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │                   MAIN AGENT LOOP                        │   │   │
│  │  │  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐   │   │   │
│  │  │  │ Fetch   │─▶│ Analyze │─▶│ Create  │─▶│ Update  │   │   │   │
│  │  │  │ Emails  │  │ Intent  │  │ Events  │  │ State   │   │   │   │
│  │  │  └─────────┘  └─────────┘  └─────────┘  └─────────┘   │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                     CONFIGURATION LAYER                          │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐ │   │
│  │  │ parameters  │  │  secrets/   │  │      Logging            │ │   │
│  │  │ .json       │  │  (OAuth +   │  │      System             │ │   │
│  │  │             │  │   API Keys) │  │                         │ │   │
│  │  └─────────────┘  └─────────────┘  └─────────────────────────┘ │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### 5.2 Module Breakdown

| Module | Responsibility | Max Lines |
|--------|---------------|-----------|
| `main.py` | Entry point, agent loop orchestration | 160 |
| `src/models.py` | Data classes (EmailContent, MeetingDetails, etc.) | 100 |
| `src/auth.py` | Google OAuth 2.0 authentication | 80 |
| `src/gmail_client.py` | Gmail API interactions (with time filtering) | 140 |
| `src/calendar_client.py` | Google Calendar API interactions | 130 |
| `src/claude_client.py` | Claude AI integration (configurable model) | 185 |
| `src/email_processor.py` | Email processing pipeline | 100 |
| `src/meeting_extractor.py` | AI-based meeting detail extraction | 120 |
| `src/draft_generator.py` | Professional reply drafting | 110 |
| `src/utils/config.py` | Configuration loading & validation | 130 |
| `src/utils/logger.py` | Ring buffer logging | 130 |
| `src/utils/validators.py` | Input validation | 100 |

---

## 6. Data Flow & State Transitions

### 6.1 Complete Data Flow Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        COMPLETE DATA FLOW                               │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  STAGE 1: EMAIL ACQUISITION                                            │
│  ════════════════════════════                                          │
│                                                                         │
│  ┌──────────────┐      ┌──────────────┐      ┌──────────────┐         │
│  │   Gmail      │      │   Gmail      │      │    Email     │         │
│  │   Inbox      │─────▶│   API        │─────▶│    Objects   │         │
│  │   (Unread)   │      │   (Fetch)    │      │    (Python)  │         │
│  └──────────────┘      └──────────────┘      └──────┬───────┘         │
│                                                      │                  │
│  ───────────────────────────────────────────────────┼──────────────────│
│                                                      │                  │
│  STAGE 2: AI ANALYSIS                               │                  │
│  ════════════════════                               ▼                  │
│                                                                         │
│  ┌──────────────┐      ┌──────────────┐      ┌──────────────┐         │
│  │   Email      │      │   Claude     │      │   Structured │         │
│  │   Content    │─────▶│   AI         │─────▶│   Meeting    │         │
│  │   (Text)     │      │   (Analyze)  │      │   Data       │         │
│  └──────────────┘      └──────────────┘      └──────┬───────┘         │
│                                                      │                  │
│  ───────────────────────────────────────────────────┼──────────────────│
│                                                      │                  │
│  STAGE 3: ACTION EXECUTION                          │                  │
│  ═════════════════════════                          ▼                  │
│                                                                         │
│           ┌──────────────────────────────────────────────┐             │
│           │                                              │              │
│           ▼                                              ▼              │
│  ┌──────────────┐      ┌──────────────┐      ┌──────────────┐         │
│  │   Calendar   │      │   Google     │      │   Draft      │         │
│  │   Event      │─────▶│   Calendar   │      │   Reply      │         │
│  │   (Create)   │      │   (Created)  │      │   (Generate) │         │
│  └──────────────┘      └──────────────┘      └──────┬───────┘         │
│                                                      │                  │
│  ───────────────────────────────────────────────────┼──────────────────│
│                                                      │                  │
│  STAGE 4: STATE UPDATE                              │                  │
│  ═════════════════════                              ▼                  │
│                                                                         │
│  ┌──────────────┐      ┌──────────────┐      ┌──────────────┐         │
│  │   Gmail      │      │   Mark as    │      │   Email      │         │
│  │   Drafts     │◀─────│   READ       │      │   Processed  │         │
│  │   (Saved)    │      │   (Gmail)    │      │   ✓ Done     │         │
│  └──────────────┘      └──────────────┘      └──────────────┘         │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### 6.2 Email State Machine

```
┌─────────────────────────────────────────────────────────────────────────┐
│                       EMAIL STATE MACHINE                               │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│                           ┌─────────────┐                              │
│                           │             │                              │
│                           │   UNREAD    │◀──────── New Email Arrives   │
│                           │             │                              │
│                           └──────┬──────┘                              │
│                                  │                                      │
│                                  │ Agent Fetches                       │
│                                  ▼                                      │
│                           ┌─────────────┐                              │
│                           │             │                              │
│                           │  PROCESSING │                              │
│                           │             │                              │
│                           └──────┬──────┘                              │
│                                  │                                      │
│                     ┌────────────┼────────────┐                        │
│                     │            │            │                         │
│                     ▼            ▼            ▼                         │
│              ┌──────────┐ ┌──────────┐ ┌──────────┐                   │
│              │ MEETING  │ │   NOT    │ │  ERROR   │                   │
│              │ DETECTED │ │ A MEETING│ │ OCCURRED │                   │
│              └────┬─────┘ └────┬─────┘ └────┬─────┘                   │
│                   │            │            │                          │
│                   ▼            ▼            ▼                          │
│              ┌──────────┐ ┌──────────┐ ┌──────────┐                   │
│              │ Calendar │ │  Mark    │ │  Log     │                   │
│              │ Created  │ │  READ    │ │  Error   │                   │
│              │ + Draft  │ │  Only    │ │  Retry   │                   │
│              └────┬─────┘ └────┬─────┘ └────┬─────┘                   │
│                   │            │            │                          │
│                   └────────────┼────────────┘                          │
│                                │                                       │
│                                ▼                                       │
│                           ┌─────────────┐                              │
│                           │             │                              │
│                           │    READ     │──────── Final State          │
│                           │             │                              │
│                           └─────────────┘                              │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### 6.3 Data Transformation Pipeline

| Stage | Input | Process | Output |
|-------|-------|---------|--------|
| 1 | Gmail Inbox | API Query (unread only) | List of Email Objects |
| 2 | Email Object | Extract subject + body | Plain Text String |
| 3 | Plain Text | Claude AI Analysis | JSON: `{is_meeting, title, datetime, duration, attendees}` |
| 4 | Meeting JSON | Validation & Formatting | Calendar Event Object |
| 5 | Meeting JSON | AI Draft Generation | Email Draft Text |
| 6 | Event + Draft | API Calls | Calendar Event ID + Draft ID |
| 7 | Original Email | State Update | Email marked as READ |

---

## 7. Functional Requirements

### 7.1 Core Functions

#### FR-01: Email Monitoring
| Attribute | Specification |
|-----------|--------------|
| **Polling Interval** | Configurable (default: 30 seconds) |
| **Filter Criteria** | UNREAD emails only |
| **Query Method** | Gmail API `users.messages.list` |
| **Batch Size** | Up to 10 emails per cycle |

#### FR-02: AI-Based Intent Analysis
| Attribute | Specification |
|-----------|--------------|
| **AI Model** | Claude (via Anthropic API) |
| **Input** | Email subject + body (plain text) |
| **Output Format** | Structured JSON |
| **Confidence Handling** | Skip if confidence < 70% |

**Output JSON Schema:**
```json
{
  "is_meeting_request": true,
  "confidence": 0.95,
  "meeting_details": {
    "title": "Q2 Planning Session",
    "date": "2026-02-05",
    "time": "14:00",
    "duration_minutes": 60,
    "attendees": ["alice@example.com", "bob@example.com"],
    "location": "Conference Room A",
    "notes": "Bring Q1 reports"
  }
}
```

#### FR-03: Calendar Event Creation
| Attribute | Specification |
|-----------|--------------|
| **API** | Google Calendar API v3 |
| **Event Type** | Standard calendar event |
| **Duplicate Prevention** | Check by title + time before creating |
| **Timezone** | System default (configurable) |

#### FR-04: Draft Reply Generation
| Attribute | Specification |
|-----------|--------------|
| **Storage** | Gmail Drafts folder |
| **Tone** | Professional, friendly |
| **Content** | Confirms meeting details |
| **Auto-send** | **NEVER** (human must approve) |

#### FR-05: Email State Management
| Attribute | Specification |
|-----------|--------------|
| **Mark As** | READ (remove UNREAD label) |
| **Timing** | After successful processing only |
| **Idempotency** | Process each email exactly once |

### 7.2 Configuration Requirements

**Parameters File (`config/parameters.json`):**

All parameters are user-configurable with validation limits to prevent misconfiguration.

```json
{
  "polling": {
    "interval_seconds": 30,
    "_min": 10, "_max": 600
  },
  "email_filter": {
    "max_age_days": 1,
    "_min": 0.25, "_max": 365,
    "max_emails_per_cycle": 10,
    "labels": ["INBOX"]
  },
  "ai": {
    "confidence_threshold": 0.70,
    "model": "claude-3-haiku-20240307"
  },
  "calendar": {
    "timezone": "UTC",
    "calendar_id": "primary",
    "default_duration_minutes": 60
  },
  "reliability": {
    "max_retries": 3,
    "retry_delay_seconds": 2
  },
  "logging": {
    "level": "INFO"
  }
}
```

**Key Configuration Principles:**
- No hardcoded parameters in code - everything configurable
- Validation limits prevent invalid configurations
- Critical parameter: `email_filter.max_age_days` prevents processing old emails

---

## 8. Non-Functional Requirements

### 8.1 Reliability

| Requirement | Target | Measurement |
|-------------|--------|-------------|
| **Uptime** | Agent runs continuously without crashes | Hours of continuous operation |
| **Error Isolation** | One email failure doesn't stop loop | Failure count vs total processed |
| **Graceful Degradation** | API errors handled with retries | Retry success rate |

### 8.2 Performance

| Metric | Target | Rationale |
|--------|--------|-----------|
| **Email Processing Time** | < 10 seconds per email | User experience |
| **Memory Usage** | < 200 MB | Resource efficiency |
| **API Calls per Email** | ≤ 5 calls | Quota management |

### 8.3 Security

| Requirement | Implementation |
|-------------|----------------|
| **Credential Storage** | `secrets/` directory, `.gitignore` protected |
| **OAuth Tokens** | Stored locally, never logged |
| **API Keys** | Environment variables or secure files |
| **No PII in Logs** | Email addresses redacted in logs |

### 8.4 Maintainability

| Requirement | Target |
|-------------|--------|
| **Max File Length** | 150 lines per file |
| **Code Documentation** | Every function has docstring |
| **Modular Design** | Single responsibility per module |
| **Type Hints** | All functions typed |

---

## 9. Technical Specifications

### 9.1 Technology Stack

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        TECHNOLOGY STACK                                 │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  RUNTIME                      LIBRARIES                                │
│  ═══════                      ═════════                                │
│  Python 3.10+                 google-api-python-client                 │
│  UV Virtual Environment       google-auth-httplib2                     │
│                               google-auth-oauthlib                      │
│  APIS                         anthropic                                │
│  ════                         python-dotenv                            │
│  Gmail API v1                 pyyaml                                   │
│  Calendar API v3                                                       │
│  Claude API (Anthropic)       DEVELOPMENT                              │
│                               ═══════════                              │
│  AUTHENTICATION               pytest                                   │
│  ══════════════               black                                    │
│  OAuth 2.0 (Google)           mypy                                     │
│  API Key (Anthropic)                                                   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### 9.2 Python Version & Dependencies

**requirements.txt:**
```
# Google APIs
google-api-python-client==2.111.0
google-auth-httplib2==0.2.0
google-auth-oauthlib==1.2.0

# Anthropic Claude
anthropic==0.18.1

# Configuration
python-dotenv==1.0.0
pyyaml==6.0.1

# Utilities
python-dateutil==2.8.2

# Development (optional)
pytest==7.4.3
black==23.12.1
mypy==1.8.0
```

### 9.3 Environment Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| **OS** | Windows 10/WSL, macOS 11, Ubuntu 20.04 | Ubuntu 22.04 / WSL2 |
| **Python** | 3.10 | 3.11+ |
| **RAM** | 2 GB | 4 GB |
| **Storage** | 500 MB | 1 GB |
| **Network** | Stable internet | Stable internet |

---

## 10. Security Architecture

### 10.1 Credential Management

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      SECURITY ARCHITECTURE                              │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  PROJECT ROOT                                                          │
│  ════════════                                                          │
│  │                                                                      │
│  ├── secrets/                    ◀── NEVER COMMITTED TO GIT            │
│  │   ├── credentials.json        ◀── Google OAuth Client Secret        │
│  │   ├── token.json              ◀── OAuth Refresh Token (auto-gen)    │
│  │   └── .env                    ◀── API Keys                          │
│  │                                                                      │
│  ├── .gitignore                  ◀── MUST CONTAIN:                     │
│  │                                   secrets/                          │
│  │                                   *.json (in secrets)               │
│  │                                   .env                              │
│  │                                                                      │
│  └── secrets.example/            ◀── SAFE TO COMMIT                    │
│      ├── credentials.example.json                                      │
│      └── .env.example                                                  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### 10.2 OAuth 2.0 Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        OAUTH 2.0 FLOW                                   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  FIRST RUN ONLY:                                                       │
│  ═══════════════                                                       │
│                                                                         │
│  ┌──────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐     │
│  │  User    │────▶│  Agent   │────▶│  Google  │────▶│  User    │     │
│  │  Runs    │     │  Opens   │     │  Auth    │     │  Grants  │     │
│  │  Agent   │     │  Browser │     │  Screen  │     │  Access  │     │
│  └──────────┘     └──────────┘     └──────────┘     └────┬─────┘     │
│                                                          │            │
│                                                          ▼            │
│                                    ┌──────────────────────────┐       │
│                                    │  token.json SAVED        │       │
│                                    │  (secrets/ directory)    │       │
│                                    └──────────────────────────┘       │
│                                                                         │
│  SUBSEQUENT RUNS:                                                      │
│  ════════════════                                                      │
│                                                                         │
│  ┌──────────┐     ┌──────────┐     ┌──────────┐                       │
│  │  Agent   │────▶│  Load    │────▶│  Auto-   │                       │
│  │  Starts  │     │  token   │     │  Refresh │                       │
│  │          │     │  .json   │     │  Token   │                       │
│  └──────────┘     └──────────┘     └──────────┘                       │
│                                                                         │
│  No browser needed after first authorization!                          │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### 10.3 API Scopes Required

| Scope | Purpose | Risk Level |
|-------|---------|------------|
| `gmail.readonly` | Read emails | Low |
| `gmail.modify` | Mark as read | Medium |
| `gmail.compose` | Create drafts | Medium |
| `calendar.events` | Create events | Medium |

**Principle of Least Privilege:** Request only the scopes you need.

---

## 11. API Integration Details

### 11.1 Gmail API Operations

| Operation | Endpoint | Method | Purpose |
|-----------|----------|--------|---------|
| List Unread | `users.messages.list` | GET | Find new emails |
| Get Content | `users.messages.get` | GET | Retrieve email body |
| Mark Read | `users.messages.modify` | POST | Remove UNREAD label |
| Create Draft | `users.drafts.create` | POST | Save reply draft |

### 11.2 Calendar API Operations

| Operation | Endpoint | Method | Purpose |
|-----------|----------|--------|---------|
| List Events | `events.list` | GET | Check for duplicates |
| Create Event | `events.insert` | POST | Create meeting |

### 11.3 Claude API Operations

| Operation | Endpoint | Model | Purpose |
|-----------|----------|-------|---------|
| Analyze Email | `/messages` | claude-3-haiku | Extract meeting details |
| Generate Draft | `/messages` | claude-3-haiku | Create reply text |

---

## 12. Error Handling Strategy

### 12.1 Error Categories

```
┌─────────────────────────────────────────────────────────────────────────┐
│                     ERROR HANDLING MATRIX                               │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ERROR TYPE          │ ACTION           │ RETRY? │ LOG LEVEL           │
│  ════════════════════│══════════════════│════════│═════════════════════│
│  Network Timeout     │ Retry with backoff│  Yes   │ WARNING             │
│  API Rate Limit      │ Wait & retry      │  Yes   │ WARNING             │
│  Invalid Email       │ Skip, mark read   │  No    │ INFO                │
│  AI Parse Failure    │ Skip, mark read   │  No    │ WARNING             │
│  Auth Expired        │ Refresh token     │  Yes   │ INFO                │
│  Calendar Conflict   │ Skip creation     │  No    │ INFO                │
│  Unknown Error       │ Log & continue    │  No    │ ERROR               │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### 12.2 Retry Strategy

```python
# Exponential backoff configuration
RETRY_CONFIG = {
    "max_retries": 3,
    "initial_delay_seconds": 1,
    "backoff_multiplier": 2,
    "max_delay_seconds": 30
}

# Retry delays: 1s → 2s → 4s (capped at 30s)
```

### 12.3 Graceful Degradation

```
┌─────────────────────────────────────────────────────────────────────────┐
│                  GRACEFUL DEGRADATION FLOW                              │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Normal Operation:                                                      │
│  ┌────────┐──▶┌────────┐──▶┌────────┐──▶┌────────┐──▶┌────────┐      │
│  │ Fetch  │   │ Analyze│   │Calendar│   │ Draft  │   │ Mark   │      │
│  │ Email  │   │   AI   │   │ Create │   │ Create │   │ Read   │      │
│  └────────┘   └────────┘   └────────┘   └────────┘   └────────┘      │
│                                                                         │
│  If Calendar API Fails:                                                │
│  ┌────────┐──▶┌────────┐──X┌────────┐   ┌────────┐──▶┌────────┐      │
│  │ Fetch  │   │ Analyze│   │Calendar│──▶│ Draft  │   │ Mark   │      │
│  │ Email  │   │   AI   │   │ FAILED │   │ Create │   │ Read   │      │
│  └────────┘   └────────┘   └────────┘   └────────┘   └────────┘      │
│                                                                         │
│  → Draft still created, email still marked                             │
│  → User sees draft, can manually create event                          │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 13. Success Criteria & Benchmarks

### 13.1 Functional Success Criteria

| Criterion | Measurement | Pass Threshold |
|-----------|-------------|----------------|
| Email Detection | Unread emails correctly identified | 100% |
| Meeting Recognition | AI correctly identifies meeting requests | ≥ 90% |
| Calendar Creation | Events appear in Google Calendar | 100% of detected meetings |
| Draft Creation | Drafts appear in Gmail | 100% of detected meetings |
| State Management | Emails marked as READ | 100% |
| No Duplicates | Same email processed only once | 100% |

### 13.2 Performance Benchmarks

| Metric | Target | Maximum |
|--------|--------|---------|
| Time to process single email | 5 seconds | 15 seconds |
| Memory usage (steady state) | 100 MB | 200 MB |
| Agent startup time | 3 seconds | 10 seconds |
| API calls per email | 4 | 6 |

### 13.3 Quality Metrics

| Metric | Target |
|--------|--------|
| Code coverage (if tests added) | ≥ 80% |
| Files under 150 lines | 100% |
| Functions with docstrings | 100% |
| Type hints coverage | 100% |

---

## 14. Risk Assessment & Mitigation

### 14.1 Risk Matrix

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         RISK MATRIX                                     │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  IMPACT                                                                │
│    ▲                                                                   │
│    │                                                                   │
│  H │  [R3]              [R1]                                          │
│  I │  API Keys          OAuth Token                                    │
│  G │  Exposed           Expiration                                     │
│  H │                                                                   │
│    │                                                                   │
│  M │  [R5]              [R2]              [R4]                        │
│  E │  Wrong             Rate             AI                           │
│  D │  Calendar          Limiting         Hallucination                │
│    │                                                                   │
│  L │                    [R6]                                          │
│  O │                    Network                                       │
│  W │                    Outage                                        │
│    │                                                                   │
│    └────────────────────────────────────────────────────────▶         │
│           LOW            MEDIUM           HIGH                         │
│                       PROBABILITY                                      │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### 14.2 Risk Details & Mitigations

| ID | Risk | Probability | Impact | Mitigation |
|----|------|-------------|--------|------------|
| R1 | OAuth token expires | High | High | Auto-refresh mechanism |
| R2 | Google API rate limiting | Medium | Medium | Exponential backoff, caching |
| R3 | API keys accidentally committed | Low | High | `.gitignore`, pre-commit hooks |
| R4 | AI extracts wrong meeting details | Medium | Medium | Confidence threshold, human review via drafts |
| R5 | Event created on wrong calendar | Low | Medium | Default calendar validation |
| R6 | Network connectivity issues | Low | Low | Retry with backoff |

---

## 15. Educational README Specification

### 15.1 README Philosophy

The README.md is **not just documentation** — it is a **learning artifact** and an **invitation to innovate**. It must accomplish three goals:

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    README TRIPLE PURPOSE                                │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│   ┌─────────────────┐                                                  │
│   │   1. EDUCATE    │  Teach concepts to beginners                     │
│   │                 │  (OAuth, APIs, AI agents)                        │
│   └────────┬────────┘                                                  │
│            │                                                            │
│            ▼                                                            │
│   ┌─────────────────┐                                                  │
│   │  2. DOCUMENT    │  Provide clear setup & usage                     │
│   │                 │  instructions                                    │
│   └────────┬────────┘                                                  │
│            │                                                            │
│            ▼                                                            │
│   ┌─────────────────┐                                                  │
│   │  3. INSPIRE     │  Show what's POSSIBLE                            │
│   │    🚀 🚀 🚀      │  Ignite creativity for extensions               │
│   └─────────────────┘                                                  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### 15.2 README Structure (MANDATORY)

The README.md must follow this exact structure:

```
1.  🎯 Project Introduction
    ├── What the agent does
    ├── Why it exists
    ├── Real-world analogy (personal assistant)
    └── ⭐ "This is just the beginning..." teaser

2.  🏗️ System Architecture Overview
    ├── ASCII architecture diagram
    ├── Module descriptions
    ├── Data flow explanation
    └── ⭐ Extensibility points highlighted

3.  🛠️ Technologies Used
    ├── Python & libraries
    ├── Google APIs (Gmail, Calendar)
    ├── Claude AI
    └── OAuth 2.0 concepts

4.  📦 Installation Guide (Beginner-Friendly)
    ├── Step 1: Create Google Cloud Project
    ├── Step 2: Enable APIs
    ├── Step 3: Create OAuth Credentials
    ├── Step 4: Set up secrets folder
    ├── Step 5: Get Claude API key
    ├── Step 6: Install Python dependencies
    └── Common troubleshooting

5.  🚀 How to Run
    ├── Starting the agent
    ├── Expected console output
    └── Stopping the agent

6.  🔄 How the Agent Works (Step-by-Step)
    ├── Polling cycle explanation
    ├── Email detection
    ├── AI reasoning process
    ├── Calendar event creation
    ├── Draft reply generation
    └── Email state update

7.  🎓 Learning Section (CRITICAL)
    ├── Technical learnings
    ├── AI agent concepts
    ├── Security learnings
    ├── Problems encountered
    └── Trade-offs made

8.  📊 Experiments & Examples
    ├── Example 1: Formal meeting request
    ├── Example 2: Casual meeting request
    ├── Example 3: Non-meeting email
    └── Screenshots for each

9.  ✅ Results & Conclusions
    ├── What works well
    ├── Known limitations
    └── Real-world applicability

10. 🔮 Future Extensions — THE INNOVATION ROADMAP ⭐⭐⭐
    ├── Philosophy: Built for Growth
    ├── Phase 2: Core Improvements (5 features)
    ├── Phase 3: Intelligence Layer (5 features)
    ├── Phase 4: Visionary Features (6 features)
    ├── Moonshot Ideas (6 concepts)
    └── How to contribute extensions

11. 🙏 Acknowledgments

12. 📜 License
```

### 15.3 The "Future Extensions" Section — CRITICAL EMPHASIS

This section is **intentionally prominent** because it serves multiple purposes:

| Purpose | How It's Achieved |
|---------|------------------|
| **Demonstrates Vision** | Shows this isn't just a homework project — it's a platform |
| **Invites Contribution** | Clear roadmap makes it easy for others to add features |
| **Shows Technical Maturity** | Understanding what COULD be built shows deep domain knowledge |
| **Inspires Creativity** | Readers should finish thinking "I could add X!" |
| **Portfolio Value** | Employers love seeing forward-thinking developers |

**README Must Include This Statement:**

> *"🚀 This project is designed as a **foundation for innovation**. The modular architecture intentionally supports easy extension. See the [Future Extensions](#future-extensions) section for 16+ feature ideas ranging from conflict detection to AI-powered meeting negotiation. Contributions and creative enhancements are welcome!"*

### 15.4 Future Extensions README Template

The README's Future Extensions section must include:

```markdown
## 🔮 Future Extensions — Innovation Roadmap

> **Philosophy:** This agent is built as a **foundation**, not a finished product.
> The modular architecture makes adding new capabilities straightforward.
> Below are 16+ ideas for future enhancements — from practical improvements
> to moonshot innovations.

### 🎯 Why This Section Matters

This project demonstrates not just what WAS built, but what COULD be built.
Software engineering isn't just about solving today's problem — it's about
creating systems that can evolve.

### Phase 2: Core Improvements (Coming Soon)
[Table of 5 features with descriptions]

### Phase 3: Intelligence Layer (Future)
[Table of 5 features with descriptions]

### Phase 4: Visionary Features (Long-term)
[Table of 6 features with descriptions]

### 🌙 Moonshot Ideas
[Creative, boundary-pushing concepts]

### 🤝 Want to Contribute?
Adding a new feature is straightforward:
1. Create a new module in `src/extensions/`
2. Follow the existing patterns
3. Submit a pull request!
```

### 15.5 Screenshot Requirements

Each example must include:
- Original email (inbox view)
- Draft reply (drafts folder view)
- Created calendar event (calendar view)
- Console log showing processing

### 15.6 Tone Guidelines for README

| Section | Tone | Example |
|---------|------|---------|
| Introduction | Exciting, clear | "Imagine never manually creating a meeting again..." |
| Technical | Precise, educational | "OAuth 2.0 provides secure delegated access without sharing passwords" |
| Installation | Patient, step-by-step | "Don't worry if this seems complex — we'll go through it together" |
| Future Extensions | Visionary, inspiring | "What if your calendar could negotiate meeting times for you?" |
| Conclusion | Proud, forward-looking | "This is just the beginning of what AI agents can do" |

---

## 16. Definition of Done (DoD)

### 16.1 Core Functionality Checklist

- [ ] Agent starts without errors
- [ ] Agent runs continuously in a loop
- [ ] Polling interval is configurable
- [ ] Unread emails are detected
- [ ] Meeting requests are correctly identified
- [ ] Non-meeting emails are skipped gracefully
- [ ] Calendar events are created successfully
- [ ] Draft replies appear in Gmail Drafts
- [ ] Processed emails are marked as READ
- [ ] No duplicate processing occurs

### 16.2 Code Quality Checklist

- [ ] All files under 150 lines
- [ ] All functions have docstrings
- [ ] All functions have type hints
- [ ] Error handling implemented
- [ ] Logging implemented (ring buffer)
- [ ] Configuration externalized

### 16.3 Security Checklist

- [ ] `secrets/` folder exists and is gitignored
- [ ] No credentials in code
- [ ] No credentials in documentation
- [ ] `.gitignore` properly configured
- [ ] Example files provided for credentials

### 16.4 Documentation Checklist

- [ ] PRD.md complete
- [ ] tasks.json complete
- [ ] README.md follows specification
- [ ] Installation guide tested
- [ ] Screenshots included
- [ ] Learning section written

---

## 17. Learning Objectives

### 17.1 By Completing This Project, You Will Learn:

| Category | Specific Skills |
|----------|----------------|
| **AI Integration** | LLM API calls, prompt engineering, structured output parsing |
| **Cloud APIs** | OAuth 2.0, REST API consumption, error handling |
| **Security** | Credential management, scope minimization, secret isolation |
| **Architecture** | Autonomous agent design, polling patterns, state machines |
| **Python** | Async concepts, modular design, type hints |
| **DevOps** | Environment setup, dependency management, logging |

### 17.2 Key Concepts Demonstrated

1. **Idempotency:** Processing emails exactly once
2. **Graceful Degradation:** Continuing despite partial failures
3. **Separation of Concerns:** Each module has one job
4. **Human-in-the-Loop:** Drafts require human approval
5. **Rate Limiting:** Respecting API quotas
6. **Secure by Default:** Secrets never in code

---

## 18. Future Extensions — The Innovation Roadmap 🚀

### 18.1 Philosophy: Built for Growth

This project is intentionally designed with **extensibility as a core principle**. The modular architecture allows new capabilities to be added without rewriting existing code. Think of the current implementation as the **foundation** — a solid base upon which powerful features can be built.

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    INNOVATION PYRAMID                                   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│                           ┌─────────┐                                  │
│                           │ PHASE 4 │  ← Visionary                     │
│                           │ AI-First│    (6+ months)                   │
│                           └────┬────┘                                  │
│                        ┌───────┴───────┐                               │
│                        │    PHASE 3    │  ← Advanced                   │
│                        │  Intelligence │    (3-6 months)               │
│                        └───────┬───────┘                               │
│                    ┌───────────┴───────────┐                           │
│                    │       PHASE 2         │  ← Enhanced               │
│                    │   Core Improvements   │    (1-3 months)           │
│                    └───────────┬───────────┘                           │
│            ┌───────────────────┴───────────────────┐                   │
│            │             PHASE 1 (NOW)             │  ← Foundation     │
│            │     Email → Calendar → Draft          │    (Current)      │
│            └───────────────────────────────────────┘                   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### 18.2 Phase 2: Core Improvements (1-3 Months)

| # | Feature | Description | Complexity | Business Value |
|---|---------|-------------|------------|----------------|
| 1 | **Rescheduling Detection** | Detect "can we move to..." emails and update existing events | High | ⭐⭐⭐⭐⭐ |
| 2 | **Cancellation Handling** | Detect "meeting canceled" emails and remove calendar events | Medium | ⭐⭐⭐⭐ |
| 3 | **Multi-Calendar Support** | Let users choose which calendar (Work, Personal, Project) | Medium | ⭐⭐⭐⭐ |
| 4 | **Recurring Meeting Detection** | Recognize "weekly standup" patterns → create recurring events | High | ⭐⭐⭐⭐⭐ |
| 5 | **Smart Conflict Detection** | Alert when proposed meeting overlaps existing events, suggest alternatives | Medium | ⭐⭐⭐⭐⭐ |

### 18.3 Phase 3: Intelligence Layer (3-6 Months)

| # | Feature | Description | Complexity | Business Value |
|---|---------|-------------|------------|----------------|
| 6 | **Meeting Priority Scoring** | AI assigns urgency levels based on sender VIP status, keywords, deadlines | Medium | ⭐⭐⭐⭐ |
| 7 | **Time Zone Intelligence** | Auto-detect attendees' time zones, show meeting in all relevant zones | Medium | ⭐⭐⭐⭐ |
| 8 | **Location Intelligence** | Detect virtual (Zoom/Teams/Meet) vs. physical meetings, auto-add video links | Low | ⭐⭐⭐ |
| 9 | **Buffer Time Manager** | Automatically add 10-15 min breaks between back-to-back meetings | Low | ⭐⭐⭐⭐ |
| 10 | **Attendee Suggestions** | Based on meeting topic, suggest relevant colleagues from contacts | High | ⭐⭐⭐ |

### 18.4 Phase 4: Visionary Features (6+ Months)

| # | Feature | Description | Complexity | Business Value |
|---|---------|-------------|------------|----------------|
| 11 | **Natural Language Commands** | Reply to agent with "reschedule to Thursday 3pm" and it happens | Very High | ⭐⭐⭐⭐⭐ |
| 12 | **Meeting Decline Assistant** | When calendar is overloaded, draft polite decline suggestions | Medium | ⭐⭐⭐⭐ |
| 13 | **Calendar Analytics Dashboard** | Web UI showing: meetings/week, time distribution, busiest days | High | ⭐⭐⭐⭐ |
| 14 | **Follow-up Task Creator** | Post-meeting: detect action items in follow-up emails → create tasks | Very High | ⭐⭐⭐⭐⭐ |
| 15 | **Meeting Cost Calculator** | Estimate meeting cost based on attendees × hourly rates × duration | Low | ⭐⭐⭐ |
| 16 | **Project Management Integration** | Link meetings to Jira/Asana/Trello tickets automatically | High | ⭐⭐⭐⭐ |

### 18.5 Moonshot Ideas (Research Phase)

These are experimental concepts that push the boundaries of what an email agent could become:

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      🌙 MOONSHOT IDEAS                                  │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  🎯 PREDICTIVE SCHEDULING                                              │
│     AI learns your meeting patterns and pre-blocks "focus time"        │
│     before your calendar fills up                                      │
│                                                                         │
│  🗣️ VOICE BRIEFING GENERATION                                          │
│     Every morning, generate an audio summary: "Today you have          │
│     4 meetings, starting with the Q2 Review at 9am..."                 │
│                                                                         │
│  🤝 NEGOTIATION AGENT                                                   │
│     When two people can't find a time, agent emails both parties       │
│     with compromise suggestions until agreement is reached             │
│                                                                         │
│  📊 MEETING EFFECTIVENESS TRACKER                                       │
│     Post-meeting surveys + AI analysis of outcomes to score            │
│     which meetings were valuable vs. "could have been an email"        │
│                                                                         │
│  🌐 CROSS-ORGANIZATION COORDINATOR                                      │
│     Coordinate meetings across companies by integrating with           │
│     external scheduling tools (Calendly, x.ai, etc.)                   │
│                                                                         │
│  🧠 CONTEXT-AWARE PREPARATION                                           │
│     Before each meeting, auto-generate a prep document with            │
│     relevant emails, documents, and previous meeting notes             │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### 18.6 Extension Architecture

The codebase is designed to make adding features straightforward:

```python
# Example: Adding a new capability is as simple as:

# 1. Create new module in src/extensions/
# src/extensions/conflict_detector.py

# 2. Register in the pipeline
# main.py
from src.extensions import conflict_detector

# 3. Add to processing chain
pipeline = [
    email_processor,
    meeting_extractor,
    conflict_detector,      # ← New capability
    calendar_client,
    draft_generator
]
```

### 18.7 Community Contribution Ideas

Future developers could contribute:

| Contribution Type | Examples |
|------------------|----------|
| **New AI Prompts** | Better meeting extraction, tone variations for drafts |
| **Integrations** | Slack, Microsoft Teams, Discord notifications |
| **Language Support** | Meeting detection in Spanish, Hebrew, French |
| **Calendar Providers** | Outlook Calendar, Apple Calendar support |
| **Analytics** | Meeting pattern visualizations, productivity insights |

---

## 19. Glossary

| Term | Definition |
|------|------------|
| **Agent** | Autonomous software that acts on behalf of a user |
| **Polling** | Repeatedly checking for new data at intervals |
| **Idempotent** | Operation that produces the same result regardless of repetition |
| **OAuth 2.0** | Industry-standard protocol for authorization |
| **LLM** | Large Language Model (like Claude) |
| **Draft** | Email saved but not sent |
| **Scope** | Permission level granted to an application |
| **Rate Limiting** | API restriction on number of requests |

---

## 📋 Appendix: Quick Reference

### Directory Structure

```
L34-mission2/
├── README.md
├── main.py
├── requirements.txt
├── .gitignore
├── venv/
│   └── .gitkeep
├── config/
│   └── parameters.json
├── secrets/                    ◀── GITIGNORED
│   ├── credentials.json
│   ├── token.json
│   └── .env
├── secrets.example/            ◀── SAFE TO COMMIT
│   ├── credentials.example.json
│   └── .env.example
├── src/
│   ├── __init__.py
│   ├── models.py              # Data classes (EmailContent, MeetingDetails, etc.)
│   ├── auth.py                # Google OAuth 2.0 authentication
│   ├── gmail_client.py
│   ├── calendar_client.py
│   ├── claude_client.py
│   ├── email_processor.py
│   ├── meeting_extractor.py
│   ├── draft_generator.py
│   └── utils/
│       ├── __init__.py
│       ├── config.py
│       ├── logger.py
│       └── validators.py
├── docs/
│   ├── PRD.md
│   └── tasks.json
├── results/
│   └── examples/
│       ├── example_1/
│       ├── example_2/
│       └── example_3/
└── logs/
    └── config/
        └── log_config.json
```

---

**Document Status:** ✅ Ready for Approval  
**Next Step:** Create `tasks.json` based on this PRD  
**Approval Required:** Yes, before implementation begins

---

*This PRD was created following the AI Developer Expert course PROJECT_GUIDELINES.md standards.*
