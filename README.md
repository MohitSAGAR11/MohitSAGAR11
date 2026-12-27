<!--
  PROFILE README — MohitSAGAR11/MohitSAGAR11

  Every card is an SVG in cards/, rendered by .github/scripts/render_cards.py in the style of
  mohitsagar11.github.io and refreshed daily by .github/workflows/contribution-scan.yml.
  The words live in .github/scripts/cards_content.py; the alt texts here repeat them.
  Bump ?v= when a card changes by hand: browsers and GitHub's image proxy cache these URLs.
-->

<p align="center">
  <a href="https://mohitsagar11.github.io/"><img width="100%" alt="Mohit Sagar, Backend &amp; AI Engineer. Backends that hold up. AI that checks itself. Open to backend &amp; AI internships. Beside it, a consistent-hash ring of three cache nodes: when one goes down, only its keys move." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/hero.svg?v=4"></a>
</p>
<p align="center">
  <a href="https://mohitsagar11.github.io/"><img width="32.5%" alt="Portfolio: mohitsagar11.github.io" src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/link-site.svg?v=4"></a>
  <a href="https://www.linkedin.com/in/mohitsagar11/"><img width="32.5%" alt="LinkedIn: in/mohitsagar11" src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/link-linkedin.svg?v=4"></a>
  <a href="mailto:mohitsagar378@gmail.com"><img width="32.5%" alt="Email: mohitsagar378@gmail.com" src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/link-email.svg?v=4"></a>
</p>
<p align="center">
  <img width="100%" alt="Contributions per month over the last year, with current streak, active days and busiest day" src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/monthly.svg?v=4">
</p>
<p align="center">
  <img width="100%" alt="Contribution graph for the last year, in amber" src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/graph.svg?v=4">
</p>

<br>

## Build Spotlight

<p align="center">
  <a href="https://github.com/MohitSAGAR11/Notebook-LM"><img width="100%" alt="Notebook LM. Ask a 600-page book or your company's files, and get answers with their sources. Files up to 2 GB are read in your browser, without an account. At work it only uses what the asker may open: HR gets the salary bands, the intern gets no answer. Built with Node.js, Express, PostgreSQL, pgvector, Transformers.js, React. Architecture: Sources, Google Drive, Slack threads, or your own file up to 2 GB; Passages, read, cut and embedded in your browser; synced files on the server; PostgreSQL, text, vectors and who may open each file; 4 round trips a question, down from 10; Search, by meaning and by words, inside your permissions; Rerank, a small local model, off on the free server; Answer, one model call, with the source of every claim." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/repo-notebook-lm.svg?v=7"></a><br>
  <sub><a href="https://rag-notebook-lm.netlify.app/">Live demo ↗</a> &nbsp;·&nbsp; <a href="https://mohitsagar11.github.io/#notebooklm">Watch it work ↗</a></sub>
</p>

<p align="center">
  <a href="https://github.com/MohitSAGAR11/PRism"><img width="100%" alt="PRism. An AI code reviewer that argues with itself. One model proposes defects, a second tries to refute each one, and only the survivors are posted. A later push by the team reviews only what changed. Pull request code is never executed. Built with TypeScript, GitHub App, Hono, MongoDB, Zod, Vitest. Architecture: Trigger, GitHub App, GitHub Action or CLI; Diff, untrusted text, never run; skips reviewed files; Model one, proposes defects, each with a failing input; Model two, tries to refute every one; Filters, severity, confidence, already posted; Comment, inline on the line, or in the summary." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/repo-prism.svg?v=5"></a><br>
  <sub><a href="https://prism-demo-0cud.onrender.com">Live demo ↗</a> &nbsp;·&nbsp; <a href="https://mohitsagar11.github.io/#prism">Watch it work ↗</a></sub>
</p>

