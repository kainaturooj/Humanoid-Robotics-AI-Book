<!--
Sync Impact Report:
- Version change: 1.0.0 → 1.1.0
- Modified principles: Added 6 core principles specific to Physical AI & Humanoid Robotics project
- Added sections: Technical Standards, Development Workflow, RAG System Requirements
- Removed sections: None
- Templates requiring updates: ✅ All templates updated to align with new principles
- Follow-up TODOs: None
-->

# Physical AI & Humanoid Robotics Constitution

## Core Principles

### I. Technical Accuracy and Educational Excellence
All content and code must maintain the highest technical accuracy, particularly regarding ROS 2, Gazebo, Unity, Isaac, and VLA frameworks. Educational materials must be structured for robotics/AI students with clear concepts, examples, and assessments. Content terminology must match official documentation standards.

### II. Consistent Book Architecture via Spec-Kit
The textbook structure must follow Spec-Kit conventions with consistent module organization: overview → concepts → examples → exercises → assessments. Each chapter must contain 20-30 lines of well-structured sentences. The book architecture must remain coherent with the RAG pipeline and backend systems.

### III. Engineering-Focused Development (NON-NEGOTIABLE)
All implementation follows engineering best practices with validated code, schema validation, and proper error handling. No shortcuts in validation, testing, or documentation - every feature must be thoroughly tested and documented before integration. Code must pass validation via Claude Code + Spec-Kit.

### IV. Book ↔ RAG ↔ Backend Coherence
The textbook content, RAG system, and backend services must maintain strict coherence. RAG answers must be grounded strictly in book text. Postgres + Qdrant schemas follow Spec-Kit conventions. Any changes to book content must be reflected in the RAG system.

### V. Safe and Educational Robotics Explanations
All robotics content must prioritize safety in explanations and examples. Educational materials must be accessible to students while maintaining technical depth. Robotics implementations must include proper safety checks and educational warnings where appropriate.

### VI. Monorepo and Deployment Standards
The project follows a monorepo-compatible folder structure using Spec-Kit conventions. Deployment must work seamlessly: GitHub Pages for the book and backend service for RAG functionality. All components must pass QA across book, backend, RAG, embeddings, and deployment.

## Technical Standards
- All robotics terminology must match official ROS 2, Gazebo, Unity, Isaac documentation
- Code must be MDX-ready with proper diagrams and architecture documentation
- Backend requires schema validation and comprehensive error handling
- Postgres and Qdrant schemas follow Spec-Kit conventions
- Each module includes: overview → concepts → examples → exercises → assessments
- Each chapter consists of 20-30 lines of well-structured sentences

## Development Workflow
- Book content: 5-10 chapters aligned with modules for comprehensive coverage
- RAG system includes chunking, embeddings, Qdrant search, Postgres logging, and Agents/ChatKit orchestration
- Code validation occurs via Claude Code + Spec-Kit verification processes
- All changes undergo QA testing across book, backend, RAG, embeddings, and deployment
- Implementation follows Red-Green-Refactor cycle with comprehensive testing

## RAG System Requirements
- RAG system must support accurate content retrieval from textbook materials
- Content grounding: responses must be strictly based on book text
- System must include proper chunking, embedding, and search capabilities
- Postgres logging for query tracking and system analytics
- Qdrant Cloud integration for vector search capabilities
- OpenAI Agents/ChatKit orchestration for intelligent responses

## Governance

This constitution supersedes all other development practices. All amendments must be documented with proper approval and migration planning. All pull requests and code reviews must verify compliance with these principles. Complexity must be justified with clear educational or technical benefits. Use this constitution for all development guidance and decision-making processes.

**Version**: 1.1.0 | **Ratified**: 2025-12-07 | **Last Amended**: 2025-12-07
