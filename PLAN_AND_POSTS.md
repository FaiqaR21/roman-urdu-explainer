# Roman Urdu Explainer: 10 din ke LinkedIn posts

Poora app ab ban chuka hai. Lekin LinkedIn par roz **ek feature** dikhayein, taake 10 din tak roz post ho aur audience bane.

| Din | Is din kya dikhana hai | Picture / video |
|---|---|---|
| 1 | Text paste, Roman Urdu explanation | screenshots/2_result.png |
| 2 | PDF upload | PDF drag karte hue 15 sec video |
| 3 | Quiz | screenshots/3_quiz.png |
| 4 | GitHub par code | GitHub repo page ka screenshot |
| 5 | Live link (Render) | Phone par live app ka screenshot |
| 6 | Lambi lecture parts mein | "Part 1 of 3" wala screenshot |
| 7 | Nayi design + mobile | Laptop aur phone side by side |
| 8 | History save | Purani explanation par click ki video |
| 9 | PDF study sheet download | Download hui PDF ka screenshot |
| 10 | Feedback aur results | Doston ke feedback quotes |

Tip: Har post ke 1 ghante andar comments ka jawab zaroor dein. Live link (Day 5 ke baad) har post ke pehle comment mein daalein.

---

## Day 1

Day 1 of building in public: **Roman Urdu Explainer** 🇵🇰

Every semester I see the same thing. Students understand a topic perfectly when a friend explains it in Urdu, but the slides are in heavy English.

So I'm building a small tool to fix that. Paste any English lecture text, and it explains it in simple Roman Urdu:
✅ a short summary
✅ key points
✅ real-life examples
✅ meanings of difficult words

Stack:
🔹 Backend: FastAPI (Python)
🔹 AI: Google Gemini API (free tier)
🔹 Frontend: HTML + JavaScript

One thing I learned today: asking the AI to reply in JSON instead of free text makes it much easier to show clean sections on the page.

Tomorrow: PDF upload, so you can drop in your lecture slides directly.

If you're a student, which subject should I test it on first? 👇

#BuildInPublic #Python #FastAPI #GenerativeAI #Pakistan #StudentProjects

---

## Day 2

Day 2 of building **Roman Urdu Explainer** 📄➡️🇵🇰

Nobody copy-pastes lecture text before an exam. You just have the PDF.

So today I added **PDF upload**. Drop in your slides and the app:
✅ pulls the text out of every page
✅ ignores slide noise like page numbers and headers
✅ explains it in simple Roman Urdu

I tested it on my own NLP lecture notes and it worked on the first try.

What I learned: not every PDF has text. Scanned slides are just images, so the app now tells you clearly instead of failing silently.

Tomorrow: a quiz in Roman Urdu, so you can check if you actually understood. 🧠

#BuildInPublic #Python #FastAPI #GenerativeAI #Pakistan #StudentProjects

---

## Day 3

Day 3: Reading is not the same as understanding. 🧠

So **Roman Urdu Explainer** now makes a **quiz** from your lecture:
✅ MCQs in Roman Urdu
✅ instant green/red feedback
✅ a short reason why the answer is right
✅ a score at the end

The trick: I ask the AI for the explanation AND the quiz in one request, as JSON. The backend then checks every question (exactly 4 options, a valid correct answer) before showing it. If the AI makes a broken question, it is simply dropped.

I scored 2/6 on my own Text Classification lecture. Clearly I need this app more than anyone 😅

What score would you get on your hardest subject? 👇

#BuildInPublic #EdTech #GenerativeAI #Python #Pakistan

---

## Day 4

Day 4: **Roman Urdu Explainer** is now on GitHub 🚀

Today was less about features and more about doing things properly:
🔹 a clean README with setup steps
🔹 a .gitignore so my API key never goes public
🔹 clear folder structure: backend/ and frontend/

Lesson learned: never put an API key inside code. It lives in a .env file that stays on my laptop.

Repo link in the first comment. Stars and feedback are welcome ⭐

Tomorrow: making it live so anyone can use it from their phone.

#BuildInPublic #GitHub #OpenSource #Python #WomenInTech

---

## Day 5

Day 5: **Roman Urdu Explainer is LIVE** 🎉

You can now open it on your phone, upload a lecture PDF and get a Roman Urdu explanation plus a quiz.

Total cost: Rs. 0
🔹 Hosting: Render free plan
🔹 AI: Google Gemini free tier
🔹 Deployment: one render.yaml file, connected to GitHub

Honest note: on the free plan the app "sleeps" when nobody uses it, so the first load takes about 40 seconds. After that it's fast.

Link in the first comment. Try it with your toughest lecture and tell me what breaks 👇

#BuildInPublic #Deployment #FastAPI #GenerativeAI #Pakistan #StudentProjects

---

## Day 6

Day 6: What about a 30-page lecture? 📚

Free AI tiers have limits, and very long text gives weaker answers anyway. So **Roman Urdu Explainer** now:
✅ splits long lectures into parts (at paragraph breaks, not mid-sentence)
✅ explains each part separately, labeled "Part 1 of 3"
✅ combines all the quiz questions at the end
✅ waits and retries automatically if the free limit is hit

This is the same idea as "chunking" in RAG systems. I finally understood why it matters by building it myself.

#BuildInPublic #GenerativeAI #LLM #Python #Learning

---

## Day 7

Day 7: Same app, new look 🎨

Most students will open this on their phones, so I redesigned **Roman Urdu Explainer**:
✅ tabs for "Text" and "PDF"
✅ drag and drop for PDFs
✅ a loading spinner instead of a frozen screen
✅ layout that works on mobile

Before vs after in the pictures. Which one would you use? 👇

#BuildInPublic #UIDesign #Frontend #WebDevelopment #StudentProjects

---

## Day 8

Day 8: Never lose your notes again 🕘

**Roman Urdu Explainer** now saves your last 15 explanations. Click any one and it opens instantly, with the quiz, without calling the AI again.

No login, no database: it is saved in your own browser (localStorage). Your notes stay on your device.

Next step I'm thinking about: optional login with Supabase so notes sync between phone and laptop. Would you use that? 👇

#BuildInPublic #JavaScript #WebDevelopment #Privacy #StudentProjects

---

## Day 9

Day 9: Turn any lecture into a study sheet ⬇️

New button in **Roman Urdu Explainer**: "PDF study sheet download".

You get a clean, printable PDF with:
✅ summary and key points in Roman Urdu
✅ examples and difficult words
✅ the quiz WITH answers at the end

No extra library needed: it uses the browser's own "Save as PDF" with a special print layout that hides buttons and shows the answers.

Perfect for the night before the exam 📖

#BuildInPublic #EdTech #WebDevelopment #Students #Pakistan

---

## Day 10

Day 10 of building **Roman Urdu Explainer** in public 🙌

10 days ago it was an idea: lecture slides are in English, but we understand best in our own language.

Today it:
✅ explains text or PDFs in simple Roman Urdu
✅ handles long lectures part by part
✅ quizzes you and shows your score
✅ saves your history
✅ makes a printable study sheet
✅ is live and free to use

What I learned:
1️⃣ Ship something small on Day 1. Improve it every day.
2️⃣ Free tools (Gemini, Render, GitHub) are enough to build something real.
3️⃣ Building in public keeps you consistent.

[Add 1-2 feedback quotes from classmates here]

Thank you to everyone who tried it and sent feedback. Link in the first comment. What should I build next? 👇

#BuildInPublic #GenerativeAI #Python #FastAPI #WomenInTech #Pakistan
