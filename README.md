#  Conversational Data Explorer for Educational Datasets

A lightweight conversational interface that lets users explore educational data (like student test scores) using plain English prompts. This project is inspired by research on human-centered AI and conversational data analysis, particularly the paper _“Data Has Entered the Chat”_ by the INSIGHT Lab.

---

## Features

- Natural language query interface (e.g., "What is the average math score?")
- Textual responses and visualizations (e.g., charts grouped by gender)
- Gender-based filtering via dropdown
- Error handling for unsupported querie
---

## 🛠️ Technologies Used

| Tool        | Purpose                          |
|-------------|----------------------------------|
| Python      | Backend logic                    |
| Streamlit   | Frontend app framework           |
| Pandas      | Data processing                  |
| Altair      | Data visualization (bar charts)  |
| CSV File    | Educational dataset input        |

---

## 📁 Project Structure
convo-data-explorer/
├── app.py # Main Streamlit application
├── data/
│ └── StudentsPerformance.csv # Dataset of student scores
├── README.md # Project documentation
└── .gitignore # Ignore unnecessary files



