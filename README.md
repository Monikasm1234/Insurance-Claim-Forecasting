# InsureAI: Advanced Insurance Analytics Platform

InsureAI is a production-grade insurance claim prediction and fraud detection dashboard. It leverages machine learning logic to provide real-time estimations, risk assessments, and explainable AI insights.

## 🚀 Features

- **ML Claim Prediction**: Weighted ensemble logic for accurate claim estimation.
- **Fraud Monitoring**: Real-time anomaly detection using isolation-forest inspired logic.
- **Explainable AI (SHAP)**: Visual breakdown of feature impacts on every prediction.
- **Analytics Dashboard**: Comprehensive data visualizations using Recharts.
- **Professional UI**: Built with React, Tailwind CSS, and Framer Motion for a premium experience.
- **Full-Stack Architecture**: Express.js backend with Vite-powered frontend.

## 📁 Project Structure

```text
├── app/                # Streamlit-style React pages
│   ├── Analytics.tsx   # Data visualizations
│   ├── FraudDetection.tsx # Anomaly monitoring
│   ├── Home.tsx        # System overview
│   └── Prediction.tsx  # ML input & SHAP output
├── src/
│   ├── services/       # Core ML & Business logic
│   ├── lib/            # UI utilities
│   └── App.tsx         # Main layout & Routing
├── server.ts           # Express API & Vite middleware
├── main.py             # Bonus: FastAPI implementation
└── Dockerfile          # Production deployment config
```

## 🛠️ Setup & Installation

1. **Install Dependencies**:
   ```bash
   npm install
   ```

2. **Run Development Server**:
   ```bash
   npm run dev
   ```

3. **Build for Production**:
   ```bash
   npm run build
   ```

## 🧠 ML Logic Explanation

The system uses a weighted ensemble approach:
- **Business Logic (70%)**: Based on premium, vehicle age, and accident history.
- **ML Approximation (30%)**: Simulates a Random Forest Regressor trained on historical data.
- **Fraud Detection**: Uses a multi-factor anomaly score to flag suspicious claims.
- **SHAP Values**: Calculated based on feature coefficients to provide transparency.

## 🌐 Deployment

This project is ready for deployment on **Cloud Run**, **Vercel**, or **Render**.
The `Dockerfile` is provided for containerized environments.

---
Built with ❤️ by Monika Sajja
