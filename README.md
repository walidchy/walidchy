<h1 align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="./assets/banner-static.svg">
    <img src="./assets/banner.svg" width="100%" alt="Walid Chyboub, Full-Stack Developer, Software and AI Engineer">
  </picture>
</h1>

<p align="center">
  <a href="https://walidchyboub.com/"><strong>Portfolio</strong></a>
  &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/walid-chyboub-0b2108297/"><strong>LinkedIn</strong></a>
  &nbsp;·&nbsp;
  <a href="https://walidchyboub.com/Walid-Chyboub-fr.pdf"><strong>CV (French)</strong></a>
  &nbsp;·&nbsp;
  <a href="mailto:chyboubwalid@gmail.com"><strong>Email</strong></a>
</p>

I build web apps and AI tools, including assistants that run on your own computer and show how they got their answer. I’m studying for a master’s in software engineering and AI at ENSIAS in Morocco, and I’ve done two full-stack internships.

**Open to freelance projects and full-stack roles.**

## NEXUS, my own Jarvis

<p align="center">
  <a href="https://walidchyboub.com/projects/nexus/"><img src="./assets/projects/nexus.webp" width="74%" alt="NEXUS checks Downloads, creates a Photos folder and verifies that both photos moved. Three lights on the blue core trace the steps."></a>
  <a href="./assets/projects/nexus-voice.webp"><img src="./assets/projects/nexus-voice.webp" width="23%" alt="Phone Link answers a question in Darija about tomorrow’s schedule. The sample calendar shows an algorithms exam at 9."></a>
</p>

