# Roman Urdu Explainer

English lecture paste karein ya PDF upload karein, aur usay **asaan Roman Urdu** mein samjhein: summary, key points, examples, mushkil words ke matlab, aur aakhir mein **quiz**.

**Features**
- ✍️ Text paste ya 📄 PDF upload (drag & drop)
- 📚 Lambi lecture khud hisson (parts) mein toot kar explain hoti hai
- 🧠 Roman Urdu quiz (MCQs), foran sahi/ghalat aur score
- 🕘 Purani explanations browser mein save rehti hain
- ⬇️ PDF study sheet download (quiz ke jawab ke saath), 📋 copy button
- 📱 Mobile par bhi theek chalti hai

**Tech:** FastAPI (Python) · Google Gemini API (free tier) · pypdf · HTML/CSS/JavaScript · Render / Docker

![Result](screenshots/2_result.png)

---

## Laptop par chalayein (Windows, VS Code PowerShell)

Har command alag alag chalayein. Pehle VS Code mein `roman-urdu-explainer` folder kholein, phir **Terminal > New Terminal**.

**1. Backend folder mein jayein**
```powershell
cd backend
```

**2. venv banayein (sirf pehli dafa)**
```powershell
py -3.13 -m venv venv
```

**3. Packages install karein**
```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

**4. API key check karein**
`backend\.env` file mein yeh line honi chahiye (key aapki apni):
```
GEMINI_API_KEY=aapki-key
```
Key nahi hai? https://aistudio.google.com/apikey se free banayein. Key kabhi kisi ko na dein.

**5. App chalayein**
```powershell
.\venv\Scripts\python.exe -m uvicorn main:app --reload
```

**6. Browser mein kholein:** http://127.0.0.1:8000

Band karna ho to terminal mein **Ctrl + C**.

---

## GitHub par daalein (Day 4)

1. https://github.com/new par jayein. Name: `roman-urdu-explainer`, **Public**, phir **Create repository**.
2. VS Code terminal mein (project ke main folder mein, `backend` mein nahi):
```powershell
cd ..
git init
git add .
git commit -m "Roman Urdu Explainer"
git branch -M main
git remote add origin https://github.com/AAPKA-USERNAME/roman-urdu-explainer.git
git push -u origin main
```
`.gitignore` ki wajah se aapki `.env` (key) aur `venv` GitHub par **nahi** jayengi. Push ke baad GitHub par check kar lein ke `.env` nazar na aaye.

## Free mein live karein (Day 5, Render)

1. https://render.com par GitHub se sign up karein.
2. **New + > Blueprint** choose karein aur apni `roman-urdu-explainer` repo select karein. `render.yaml` se saari settings khud aa jayengi.
3. Jab `GEMINI_API_KEY` maange, apni key paste karein. Phir **Apply**.
4. 3 se 5 minute mein link milega, jaise `https://roman-urdu-explainer.onrender.com`.

Free plan par app 15 minute khali rehne ke baad so jati hai. Pehli dafa kholne par 30 se 50 second lagte hain, phir tez chalti hai.

---

## Kaise kaam karti hai

```
Browser (frontend/index.html)
   |  text ya PDF
   v
FastAPI (backend/main.py) --> PDF se text nikalo (pypdf)
   |                      --> lambi ho to parts mein todo
   v
Google Gemini --> har part ka JSON: summary, points, examples, glossary, quiz
   |
   v
Browser: sections + quiz dikhata hai, history save karta hai
```

Files:
- `backend/main.py` server aur AI wala kaam
- `frontend/index.html` jo page aap dekhti hain
- `render.yaml` free hosting settings
- `Dockerfile` Docker se chalane ke liye (optional)
- `PLAN_AND_POSTS.md` 10 din ke LinkedIn posts
