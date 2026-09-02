# ☁️ Cloud Cost Optimizer

A **production-grade** AWS cost optimization dashboard
built with Python.

This project helps enterprises to analyze cloud resources that it is using and provides quantified suggestions so as to reduce resource cost. It also help teams to analyze the status of different AWS resources that they are using by showing live status of the resources. Managers can directly delete/stop services from this app.

## 🏗️ Technology Stack

| Layer                     | Technology                |
| ------------------------- | ------------------------- |
| Dashboard                 | Streamlit                 |
| AWS SDK                   | boto3 (Python)            |
| AI Agent                  | LangChain + OpenAI GPT-4o |
| Infrastructure (Optional) | Terraform                 |
| Data Visualization        | Plotly                    |

---

## 🚀 Quick Start Guide

Anyone can easily clone and run the project by following the below instructions:

### 1. Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.10+** — Required for Streamlit & LangChain
- **AWS CLI** — Must be installed and configured
- **OpenAI API Key** — Required for the AI Advisor feature