Say “Fi9 Jarvis” or clap twice, then ask in English, French or Darija. NEXUS shows its plan, runs it on your Windows PC and checks the result. With [Phone Link](https://github.com/walidchy/NEXUS/blob/main/docs/PHONE_LINK.md), you can follow the steps and approve reversible changes from your phone over home Wi-Fi.

**[0.9 preview on `main`](https://github.com/walidchy/NEXUS/blob/main/PROGRESS.md#what-09-brings-together)** · Ask your phone *“Chno 3ndi ghedda?”* (“What’s on my calendar tomorrow?”). You can also move files between devices or get a briefing with your schedule, unread mail and local weather.

<details>
  <summary>See approvals, briefings and file transfers on a phone (sample data)</summary>
  <p align="center">
    <a href="./assets/projects/nexus-phone.webp"><img src="./assets/projects/nexus-phone.webp" width="32%" alt="Phone Link shows memory use and asks before starting a project’s backend."></a>
    <a href="./assets/projects/nexus-briefing.webp"><img src="./assets/projects/nexus-briefing.webp" width="32%" alt="An evening briefing shows tomorrow’s weather, an exam and a new email about an interview."></a>
    <a href="./assets/projects/nexus-files.webp"><img src="./assets/projects/nexus-files.webp" width="32%" alt="A report arrives on the PC and a CV is ready to save on the phone."></a>
  </p>
</details>

```text
3afak wejjed Sentinel AI
why is my computer slow?
range mes téléchargements
```

Across [five runs](https://github.com/walidchy/NEXUS/blob/main/PROGRESS.md#after-the-first-day-with-06-on-the-laptop-070) on two CPU cores without a GPU, Gemma 4 E2B completed **53–55 of 55 tasks**. I used those same tasks to find bugs. The [suite now has 61 tasks](https://github.com/walidchy/NEXUS/tree/main/backend/evals), including email and calendar tasks.

`Python` `FastAPI` `Tauri` `Rust` `React` `Three.js` `llama.cpp`

**[Install on Windows](https://github.com/walidchy/NEXUS#install)** · [Case study](https://walidchyboub.com/projects/nexus/) · [Code](https://github.com/walidchy/NEXUS)

## Selected projects

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://walidchyboub.com/projects/devbrain-ai/"><img src="./assets/projects/devbrain-ai.webp" width="100%" alt="DevBrain AI showing a repository as a map of its files"></a>
      <h3>DevBrain AI</h3>
      <p>See a Git repository as a map and ask a local model about it. Citations open the source lines, and an answer without one is marked unverified.</p>
      <p><code>Next.js</code> <code>Spring Boot</code> <code>PostgreSQL</code> <code>Ollama</code></p>
      <p><a href="https://walidchyboub.com/projects/devbrain-ai/">Case study</a> · <a href="https://github.com/walidchy/DevBrain-AI">Code</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://walidchyboub.com/projects/sentinel-ai/"><img src="./assets/projects/sentinel-ai.webp" width="100%" alt="Sentinel AI security overview with events, alerts and incidents"></a>
      <h3>Sentinel AI</h3>
      <p>A security console, plus an intrusion model tested offline on 82,332 network flows. It reached 91.35% F1, with false alarms on about 18 in 100 harmless flows.</p>
      <p><code>React</code> <code>FastAPI</code> <code>PostgreSQL</code> <code>scikit-learn</code></p>
      <p><a href="https://walidchyboub.com/projects/sentinel-ai/">Case study</a> · <a href="https://github.com/walidchy/Sentinel-AI">Code</a></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://walidchyboub.com/projects/genesis/"><img src="./assets/projects/genesis.webp" width="100%" alt="GENESIS, a 3D world where digital organisms live"></a>
      <h3>GENESIS</h3>
      <p>Digital organisms with genes and small neural networks hunt, reproduce and evolve in 3D. Nothing they do is scripted, and the same seed always gives the same run.</p>
      <p><code>Python</code> <code>NumPy</code> <code>FastAPI</code> <code>WebSockets</code></p>
      <p><a href="https://walidchyboub.com/projects/genesis/">Case study</a> · <a href="https://github.com/walidchy/GENESIS">Code</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://walidchyboub.com/projects/aman/"><img src="./assets/projects/aman.webp" width="100%" alt="AMAN, a scanner for suspicious messages, on a computer and a phone"></a>
      <h3>AMAN</h3>
      <p>Check a suspicious message, link, screenshot or QR code before you click. The checks run in your browser, so what you paste isn’t sent to a server.</p>
      <p><code>React</code> <code>TypeScript</code> <code>Tesseract.js</code> <code>jsQR</code></p>
      <p><a href="https://walidchyboub.com/demos/aman/"><strong>Try it</strong></a> · <a href="https://walidchyboub.com/projects/aman/">Case study</a> · <a href="https://github.com/walidchy/aman">Code</a></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://walidchyboub.com/projects/autosphere/"><img src="./assets/projects/autosphere.webp" width="100%" alt="AutoSphere, a marketplace to rent or buy a car"></a>
      <h3>AutoSphere</h3>
      <p>Car rental, sales and fleet work across several branches. If two people ask for the same car on the same dates, PostgreSQL itself refuses the second booking.</p>
      <p><code>React</code> <code>TypeScript</code> <code>Laravel</code> <code>PostgreSQL</code></p>
      <p><a href="https://walidchyboub.com/projects/autosphere/">Case study</a> · <a href="https://github.com/walidchy/AutoSphere">Code</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://walidchyboub.com/projects/lifeos/"><img src="./assets/projects/lifeos.webp" width="100%" alt="LifeOS dashboard with the day drawn over the Atlas mountains"></a>
      <h3>LifeOS</h3>
      <p>Classes, tasks, habits and money in one private workspace. It has 27 Playwright scenarios and 65 HTTP checks, and one makes sure private data stays out of the offline cache.</p>
      <p><code>React</code> <code>TypeScript</code> <code>Laravel</code> <code>PostgreSQL</code></p>
      <p><a href="https://walidchyboub.com/projects/lifeos/">Case study</a> · <a href="https://github.com/walidchy/lifeos">Code</a></p>
    </td>
  </tr>
</table>

### More to try in your browser

- **[Daleel](https://walidchyboub.com/demos/daleel/)** walks you through Moroccan paperwork in French or Darija.
- **[NotebookCW](https://walidchyboub.com/demos/notebookcw/)** answers from a sample set of PDFs and opens the sentence it used.
- **[MovieSports](https://movie-sports.vercel.app/)** puts films beside football, basketball and Formula 1.
- **[Books Library](https://books-libary-two.vercel.app/)** searches Open Library in English or Arabic.

All 13 projects are on the [portfolio](https://walidchyboub.com/#archive), where you can also fly between them on a star map.

## Tools I work with

- **Frontend and mobile:** TypeScript, React, Next.js, Angular, Vue, Flutter, Tailwind CSS, Three.js
- **Backend:** Laravel, Spring Boot, FastAPI, Node.js, Express, Flask
- **Data and AI:** PostgreSQL, MySQL, MongoDB, SQLAlchemy, scikit-learn, Ollama, llama.cpp
- **Testing and delivery:** Playwright, Docker, GitHub Actions, Jenkins, SonarQube, Figma
