# 📘 Pulse – Module Extraction AI Agent

An AI-powered Streamlit application that automatically extracts **structured modules and submodules** from documentation-based help websites and outputs them as **clean, downloadable JSON**.

---

## 🚀 Overview

Modern software products have extensive documentation spread across multiple help pages. Understanding and structuring this information manually is time-consuming and error-prone.

**Pulse – Module Extraction AI Agent** solves this problem by:

* Crawling help documentation websites
* Identifying **key modules** and their **submodules**
* Generating **accurate descriptions** using only extracted content
* Presenting results via an intuitive **Streamlit UI**
* Allowing users to **download structured JSON output**

This tool is especially useful for **product managers, technical writers, analysts, and platform teams**.

---

## ✨ Features

### Core Functionality

* Accepts **one or multiple documentation URLs**
* Recursively crawls all relevant pages within each domain
* Extracts meaningful documentation content (ignores headers, footers, navigation)
* Infers:

  * Top-level **Modules**
  * Nested **Submodules**
  * Detailed descriptions for each
* Outputs results in a **structured JSON format**
* Interactive **Streamlit UI** with real-time visualization
* One-click **JSON download**

---

## 🧠 Example Use Case

For a product like Instagram:

* **Modules**: Account Settings, Reels, Stories, Content Sharing
* **Submodules**: Delete Account, Create Reels, Edit Stories, Tag Users
* Each module and submodule is described using official documentation text only

---

## 🖥️ Application UI Flow

1. **Initial Screen**

   * Center-aligned URL input and “Extract Modules” button

2. **Processing State**

   * Input panel moves to the left
   * Output and progress appear on the right

3. **Final Output**

   * Top summary section:

     ```
     Extraction complete
     Modules extracted successfully!
     📦 Total Modules
     🧩 Total Submodules
     ⬇️ Download JSON
     ```
   * Expandable modules and submodules
   * Raw JSON viewer

---

## 📂 Output Format

```json
[
  {
    "module": "Account Settings",
    "Description": "Includes tools for managing user preferences, privacy, and credentials.",
    "Submodules": {
      "Change Username": "Explains how users can update their Instagram username.",
      "Deactivate Account": "Details steps to temporarily disable an account."
    }
  }
]
```

---

## 🏗️ Architecture

```
Input URLs
   ↓
Recursive Crawler
   ↓
HTML Content Cleaner
   ↓
Section Hierarchy Builder
   ↓
Module & Submodule Inference
   ↓
Structured JSON Output
   ↓
Streamlit UI + Download
```

---

## 🛠️ Tech Stack

| Component          | Technology                         |
| ------------------ | ---------------------------------- |
| Language           | Python 3.9+                        |
| UI                 | Streamlit                          |
| Crawling           | requests, BeautifulSoup            |
| Content Extraction | trafilatura                        |
| Processing         | Custom hierarchy & inference logic |
| Output             | JSON                               |
| Version Control    | Git                                |

---

## 📁 Project Structure

```
pulse-module-extractor/
│
├── app.py                    # Streamlit UI
├── module_extractor.py       # Core extraction logic
│
├── crawler/
│   ├── crawler.py            # Recursive crawler
│   ├── url_utils.py          # URL validation & normalization
│
├── processing/
│   ├── content_cleaner.py    # Content cleaning
│   ├── hierarchy.py          # Section hierarchy extraction
│
├── inference/
│   ├── module_infer.py       # Module & submodule inference
│
├── output/
│   ├── formatter.py          # JSON formatting
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone <your-private-repo-url>
cd pulse-module-extractor
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate:

* **Windows**: `venv\Scripts\activate`
* **Mac/Linux**: `source venv/bin/activate`

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

### Streamlit UI

```bash
streamlit run app.py
```

Open in browser:

```
http://localhost:8501
```

---

### CLI Mode (Optional)

```bash
python module_extractor.py --urls https://help.zluri.com/
```

---

## 🧪 Tested Documentation Sources

The application has been tested on:

1. [https://support.neo.space/hc/en-us](https://support.neo.space/hc/en-us)
2. [https://wordpress.org/documentation/](https://wordpress.org/documentation/)
3. [https://help.zluri.com/](https://help.zluri.com/)
4. [https://www.chargebee.com/docs/2.0/](https://www.chargebee.com/docs/2.0/)

---

## 🎁 Bonus Features – Current Status

### Advanced Features

* ✅ Multiple documentation sources
* 🟡 Partial support for different documentation formats (HTML-based)
* 🟡 Basic performance optimizations (URL deduplication, crawl limits)
* ❌ Confidence scores (future enhancement)
* ❌ Caching (can be added via Streamlit cache)

### Technical Improvements

* ❌ Docker containerization (future enhancement)
* ❌ API endpoint (FastAPI-ready architecture)
* 🟡 Modular design for scalability

---

## 📌 Assumptions

* Documentation pages are publicly accessible
* Content is primarily HTML-based
* Meaningful structure is represented using headings (`h1–h3`)
* English-language documentation

---

## ⚠️ Limitations

* JavaScript-heavy or authenticated documentation may not be fully extracted
* PDF and Markdown-only documentation not supported
* Very deep nesting levels may be flattened
* Tables are converted into text representations

---

## 📹 Demo & Visuals

* Screenshots of UI and output included in repository
* 5-minute walkthrough video (Loom / Drive link to be added)
* DriveLink: https://drive.google.com/drive/folders/1jwpk1bpMbnf87OQUExdScY2vWOMKF9wT?usp=drive_link
---

## 🧭 Future Enhancements

* Confidence scoring for modules and submodules
* Caching to improve performance
* Dockerized deployment
* REST API support
* Async crawling for faster processing
* Dark mode & advanced UI filters

---

## 👨‍💻 Author

Developed as part of the **Pulse – Module Extraction AI Agent Assignment**
Designed with focus on **accuracy, scalability, and usability**.

---
