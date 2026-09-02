# ☁️ Cloud Cost Optimizer

A **production-grade** AWS cost optimization dashboard
built with Python.

This project helps enterprises to analyze cloud resources that it is using and provides quantified suggestions so as to reduce resource cost. It also help teams to analyze the status of different AWS resources that they are using by retrieving live status of the resources from the app. Managers can directly delete/stop services from this app.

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

### 2. Install Dependencies

Open your terminal, navigate to the project directory, and install the required Python packages:

```bash

pip install -r requirements.txt

```

### 3. Environment Variables(.env)

The project relies on a .env file to securely load your API keys and configuration settings

**Instruction:** Create a new file in the root directory with `.env` name and add environment variables along with values. For convenience purpose copy paste the below code in the `.env` file:

```env

    # ==========================================
    # AWS Cost Optimizer — Environment Variables
    # ==========================================

    # 1. OpenAI API Key (Required for AI Advisor)
    # Replace 'sk-...' with your actual OpenAI API key.
    OPENAI_API_KEY=sk-your-openai-api-key-here

    # 2. AWS Settings (Optional)
    # By default, the app uses your machine's default AWS CLI profile.
    # You only need to change this if you want to force a specific region.
    AWS_REGION=us-east-1

    # 3. Application Settings
    # Change these to customize your dashboard's look and data pull.
    APP_TITLE=AWS Cost Optimizer
    COST_LOOKBACK_DAYS=30

```

_Note: Never commit your **`.env`** file to GitHub! The **`.gitignore`** file should ensure it stays local._

### 3. Run the Dashboard

Once your .env file is saved and dependencies are installed, launch the app:

```bash

 streamlit run dashboard/app.py

```

Your browser will automatically open to http://localhost:8501.

---

## 📁 Project Structure & Architecture

This project is divided into distinct layers to separate infrastructure, backend logic, and frontend UI.

**Infrastructure:** For infrastructure the system uses Terraform configuration. It creates AWS resources such as lambda Functions, API Gateway, IAM Role, IAM Policies, Log Group. The system can be extended for adding security layer so that only the authorized person should be able to access the resources.

**Backend:** The system uses Python(3.12.3) version. For Agentic AI system uses LangGraph for sharing states between agents. AI can use various tool calls for getting the current status of the resources directly from AWS, and make appropriate suggestions for optimizing the resources.

**Frontend:** The system uses streamlit. It provides the user with useful insights about their resources architecture. Users can view live status of AWS resources. The system shows top services which are contributing to cost and also suggests if it can be optimized by replacing it with some alternative resources.

```text
Project-11-AWS-Cost/
├── .env                          # ⚠️ You create this! (See above)
├── requirements.txt              # Python dependencies
├── PROJECT_SEQUENCE_GUIDE.md     # Tutorial guide on file creation order
├── config/
│   └── settings.py               # Loads .env variables for the app
├── lambda_/                      # Backend: AWS SDK interactions
│   ├── cost_explorer.py          # Fetches billing data
│   ├── services_inventory.py     # Lists running EC2, RDS, S3, etc.
│   └── service_actions.py        # Logic to stop/terminate resources
├── terraform/                    # Infrastructure: Deploying to AWS
│   ├── main.tf                   # Provisions Lambda & API Gateway
│   ├── variables.tf              # Terraform inputs
│   └── outputs.tf                # Terraform outputs
└── dashboard/                    # Frontend: Streamlit App
    ├── app.py                    # Main Home Page (Charts & Metrics)
    ├── pages/
    │   ├── 2_Services.py         # Resource management (Stop/Delete)
    │   └── 3_AI_Advisor.py       # AI Chat interface
    └── utils/
        ├── aws_client.py         # Bridge between UI and Lambda/Boto3
        ├── cost_utils.py         # UI formatting helpers
        └── ai_agent.py           # LangChain Tool & Agent definitions
```

---

### 📊 Dashboard Pages

1. 🏠 **Home (`app.py`)**: Displays your total AWS spend over the last 30 days (or custom range) with beautiful Plotly bar and line charts.

2. 🖥️ **Services (`2_Services.py`)**: A management hub. View all running EC2 instances, RDS instances, S3 Buckets, ECS clusters, Lambda Functions & NAT Gatewat( can be extended to other resources). You can click to get instant AI advice on specific resources, or use the destructive buttons (Stop/Terminate) to manage them.

3. 🤖 **AI Advisor (`3_AI_Advisor.py`)**: A free-form chat interface. Ask the AI to analyze your entire AWS account and find cost-saving opportunities. Teams can directly ask questions about their AWS resource usage, by providing instance name/id or in general, and AI will provide the current resources status and if it can be optimized. The

---

### ⚠️ Safety Warnings for the Tutorial

Because this dashboard connects to a real AWS account, the actions on the **Services** tab are live:

- **Stop vs Terminate EC2**: Stopping is like shutting down a computer (can be restarted). Terminating deletes it forever.
- **S3 Delete**: Deleting a bucket via the dashboard empties all files inside it first, then destroys the bucket. This is irreversible.
- **Always read the confirmation prompts!**
