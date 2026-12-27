"""What the profile cards say. Copied from the portfolio: src/content/{site,projects,skills}.ts
in MohitSAGAR11.github.io. Change the words there first, then here.
Link targets are in README.md."""

from __future__ import annotations

from dataclasses import dataclass

from cards_kit import AMBER, BONE, DIM

NAME = "Mohit Sagar"
ROLE = "Backend & AI Engineer"
STATUS = "Open to backend & AI internships"
HEADLINE = (("Backends", BONE), ("that hold up.", BONE), ("AI that", DIM), ("checks itself.", AMBER))


@dataclass(frozen=True)
class Link:
    slug: str
    kind: str
    title: str
    value: str


LINKS = (
    Link("site", "Website", "Portfolio", "mohitsagar11.github.io"),
    Link("linkedin", "Network", "LinkedIn", "in/mohitsagar11"),
    Link("email", "Mail", "Email", "mohitsagar378@gmail.com"),
)


@dataclass(frozen=True)
class Project:
    slug: str
    title: str
    kicker: str
    summary: str
    tags: tuple[str, ...]
    stages: tuple[tuple[str, str], ...]   # (name, note), in the order work moves through them


PROJECTS = (
    Project(
        "notebook-lm", "Notebook LM", "Company search that respects permissions",
        "Ask a 600-page book or your company's files, and get answers with their sources. "
        "Files up to 2 GB are read in your browser, without an account. "
        "At work it only uses what the asker may open: HR gets the salary bands, the intern gets no answer.",
        ("Node.js", "Express", "PostgreSQL", "pgvector", "Transformers.js", "React"),
        (("Sources", "Google Drive, Slack threads, or your own file up to 2 GB"),
         ("Passages", "read, cut and embedded in your browser; synced files on the server"),
         ("PostgreSQL", "text, vectors and who may open each file; 4 round trips a question, down from 10"),
         ("Search", "by meaning and by words, inside your permissions"),
         ("Rerank", "a small local model, off on the free server"),
         ("Answer", "one model call, with the source of every claim")),
    ),
    Project(
        "prism", "PRism", "Code review that argues with itself",
        "An AI code reviewer that argues with itself. One model proposes defects, a second tries to "
        "refute each one, and only the survivors are posted. A later push by the team reviews only what changed. "
        "Pull request code is never executed.",
        ("TypeScript", "GitHub App", "Hono", "MongoDB", "Zod", "Vitest"),
        (("Trigger", "GitHub App, GitHub Action or CLI"),
         ("Diff", "untrusted text, never run; skips reviewed files"),
         ("Model one", "proposes defects, each with a failing input"),
         ("Model two", "tries to refute every one"),
         ("Filters", "severity, confidence, already posted"),
         ("Comment", "inline on the line, or in the summary")),
    ),
    Project(
        "recruitai", "RecruitAI", "CV screening with reasons",
        "Screens a pile of CVs against one job. It scores and ranks every candidate with reasons, "
        "questions its own shortlist, then writes the interview.",
        ("Node.js", "Express", "PostgreSQL", "Server-Sent Events", "JWT", "React"),
        (("Job and CVs", "pasted text, PDF or DOCX"),
         ("Parse", "fast models turn them into profiles"),
         ("Score", "eight at a time, streamed with SSE"),
         ("Check the shortlist", "a separate pass over the ranking"),
         ("Model gateway", "Groq, Cerebras, Gemini, OpenRouter: next one if one fails"),
         ("PostgreSQL", "saved sessions behind JWT login")),
    ),
    Project(
        "typeahead", "Search Typeahead", "Distributed cache",
        "Suggestions as you type from a distributed cache, with searches queued and saved in batches. Its new 3D page "
        "follows one key through the whole system. It is the system losing a node at the top of this page.",
        ("TypeScript", "Redis", "Kafka", "PostgreSQL", "Nginx", "Docker", "Three.js"),
        (("Nginx", "sends reads and writes to separate services"),
         ("Hash ring", "450 points pick the cache node"),
         ("Redis", "returns a hit, kept for five minutes"),
         ("PostgreSQL", "answers a miss and refills the cache"),
         ("Kafka", "keeps every search until it is saved"),
         ("Batch writer", "8.6x faster than one insert per search")),
    ),
)


@dataclass(frozen=True)
class Build:
    slug: str
    title: str
    note: str
    language: str


BUILDS = (
    Build("http", "HTTP/1.1 server", "from raw TCP, without net/http", "Go"),
    Build("hnsw", "HNSW", "from first principles, index built 62x faster", "Python"),
    Build("cache", "Distributed cache", "thread-safe, 20x faster hits than version one", "Java"),
    Build("limiter", "Rate limiter", "swappable algorithms, safe in parallel", "Java"),
)

# Group → (skill, where it was used).
SKILLS = (
    ("Backend", (
        ("Node.js", "RecruitAI, PRism"), ("Express", "Notebook LM, RecruitAI"),
        ("PostgreSQL", "Notebook LM, RecruitAI, Typeahead"), ("Redis", "Typeahead"), ("Kafka", "Typeahead"),
        ("MongoDB", "PRism"), ("Server-Sent Events", "RecruitAI"))),
    ("AI", (
        ("RAG", "Notebook LM"), ("Embeddings", "Notebook LM"), ("pgvector", "Notebook LM"),
        ("Model cross-checks", "PRism"), ("Structured output", "PRism"),
        ("Model fallback", "Notebook LM, RecruitAI"), ("Tool-calling agents", "CodeFang"))),
    ("Infrastructure", (
        ("Docker", "Typeahead, PRism"), ("Nginx", "Typeahead"), ("GitHub Actions", "PRism"),
        ("Vitest", "PRism"), ("Firebase", "Xperience Gaming"))),
    ("Languages", (
        ("TypeScript", "PRism, Typeahead"), ("JavaScript", "Notebook LM, RecruitAI"),
        ("SQL", "Typeahead"), ("Python", "HNSW"), ("Go", "HTTP server"), ("Java", "Rate limiter"))),
)
