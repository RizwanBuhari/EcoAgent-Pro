# 🌍 EcoAgent Pro  
### Vision-Driven Sustainability Assistant powered by Agentic AI

> **Multimodal AI | Carbon Intelligence | Real-World Action | AWS Cloud-Native**

EcoAgent Pro is an intelligent sustainability assistant designed to transform environmental awareness into meaningful action.  
Using the multimodal capabilities of Amazon Nova 2 Lite (via Amazon Bedrock), the agent analyzes real-world objects from images, estimates their environmental footprint, and provides actionable sustainability recommendations.

This project demonstrates the practical power of Agentic AI — moving beyond information delivery into guided decision-making.

---

## 🚀 Key Features

### 📸 Multimodal Image Analysis
Upload a photo of a household product or waste item and receive:
- Item identification  
- Environmental impact estimation  
- Sustainability insights  

### 🌱 Carbon Footprint Intelligence
Detailed breakdown of:
- Production emissions  
- Transportation impact  
- Waste and recyclability footprint  

Powered securely through Amazon Bedrock.

### 🤖 Agentic Action System
EcoAgent Pro goes beyond analysis. It provides:
- Direct recycling guidance  
- Sustainability improvement suggestions  
- Practical next-step recommendations  

### ☁️ Cloud-Native AWS Architecture
- Hosted on Amazon EC2  
- Secured using IAM Roles  
- No hardcoded credentials  
- Production-ready infrastructure design  

---

## 🏗️ Architecture Overview

User Upload → Streamlit Frontend → Amazon Bedrock (Nova 2 Lite) → Carbon Analysis Engine → Action Recommendations  

Infrastructure Stack:
- EC2 (Compute)  
- IAM (Security)  
- Bedrock (AI Model Access)  

---

## 🛠️ Tech Stack

| Component | Technology |
|------------|------------|
| AI Model | Amazon Nova 2 Lite (via Amazon Bedrock) |
| Cloud Hosting | Amazon EC2 (t3.micro) |
| Frontend | Streamlit |
| Backend | Python 3.9+ |
| AWS SDK | Boto3 |
| Security | AWS IAM Roles |