<p align="center">
  <a href="https://github.com/MohitSAGAR11/Recruitor-AI"><img width="100%" alt="RecruitAI. Screens a pile of CVs against one job. It scores and ranks every candidate with reasons, questions its own shortlist, then writes the interview. Built with Node.js, Express, PostgreSQL, Server-Sent Events, JWT, React. Architecture: Job and CVs, pasted text, PDF or DOCX; Parse, fast models turn them into profiles; Score, eight at a time, streamed with SSE; Check the shortlist, a separate pass over the ranking; Model gateway, Groq, Cerebras, Gemini, OpenRouter: next one if one fails; PostgreSQL, saved sessions behind JWT login." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/repo-recruitai.svg?v=4"></a><br>
  <sub><a href="https://frontend-rho-teal-32.vercel.app/">Live demo ↗</a> &nbsp;·&nbsp; <a href="https://mohitsagar11.github.io/#recruitai">Watch it work ↗</a></sub>
</p>

<p align="center">
  <a href="https://github.com/MohitSAGAR11/typeahead-system"><img width="100%" alt="Search Typeahead. Suggestions as you type from a distributed cache, with searches queued and saved in batches. Its new 3D page follows one key through the whole system. It is the system losing a node at the top of this page. Built with TypeScript, Redis, Kafka, PostgreSQL, Nginx, Docker, Three.js. Architecture: Nginx, sends reads and writes to separate services; Hash ring, 450 points pick the cache node; Redis, returns a hit, kept for five minutes; PostgreSQL, answers a miss and refills the cache; Kafka, keeps every search until it is saved; Batch writer, 8.6x faster than one insert per search." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/repo-typeahead.svg?v=6"></a><br>
  <sub><a href="https://mohitsagar11.github.io/#typeahead">Watch it work ↗</a></sub>
</p>

<br>

## Built from scratch

<p align="center">
  <a href="https://github.com/MohitSAGAR11/http11-calculator"><img width="49%" alt="HTTP/1.1 server: from raw TCP, without net/http. Go." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/build-http.svg?v=4"></a>
  <a href="https://github.com/MohitSAGAR11/Hierarchical-Navigable-Small-World-HSNW-"><img width="49%" alt="HNSW: from first principles, index built 62x faster. Python." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/build-hnsw.svg?v=5"></a>
</p>
<p align="center">
  <a href="https://github.com/MohitSAGAR11/Distributed_Cache"><img width="49%" alt="Distributed cache: thread-safe, 20x faster hits than version one. Java." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/build-cache.svg?v=5"></a>
  <a href="https://github.com/MohitSAGAR11/Rate_Limiter"><img width="49%" alt="Rate limiter: swappable algorithms, safe in parallel. Java." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/build-limiter.svg?v=5"></a>
</p>

<br>

<p align="center">
  <a href="https://mohitsagar11.github.io/#skills"><img width="100%" alt="Skills, and where each was used. Backend: Node.js (RecruitAI, PRism); Express (Notebook LM, RecruitAI); PostgreSQL (Notebook LM, RecruitAI, Typeahead); Redis (Typeahead); Kafka (Typeahead); MongoDB (PRism); Server-Sent Events (RecruitAI). AI: RAG (Notebook LM); Embeddings (Notebook LM); pgvector (Notebook LM); Model cross-checks (PRism); Structured output (PRism); Model fallback (Notebook LM, RecruitAI); Tool-calling agents (CodeFang). Infrastructure: Docker (Typeahead, PRism); Nginx (Typeahead); GitHub Actions (PRism); Vitest (PRism); Firebase (Xperience Gaming). Languages: TypeScript (PRism, Typeahead); JavaScript (Notebook LM, RecruitAI); SQL (Typeahead); Python (HNSW); Go (HTTP server); Java (Rate limiter)." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/skills.svg?v=5"></a>
</p>

<br>

<div align="center">

  <!-- Looping terminal sign-off, the header's bookend. Generated by .github/scripts/footer-svg.js -->
  <picture>
    <source media="(prefers-color-scheme: dark)"  srcset="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/assets/footer-dark.svg?v=amber">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/assets/footer-light.svg?v=amber">
    <img width="900" alt="$ git commit -m &quot;build things that matter&quot; · $ git push · ✓ shipped — code that scales" src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/assets/footer-dark.svg?v=amber">
  </picture>

</div>
