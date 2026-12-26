 <div align="center">

# 🚗 CarPulse

### AI-Powered Car Price Prediction & Recommendation System

**Make smarter automotive decisions with Machine Learning and intelligent vehicle recommendations.**

An end-to-end automotive platform that combines Machine Learning-based price prediction with an intelligent recommendation engine to help users evaluate vehicle prices and explore relevant car options.

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![React](https://img.shields.io/badge/React-20232A?logo=react&logoColor=61DAFB)](https://react.dev/)
[![Vite](https://img.shields.io/badge/Vite-646CFF?logo=vite&logoColor=white)](https://vite.dev/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)

[**Live Application**](https://carpulse-lnyzqr36t-acme-4a68.vercel.app/) · [Features](#-features) · [Architecture](#️-system-architecture) · [Tech Stack](#-tech-stack) · [ML Components](#-machine-learning-components) · [Quick Start](#-quick-start) · [API Reference](#-api-reference) · [Roadmap](#-roadmap)

</div>

---

## 🚘 Overview

**CarPulse** is an AI-powered automotive platform designed to make vehicle purchasing decisions smarter, easier, and more data-driven.

The application combines two core capabilities:

- **Car Price Prediction:** Uses Machine Learning to estimate vehicle prices based on available vehicle information.
- **Intelligent Recommendations:** Helps users discover relevant vehicle options based on available vehicle information.

CarPulse follows a modern frontend-backend architecture, with a React-based interface communicating with a FastAPI backend that handles prediction and recommendation requests.

By bringing predictive analytics and vehicle recommendations together, CarPulse aims to make automotive price evaluation more accessible and simplify the vehicle discovery process.

> 🌐 **Explore the platform:** [Launch CarPulse](https://carpulse-lnyzqr36t-acme-4a68.vercel.app/)

---

## ✨ Features

| | **Feature** | **Description** |
|---|---|---|
| 🚗 | **Car Price Prediction** | Estimates vehicle prices using a trained Machine Learning model. |
| 🧠 | **Intelligent Recommendations** | Provides relevant vehicle recommendations based on available vehicle information. |
| 📊 | **Predictive Analytics** | Uses Machine Learning to support data-driven automotive decisions. |
| 🎯 | **Vehicle Evaluation** | Helps users assess estimated vehicle prices. |
| ⚡ | **FastAPI Backend** | Processes prediction and recommendation requests through REST APIs. |
| 🔄 | **Real-Time API Integration** | Connects the frontend with backend prediction services. |
| 🩺 | **Model Health Monitoring** | Provides access to backend health and model version information. |
| 💻 | **Interactive Interface** | Offers a modern interface for interacting with automotive prediction services. |
| 📱 | **Responsive Design** | Provides an accessible web-based application experience. |

---

## 🏗️ System Architecture

CarPulse uses a frontend-backend architecture that separates the user interface from Machine Learning inference and backend processing.

### Architecture Diagram

```mermaid
flowchart TD
    U["👤 User"] --> F["CarPulse React Frontend"]

    F -->|"Vehicle Information"| API["FastAPI Backend"]

    API --> V["Request Processing"]

    V --> P["Price Prediction Service"]

    V --> R["Recommendation Engine"]

    P --> M["Machine Learning Model"]

    M --> PR["Predicted Car Price"]

    R --> RR["Recommended Vehicles"]

    PR --> RES["API Response"]
    RR --> RES

    RES --> API

    API -->|"JSON Response"| F

    F --> D["Interactive Results Dashboard"]
```

### Application Workflow

1. The user interacts with the CarPulse web application.
2. Vehicle information is submitted through the React frontend.
3. The frontend sends requests to the FastAPI backend.
4. The backend processes the submitted vehicle information.
5. The price prediction service generates an estimated vehicle price.
6. The recommendation engine generates relevant vehicle recommendations.
7. The backend returns the results through API responses.
8. The frontend displays the prediction and recommendation results.

---

## 🧰 Tech Stack

### Frontend

| **Technology** | **Purpose** |
|---|---|
| React.js | Component-based user interface |
| Vite | Frontend development and build tooling |
| JavaScript | Application functionality |
| CSS | Styling and responsive layouts |
| Lucide React | Interface icons |

### Backend

| **Technology** | **Purpose** |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API development |
| REST API | Frontend-backend communication |

### Machine Learning

| **Technology** | **Purpose** |
|---|---|
| Scikit-learn | Machine Learning model development |
| Pandas | Data manipulation and processing |
| NumPy | Numerical computations |
| Machine Learning Models | Vehicle price prediction |

### Deployment

| **Platform** | **Purpose** |
|---|---|
| Vercel | Frontend hosting |
| FastAPI Cloud | Backend API hosting |

---

## 🧠 Machine Learning Components

CarPulse combines Machine Learning-based price estimation with an intelligent vehicle recommendation system.

### 1. Car Price Prediction

The price prediction component uses a trained Machine Learning model to estimate vehicle prices from submitted vehicle information.

The prediction workflow:

```mermaid
flowchart TD
    A["Vehicle Information"] --> B["Input Processing"]
    B --> C["Feature Transformation"]
    C --> D["Trained ML Model"]
    D --> E["Price Prediction"]
    E --> F["Estimated Vehicle Price"]
```

The model processes the available vehicle features and generates an estimated price.

### 2. Intelligent Recommendation Engine

The recommendation component helps users explore relevant vehicle options using available vehicle information.

Its general workflow:

```mermaid
flowchart TD
    A["Vehicle Information"] --> B["Recommendation Processing"]
    B --> C["Vehicle Matching"]
    C --> D["Recommendation Engine"]
    D --> E["Relevant Vehicle Options"]
    E --> F["Frontend Display"]
```

### 3. Combined Automotive Intelligence

By integrating price prediction and recommendations, CarPulse brings two useful capabilities into one application:

| **Component** | **Function** |
|---|---|
| Price Prediction | Estimates vehicle prices using Machine Learning. |
| Recommendation Engine | Suggests relevant vehicle options. |
| FastAPI Backend | Coordinates processing and serves API responses. |
| React Frontend | Presents results through an interactive interface. |

*Specific model algorithms, training dataset statistics, and evaluation metrics are not included here because they have not yet been verified.*

---

## 📊 Application Modules

### Car Price Prediction

Submit vehicle information and receive a Machine Learning-generated price estimate.

### Vehicle Recommendations

Explore vehicle suggestions based on available vehicle information.

### Interactive Dashboard

Interact with the platform through a modern React-based interface.

### Backend Health Monitoring

Access backend health and model version information to check service availability.

---

## 📡 API Reference

CarPulse uses FastAPI to expose backend functionality through REST endpoints.

**Backend URL:**

[https://cars-8f427072.fastapicloud.dev](https://cars-8f427072.fastapicloud.dev)

### API Endpoints

The following describes the primary API capabilities. Confirm the exact endpoint paths against the deployed backend.

| **Functionality** | **Description** |
|---|---|
| Health Check | Checks backend availability and reported model status. |
| Price Prediction | Processes vehicle information and generates a price estimate. |
| Recommendations | Processes vehicle information and returns relevant recommendations. |
| Model Information | Provides model version information where supported. |

### Interactive API Documentation

FastAPI supports automatically generated Swagger documentation.

If enabled on the deployed backend, visit:

[**FastAPI Swagger Documentation**](https://cars-8f427072.fastapicloud.dev/docs)

Use the interactive documentation to inspect available endpoints, request parameters, and response schemas.

---

## 🚀 Quick Start

Follow these instructions to run the CarPulse frontend locally.

### Prerequisites

- Node.js
- npm
- Git
- A running FastAPI backend or access to the deployed API

### 1. Clone the Repository

```bash
git clone https://github.com/safi-datascientist/CARPULSE.git

cd CARPULSE
```

### 2. Install Dependencies

```bash
npm install
```

### 3. Configure Environment Variables

Create a `.env` file in the frontend root directory:

```env
VITE_API_BASE_URL=https://cars-8f427072.fastapicloud.dev
```

This variable configures the API base URL used by the frontend.

### 4. Start the Development Server

```bash
npm run dev
```

The application will be available at:

```text
http://localhost:5173
```

### 5. Build for Production

```bash
npm run build
```

The production-ready frontend files will be generated inside the `dist` directory.

### 6. Preview Production Build

```bash
npm run preview
```

---

## 🔗 Project Links

| **Resource** | **Link** |
|---|---|
| Live Application | [CarPulse](https://carpulse-lnyzqr36t-acme-4a68.vercel.app/) |
| Backend API | [FastAPI Backend](https://cars-8f427072.fastapicloud.dev) |
| GitHub Repository | [CarPulse](https://github.com/safi-datascientist/CARPULSE) |
| API Documentation | [Swagger UI](https://cars-8f427072.fastapicloud.dev/docs) |

---

## 🔒 Important Implementation Details

- The frontend communicates with the FastAPI backend through API requests.
- The API base URL is configured using `VITE_API_BASE_URL`.
- The production frontend should communicate with the deployed backend rather than localhost.
- Backend requests should validate incoming vehicle information.
- Machine Learning inference should be handled by the backend.
- Configure CORS to allow requests from the deployed frontend origin.
- Keep private credentials and environment variables out of public repositories.
- Ensure the deployed frontend and backend use compatible API request and response schemas.

---

## 🚀 Deployment

CarPulse uses separate deployment environments for the frontend and backend.

| **Component** | **Platform** |
|---|---|
| Frontend | Vercel |
| Backend API | FastAPI Cloud |
| Machine Learning Inference | FastAPI Backend |

### Production Checklist

- [ ] Verify the deployed frontend.
- [ ] Verify backend API availability.
- [ ] Configure the production API URL.
- [ ] Configure CORS for the frontend domain.
- [ ] Test car price prediction functionality.
- [ ] Test vehicle recommendation functionality.
- [ ] Verify API response handling.
- [ ] Confirm model health and version information.
- [ ] Test the production build.

---

## 🔮 Roadmap

Potential improvements for future versions of CarPulse:

- [ ] Advanced vehicle recommendation algorithms.
- [ ] Personalized vehicle recommendations.
- [ ] Vehicle price comparison.
- [ ] Historical automotive price trends.
- [ ] Vehicle market analytics dashboard.
- [ ] Expanded vehicle dataset coverage.
- [ ] Model explainability and feature importance.
- [ ] Prediction history and saved vehicles.
- [ ] Advanced vehicle filtering.
- [ ] Automated model retraining.
- [ ] Database integration.
- [ ] User authentication and personalized profiles.
- [ ] Docker-based deployment.
- [ ] CI/CD pipeline integration.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome.

To contribute:

1. Fork the repository.
2. Create a feature branch:

   ```bash
   git checkout -b feature/amazing-feature
   ```

3. Commit your changes:

   ```bash
   git commit -m "Add amazing feature"
   ```

4. Push your branch:

   ```bash
   git push origin feature/amazing-feature
   ```

5. Open a Pull Request.

---

## 📄 License

Distributed under the **MIT License**, if applicable to the repository.

See the `LICENSE` file for details.

---

## 👨‍💻 Author

**Safi Hamid**

Machine Learning & Data Science

- 🌐 **Live Application:** [CarPulse](https://carpulse-lnyzqr36t-acme-4a68.vercel.app/)
- 💻 **GitHub:** [@safi-datascientist](https://github.com/safi-datascientist)

---

<div align="center">

**If you find CarPulse useful, consider giving the project a ⭐**

*CarPulse · AI-Powered Automotive Intelligence · 2026*

</div>
