# ☁️ Cloud Engineering Technical Interview

Welcome to the Cloud Engineering Technical Interview!  
This exercise is designed to take about **60 minutes**. The goal is not only to test your technical skills, but also to understand how you **reason through problems, make tradeoffs, and communicate solutions**.

## 📋 Format

The interview is broken into four sections:

1. **Scenario-Based Design Problem (15 min)**  
2. **Hands-On Practical Exercise (20–25 min)**  
3. **Troubleshooting Scenario (10–12 min)**  
4. **Discussion & Wrap-Up (5–7 min)**  

You may use online documentation and references during the interview, but **AI-assisted coding tools (e.g., GitHub Copilot, ChatGPT, etc.) are not permitted**.  
We want to see *your* problem-solving approach and how you think.  

## 1. Scenario-Based Design Problem (15 min)

We will use **[Excalidraw](https://excalidraw.com/)** (an online collaborative whiteboard) for this portion of the interview.  
You’ll be asked to **sketch a solution design** and talk through your reasoning.  

**Prompt:**  
You are tasked with setting up networking for a new multi-tier Azure application that will be deployed using **Azure App Service** for the application tier and **Azure SQL** for the database tier.  

**Requirements:**  
- Create a **VNET** for the environment.  
- Add **two subnets** (one for the App Service integration, one for Azure SQL).  
- Apply **Network Security Groups (NSGs)** to control traffic.  
- Ensure the design follows **security and governance best practices**.  
- Extend your design to support **multiple subscriptions** aligned with landing zone stages (e.g., Dev, Test, Prod).  

**Note:**  
We’re not looking for perfect diagrams — the goal is to understand **your approach, tradeoffs, and communication**.  

## 2. Hands-On Practical Exercise (20–25 min)

In this portion, you’ll implement a small part of the design from the whiteboard session using **Terraform**.  

We’ve provided starter files in the `/terraform` folder so you don’t have to begin from scratch.  

**Task:**  
Update the provided Terraform configuration to:  
- Deploy a **VNET**.  
- Create **two subnets**:  
  - One for **App Service integration**.  
  - One for **Azure SQL**.  
- Attach **NSGs** to each subnet with rules that:  
  - Allow only necessary traffic between the App Service subnet and the SQL subnet.  
  - Deny public inbound access by default.  
- Add **tags** for governance (e.g., `Environment = Dev`).  

**Bonus (if time allows):**  
- Parameterize your module to support multiple environments (Dev, Test, Prod).  
- Add an output for subnet IDs so they can be referenced by other modules.  

**Guidelines:**  
- Focus on clarity and structure over completeness.  
- Think about how your Terraform design would scale across multiple landing zones.  
- You may pseudocode portions if syntax slips your mind, as long as you explain your intent.  

## 3. Troubleshooting Scenario (10–12 min)

**Prompt:**  
Your team has just deployed a new Azure App Service that connects to an **Azure SQL Database** through a private endpoint in a VNET.  

Users are reporting **frequent connection timeouts** from the App Service to the database.  
- The App Service shows no errors when running locally.  
- Azure SQL is healthy, and metrics show normal CPU and memory usage.  
- Network Security Groups (NSGs) are in place for both subnets.  

**Questions to Discuss:**  
1. How would you begin diagnosing the connectivity issue?  
2. What Azure monitoring or observability tools would you use (e.g., Log Analytics, Network Watcher, App Insights)?  
3. How would you validate whether NSG or private endpoint configurations are the root cause?  
4. If this issue occurred in **Prod only**, but not **Dev**, what would you investigate in the landing zone setup?  
5. How would you communicate findings and next steps to stakeholders?  

## 4. Discussion & Wrap-Up (5–7 min)

This is your time to ask questions about:  
- The role  
- The team and culture  
- The types of projects you’d be working on  

## ✅ Best Advice

- **Think aloud** – explain what you’re doing and why.  
- **Ask clarifying questions** – just like you would on the job.  
- **Focus on reasoning over perfection** – we care more about your approach than getting every line of code exactly right.  

Good luck, and we look forward to working through this with you!