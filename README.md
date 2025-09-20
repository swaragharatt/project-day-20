# project-day-20
# Spam Email Classifier

A simple **web-based spam email classifier** built with **HTML, TailwindCSS, and JavaScript**.  
This project allows users to **upload a CSV file of emails** and automatically classifies them as **Spam** or **Ham** (not spam) using a **keyword-based scoring system**.  

---

## Features  

- Upload CSV files containing labeled email data (`label,message`)  
- Classifies emails as **Spam** or **Ham** using keyword matching  
- Displays predictions with color-coded result cards  
  - Red for Spam  
  - Green for Ham  
- Shows actual label vs. predicted label with **correct/incorrect** check  
- Automatically truncates long emails for readability  
- Dark theme with Tailwind styling for a modern look  

---

## Technologies Used  

- **HTML5** – Structure  
- **TailwindCSS** – Styling and responsive design  
- **JavaScript (Vanilla)** – File reading, parsing, and classification logic  

---

## Project Structure  

spam-email-classifier/  
│── index.html        # Main app (HTML + TailwindCSS + JavaScript)  
│── README.md         # Documentation  

---

## How It Works  

1. Upload a **CSV dataset** with the format:  
label,message
ham,Hello team, please find attached the report
spam,Congratulations! You have won a free prize now

yaml
Copy code
2. The app processes each row:  
- Splits the content into words  
- Increases spam/ham score based on keywords  
- Predicts label based on higher score  
3. Displays classification results with **highlighted cards**.  

---

## Example Output  

**Input (CSV file):**
label,message
ham,Please schedule the meeting tomorrow
spam,Win cash now by clicking this offer
ham,The project report is attached for review

yaml
Copy code

**Output (App UI):**
- Email: *"Please schedule the meeting tomorrow"* → Prediction: **HAM (Correct)**  
- Email: *"Win cash now by clicking this offer"* → Prediction: **SPAM (Correct)**  
- Email: *"The project report is attached for review"* → Prediction: **HAM (Correct)**  

---

## How to Run  

1. Clone this repository.  
2. Open `index.html` in any modern web browser.  
3. Upload a CSV file and view classification results instantly.  

---

## Output

<img width="1126" height="654" alt="Screenshot 2025-09-20 203118" src="https://github.com/user-attachments/assets/7480a711-bdb7-4f0b-8887-25ab9b18874f" />


**Author**  
Swara Gharat
