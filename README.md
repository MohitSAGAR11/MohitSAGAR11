<!--
  PROFILE README — MohitSAGAR11/MohitSAGAR11

  Every card is an SVG in cards/, rendered by .github/scripts/render_cards.py in the style of
  mohitsagar11.github.io and refreshed daily by .github/workflows/contribution-scan.yml.
  The words live in .github/scripts/cards_content.py; the alt texts here repeat them.
  Bump ?v= when a card changes by hand: browsers and GitHub's image proxy cache these URLs.
-->

<p align="center">
  <a href="https://mohitsagar11.github.io/"><img width="100%" alt="Mohit Sagar, Backend &amp; AI Engineer. Backends that hold up. AI that checks itself. Open to backend &amp; AI internships. Beside it, a consistent-hash ring of three cache nodes: when one goes down, only its keys move." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/hero.svg?v=3"></a>
</p>
<p align="center">
  <a href="https://mohitsagar11.github.io/"><img width="32.5%" alt="Portfolio: mohitsagar11.github.io" src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/link-site.svg?v=3"></a>
  <a href="https://www.linkedin.com/in/mohitsagar11/"><img width="32.5%" alt="LinkedIn: in/mohitsagar11" src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/link-linkedin.svg?v=3"></a>
  <a href="mailto:mohitsagar378@gmail.com"><img width="32.5%" alt="Email: mohitsagar378@gmail.com" src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/link-email.svg?v=3"></a>
</p>
<p align="center">
  <img width="100%" alt="Contributions per month over the last year, with current streak, active days and busiest day" src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/monthly.svg?v=3">
</p>
<p align="center">
  <img width="100%" alt="Contribution graph for the last year, in amber" src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/graph.svg?v=3">
</p>

<br>

## Build Spotlight

<p align="center">
  <a href="https://github.com/MohitSAGAR11/Notebook-LM"><img width="100%" alt="Notebook LM. Ask a document questions and check every answer. Each reply lists the passages it used, and each passage opens in full. Built with Node.js, Express, Pinecone, MiniLM, OpenRouter, React. Architecture: Upload, PDF text extracted page by page; Chunk and embed, MiniLM runs locally, 384 dimensions; Pinecone, one namespace per document; Search three ways, the question plus two rephrasings; Rerank, one model call scores every candidate; Answer, temperature 0.1, only from those passages." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/repo-notebook-lm.svg?v=3"></a><br>
  <sub><a href="https://rag-notebook-lm.netlify.app/">Live demo ↗</a> &nbsp;·&nbsp; <a href="https://mohitsagar11.github.io/#notebooklm">Watch it work ↗</a></sub>
</p>

<p align="center">
  <a href="https://github.com/MohitSAGAR11/PRism"><img width="100%" alt="PRism. An AI code reviewer that argues with itself. One model proposes defects, a second tries to refute each one, and only the survivors are posted. Pull request code is never executed. Built with TypeScript, GitHub App, Hono, MongoDB, Zod, Vitest. Architecture: Trigger, GitHub App, GitHub Action or CLI; Diff, read as untrusted text, never run; Model one, proposes defects, each with a failing input; Model two, tries to refute every one; Filters, severity, confidence, already posted; Comment, inline on the line, or in the summary." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/repo-prism.svg?v=3"></a><br>
  <sub><a href="https://prism-demo-0cud.onrender.com">Live demo ↗</a> &nbsp;·&nbsp; <a href="https://mohitsagar11.github.io/#prism">Watch it work ↗</a></sub>
</p>

<p align="center">
  <a href="https://github.com/MohitSAGAR11/Recruitor-AI"><img width="100%" alt="RecruitAI. Screens a pile of CVs against one job. It scores and ranks every candidate with reasons, questions its own shortlist, then writes the interview. Built with Node.js, Express, PostgreSQL, Server-Sent Events, JWT, React. Architecture: Job and CVs, pasted text, PDF or DOCX; Parse, fast models turn them into profiles; Score, eight at a time, streamed with SSE; Check the shortlist, a separate pass over the ranking; Model gateway, Groq, Cerebras, Gemini, OpenRouter: next one if one fails; PostgreSQL, saved sessions behind JWT login." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/repo-recruitai.svg?v=3"></a><br>
  <sub><a href="https://frontend-rho-teal-32.vercel.app/">Live demo ↗</a> &nbsp;·&nbsp; <a href="https://mohitsagar11.github.io/#recruitai">Watch it work ↗</a></sub>
</p>

<p align="center">
  <a href="https://github.com/MohitSAGAR11/typeahead-system"><img width="100%" alt="Search Typeahead. Suggestions on every keystroke from a distributed cache, with writes queued and batched. It is the system losing a node at the top of this page. Built with TypeScript, Redis, Kafka, PostgreSQL, Nginx, Docker. Architecture: Nginx, sends reads and writes to separate services; Hash ring, 450 points pick the cache node; Redis, returns a hit, kept for five minutes; PostgreSQL, answers a miss and refills the cache; Kafka, queues every search; Batch writer, one upsert per 100 queries or 10 seconds." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/repo-typeahead.svg?v=3"></a><br>
  <sub><a href="https://mohitsagar11.github.io/#typeahead">Watch it work ↗</a></sub>
</p>

<br>

## Built from scratch

<p align="center">
  <a href="https://github.com/MohitSAGAR11/http11-calculator"><img width="49%" alt="HTTP/1.1 server: from raw TCP, without net/http. Go." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/build-http.svg?v=3"></a>
  <a href="https://github.com/MohitSAGAR11/Hierarchical-Navigable-Small-World-HSNW-"><img width="49%" alt="HNSW vector search: worked out from first principles. Python." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/build-hnsw.svg?v=3"></a>
</p>
<p align="center">
  <a href="https://github.com/MohitSAGAR11/Distributed_Cache"><img width="49%" alt="Distributed cache: thread-safe, with pluggable parts. Java." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/build-cache.svg?v=3"></a>
  <a href="https://github.com/MohitSAGAR11/Rate_Limiter"><img width="49%" alt="Rate limiter: a proxy with swappable algorithms. Java." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/build-limiter.svg?v=3"></a>
</p>

<br>

<p align="center">
  <a href="https://mohitsagar11.github.io/#skills"><img width="100%" alt="Skills, and where each was used. Backend: Node.js (RecruitAI, PRism); Express (Notebook LM, RecruitAI); PostgreSQL (RecruitAI, Typeahead); Redis (Typeahead); Kafka (Typeahead); MongoDB (PRism); Server-Sent Events (RecruitAI). AI: RAG (Notebook LM); Embeddings (Notebook LM); Pinecone (Notebook LM); Model cross-checks (PRism); Structured output (PRism); Model fallback (RecruitAI); Tool-calling agents (CodeFang). Infrastructure: Docker (Typeahead, PRism); Nginx (Typeahead); GitHub Actions (PRism); Vitest (PRism); Firebase (Xperience Gaming). Languages: TypeScript (PRism, Typeahead); JavaScript (Notebook LM, RecruitAI); SQL (Typeahead); Python (HNSW); Go (HTTP server); Java (Rate limiter)." src="https://raw.githubusercontent.com/MohitSAGAR11/MohitSAGAR11/main/cards/skills.svg?v=3"></a>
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
