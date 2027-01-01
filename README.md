<img width="100%" src="hero.svg" alt="Antariksha Mandal. I build AI agents, then make them prove it." />

<p align="center">
<a href="https://www.linkedin.com/in/antariksha-mandal"><img height="38" src="btn-linkedin.svg" alt="LinkedIn" /></a>
<a href="mailto:antariksha980@gmail.com"><img height="38" src="btn-email.svg" alt="Email me" /></a>
<a href="https://postcare-ai.onrender.com"><img height="38" src="btn-demo.svg" alt="Try PostCare live" /></a>
</p>

I got into AI watching Ultron come to life on screen. The part that stayed with me was the engineering: someone built a mind, and nobody checked its work.

So I build the checking too. **I'm looking for my first AI engineering internship.**

## How I make an agent prove it

<img width="100%" src="verifier.svg" alt="Illustrative example: the source says 90 days. A draft saying 90 is proved, a draft saying 60 is quarantined." />

The model writes the draft. Plain code decides whether to trust it. This is the idea inside Dishari, shown on a made-up sentence.

## What I've built

<a href="https://github.com/antariksha-agi/dishari-engine"><img width="100%" src="dishari.svg" alt="Dishari: 994 synthetic loans, 19 of 19 planted breaches caught" /></a>

**[Dishari](https://github.com/antariksha-agi/dishari-engine)** reads an RBI circular once and turns it into a rule, with a source quote behind every condition. Plain code then checks the AI's draft against the original sentence, and two different officers must sign off. On 994 synthetic loans it caught all 19 planted breaches with no false flags. I led the team, ANTRION.

`FastAPI` `React` `SQLite` `Groq`

<a href="https://github.com/antariksha-agi/PostCare-ai"><img width="100%" src="postcare.svg" alt="PostCare AI: reads the trend, not one bad day" /></a>

**[PostCare AI](https://github.com/antariksha-agi/PostCare-ai)** follows heart-failure patients after they leave hospital. One agent reads the trend, one compares it with a care guide, and one sets the risk level. If the model's answer is unclear, it says "not sure" and tells the patient to call. It's a learning project, not a medical device.

`LangGraph` `FastAPI` `ChromaDB` `Groq`

### How I improved its State Analyst

<img width="100%" src="benchmark.svg" alt="State Analyst benchmark: 5 of 7 checks with the first prompt, 7 of 7 after adding heart failure weight rules" />

The State Analyst is the first agent. It decides whether a patient is improving, stable or declining, so if it's wrong, the agents after it start from a wrong summary.

1. **Set the answers first.** I used three made-up patients and wrote [seven checks](https://github.com/antariksha-agi/PostCare-ai/blob/499bde81fc2ce04423195bd0065b5175ca5ebadb/test_agent1.py): the right status, plus the facts the summary must mention.
2. **Test it alone.** The first prompt passed 5 of 7.
3. **Fix the cause.** It asked for a trend but never said what matters in heart failure. I added the weight rules, and [it passed 7 of 7](https://github.com/antariksha-agi/PostCare-ai/commit/499bde81fc2ce04423195bd0065b5175ca5ebadb).
4. **Make the test harder.** I added a patient who gains 0.5 kg a day and never crosses either limit. I also made the agent end with a status line, because searching for "declining" also matches "not declining".

It's still a small benchmark. Next: more patients the prompt has never seen, and repeated runs.

<a href="https://github.com/antariksha-agi/MSME-Notice-Drafter-Agent"><img width="100%" src="din45.svg" alt="Din 45: after day 45, interest at 3x the bank rate" /></a>

**[Din 45](https://github.com/antariksha-agi/MSME-Notice-Drafter-Agent)** helps small Indian suppliers who get paid late. It checks whether the MSMED Act covers them, works out the interest owed, and drafts the notice for a person to review.

`LangChain` `FastAPI` `Pydantic` `LangSmith`

## Where I'm heading

An open-source coding agent whose patches come with evidence that they work. I'm building up to it in stages, starting with measuring the agents I already have.

## Milestones

<img width="100%" src="milestones.svg" alt="National finalist, GIFT FutureLab Grand Challenge 2026-27, selected from 200+ teams. Top 8% in India, Google AI Startup Buildathon 2026." />

I led Team ANTRION in both, and presented Dishari at the GIFT City finale.

## Toolbox

<img width="100%" src="toolbox.svg" alt="Agents: LangGraph, LangChain, MCP, RAG, ChromaDB. Evaluation: LangSmith, Ragas. Backend: Python, FastAPI, Pydantic, PostgreSQL, SQLAlchemy. Shipping: Docker, Git, Render, Railway." />

<sub>Every picture here is drawn by <a href="make_art.py">make_art.py</a>.</sub>
