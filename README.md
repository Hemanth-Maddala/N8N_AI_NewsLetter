# 📰 AI Newsletter Generator

An end-to-end automated system that generates dynamic AI-powered newsletters using real-time data and delivers them as beautifully formatted PDFs via email.

---

## Intructions before downloading workflow (My workflow.json)

About API_Key

- For Basic LLM and AI Agent nodes , I used gemini, so gemini API Key must be authenticated for those nodes 
- For HTML -> PDF, i used PdfShift, so in wokflow json file you must replace the "X-API-Key" value with your API-KEY and download the file
- Open this JSON file in your n8n to use my workflow

---

## 📄 Sample Newsletter Output

![Workflow](images/email_output2.png)
👉 [Click here to view full PDF](result.pdf)

---

## 🚀 Overview

This project integrates **Streamlit (frontend)** with **n8n (workflow automation)** to create a seamless pipeline that:

- 📡 Fetches real-time data  
- 🤖 Generates AI-curated newsletter content  
- 📄 Converts HTML → PDF  
- 📩 Sends the newsletter to the user's email  

---

## 🧠 Workflow Architecture

![Workflow](images/main_workflow.png)

---

## ⚙️ How It Works

1. User enters:
   - Name  
   - Email  
   - Selects action (Preview / Send PDF)

2. Streamlit sends request to **n8n webhook**

3. n8n workflow:
   - Fetches latest data using RSS feeds  
   - Processes content using **Google Gemini AI**  
   - Formats newsletter into HTML  
   - Converts HTML → PDF  
   - Sends email OR returns preview  

---

## 🔑 Key Features

### 📡 Real-Time Data Fetching
- Uses **RSS feeds**
- Dynamically pulls latest news/articles
- Ensures fresh content every time

### 🤖 AI-Powered Content Generation
- Powered by **Google Gemini**
- Summarizes and structures content into a professional newsletter

### 📄 HTML → PDF Conversion
- Uses **PDFShift API**
- Converts HTML into high-quality PDF

### 📩 Email Automation
- Sends newsletter directly to user’s email
- Fully automated via n8n workflow

### 👀 Live Preview
- Preview newsletter before sending
- HTML rendered directly in frontend

### 🔗 Webhook Integration
- Single webhook handles:
  - Preview generation
  - Email delivery

---

## 🧰 Tech Stack

- **Frontend:** Streamlit  
- **Automation:** n8n  
- **AI Model:** Google Gemini  
- **PDF API:** PDFShift  
- **Data Source:** RSS Feeds  
- **Email Service:** Gmail (n8n)

---

## 🔄 Workflow Highlights

- Multi-source data merging (RSS + AI)
- Conditional execution (Preview vs Email)
- Fully automated pipeline
- Serverless execution using n8n cloud

---

## 📌 Use Cases

- Automated newsletters  
- AI content curation  
- Daily/weekly digest systems  
- Email marketing automation  

---

## 💡 Future Improvements

- Topic-based personalization  
- Scheduled delivery  
- Multi-language support  
- UI enhancements  

---

## 🙌 Conclusion

This project demonstrates how **AI + Automation + APIs** can be combined to build a powerful real-world application that saves time and delivers value instantly.
