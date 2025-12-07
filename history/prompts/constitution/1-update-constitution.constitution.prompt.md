---
id: 1
title: Update Constitution
stage: constitution
date: 2025-12-07
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: Claude Code
command: /sp.constitution
labels: [constitution,documentation,setup]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```text
Project:
Create a Docusaurus-based textbook "Physical AI & Humanoid Robotics" using Spec-Kit Plus and Claude Code, deploy to GitHub Pages, and integrate a RAG chatbot powered by OpenAI Agents/ChatKit, FastAPI, Neon Postgres, and Qdrant Cloud.

Core Principles:
- High technical accuracy (ROS 2, Gazebo, Unity, Isaac, VLA).
- Clear, structured writing for robotics/AI students.
- Consistent book architecture via Spec-Kit.
- Book ↔ RAG pipeline ↔ backend coherence.
- Educational, safe robotics explanations.

Key Standards:
- Engineering-focused writing and validated code.
- Robotics terminology must match official docs.
- MDX-ready diagrams/architecture.
- RAG answers must be grounded strictly in book text.
- Backend requires schema validation and error handling.
- Postgres + Qdrant schemas follow Spec-Kit conventions.
- Deployment: GitHub Pages (book) + backend service of choice.

Constraints:
- Book: 5-10 chapters aligned with modules.
- Each module must include: overview → concepts → examples → exercises → assessments.
- Each chapter consist of : 20 to 30 lines of sentence.
- RAG system must support:

- RAG system includes chunking, embeddings, Qdrant search, Postgres logging, Agents/ChatKit orchestration.
- Monorepo-compatible folder structure (Spec-Kit).

Success Criteria:
- Book deployed on GitHub Pages.
- Fully working RAG chatbot embedded in the site.
- Accurate ROS 2, Gazebo, Unity, Isaac content.
- Capstone: full Autonomous Humanoid workflow.
- Code validated via Claude Code + Spec-Kit.
- System passes QA across book, backend, RAG, embeddings, and deployment.
```

## Response snapshot

Updated the constitution file to reflect the core principles and requirements for the Physical AI & Humanoid Robotics textbook project. The new constitution includes six core principles focusing on technical accuracy, consistent book architecture, engineering-focused development, coherence between book/RAG/backend, safe educational explanations, and monorepo/deployment standards. Additional sections cover technical standards, development workflow, and RAG system requirements.

## Outcome

- ✅ Impact: Created project constitution with specific principles for the Physical AI & Humanoid Robotics textbook
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md with project-specific principles
- 🔁 Next prompts: Proceed with creating the textbook structure and RAG system
- 🧠 Reflection: The constitution now properly reflects the project's unique requirements for robotics education and technical accuracy

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): not applicable
- Prompt variant (if applicable): not applicable
- Next experiment (smallest change to try): Begin implementing the textbook structure based on the established constitution