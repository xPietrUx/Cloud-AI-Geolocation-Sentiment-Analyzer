# Cloud AI Sentiment Analyzer ☁️📊

## Overview

A containerized web application built with Python (Flask) that leverages **Google Cloud Platform (GCP)** to perform natural language sentiment analysis and entity extraction on user reviews. It also integrates the **Google Maps API** for geolocation mapping of the reviewed entities.

This project goes beyond simple scripting by incorporating secure containerization, input sanitization, and academic-grade documentation.

## System Architecture & Logic

To ensure scalability and maintainability, the application follows a strict modular architecture.

### High-Level Architecture

The Flask controller acts as the orchestrator between the user interface and external Cloud APIs.
![System Architecture](media/graph2.png)

### Operational Flow

The application sanitizes incoming data before transmitting it to GCP, ensuring no malicious payloads are processed.
![Program Flowchart](media/graph1.png)

---

## User Interface Showcase

The project features a clean, responsive, and modern UI built with Bootstrap 5 and custom CSS animations.

### Full Dashboard View

![Full Application View](media/ui.png)

### Input Form & Result Card

The system returns a classified sentiment badge, an exact AI confidence score, extracted entity tags, and a direct link to the geolocation.
![Input Form](media/ui2.png)
![Result Card](media/ui3.png)

---

## Tech Stack & External Services

- **Backend:** Python 3, Flask
- **Cloud APIs:** \* Google Cloud Natural Language API (Sentiment & Entity Extraction)
    - Google Maps Geocoding API (Text-to-Coordinate translation)
- **Frontend:** HTML5, Bootstrap 5, Bleach (Sanitization)
- **Infrastructure:** Docker, Docker Compose
- **Documentation:** LaTeX (Beamer)

## Security Highlights (SecOps)

This project was built adhering to enterprise security best practices:

- **Input Sanitization:** Utilizes the `bleach` library to strip potentially malicious scripts, preventing Cross-Site Scripting (XSS).
- **Secret Management:** Sensitive API keys and Flask secret keys are loaded strictly via `.env` variables.
- **Container Security:** Google application credentials (`key.json`) are mounted into the Docker container as read-only (`:ro`) volumes.

## Running the Application Locally

### Prerequisites

- Docker and Docker Compose installed.
- A GCP Service Account JSON key (`google-credentials.json`).
- A Google Maps API key.

### Configuration

1. Clone the repository.
2. Create a `.env` file in the root directory by defining the required variables:

```env
# Flask Configuration
FLASK_APP=app.py
FLASK_ENV=development
FLASK_SECRET_KEY=your_secure_random_key

# Google Cloud & API Keys
GOOGLE_APPLICATION_CREDENTIALS=google-credentials.json
GOOGLE_MAPS_API_KEY=your_maps_api_key
```

3. Place your GCP service account key in the root directory and ensure it is named google-credentials.json.
4. Security Note: Ensure both .env and google-credentials.json are listed in your .gitignore to prevent secret leakage.

### Deployment

Deploy the containerized application using Docker Compose:

```bash
docker-compose up --build -d
```

The application will be securely exposed at `http://localhost:5000`.
