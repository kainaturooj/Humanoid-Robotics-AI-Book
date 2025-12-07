# Quickstart Guide: Physical AI & Humanoid Robotics

## Overview
This guide will help you get started with the Physical AI & Humanoid Robotics textbook project, including both the documentation site and backend services.

## Prerequisites
- Node.js 18+ (for Docusaurus book)
- Python 3.11+ (for backend services)
- Docker (for local development)
- Git
- An OpenAI API key
- Qdrant Cloud account
- Neon Postgres account

## Setting Up the Book (Docusaurus)

1. **Install dependencies**:
   ```bash
   cd book
   npm install
   ```

2. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env with your API endpoints and keys
   ```

3. **Run the development server**:
   ```bash
   npm start
   ```
   This will start the Docusaurus development server at http://localhost:3000

4. **Build for production**:
   ```bash
   npm run build
   ```

## Setting Up the Backend

1. **Install Python dependencies**:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env with your database URLs, API keys, etc.
   ```

3. **Run database migrations**:
   ```bash
   alembic upgrade head
   ```

4. **Start the backend server**:
   ```bash
   uvicorn src.main:app --reload --port 8000
   ```
   The backend will be available at http://localhost:8000

5. **Run tests**:
   ```bash
   pytest
   ```

## Setting Up the RAG Pipeline

1. **Install data processing dependencies**:
   ```bash
   cd data
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Process textbook content**:
   ```bash
   python -m chunking.process_book_content --input-path ../book/docs --output-path ./processed
   python -m embeddings.generate_embeddings --input-path ./processed --vector-db qdrant
   ```

## Development Workflow

1. **Content Creation**:
   - Add new chapters to `book/docs/module-X/`
   - Use MDX format with proper frontmatter
   - Follow the standard structure: overview → concepts → examples → exercises → assessments

2. **API Development**:
   - Define new endpoints in `backend/src/api/`
   - Add Pydantic models in `backend/src/models/`
   - Write tests in `backend/tests/`

3. **Testing**:
   - Unit tests: `pytest tests/unit/`
   - Integration tests: `pytest tests/integration/`
   - RAG validation: `python -m tests.rag_validation`

## Deployment

### Book (GitHub Pages)
1. Push changes to the `main` branch
2. GitHub Actions will automatically build and deploy to GitHub Pages

### Backend
1. Build Docker image: `docker build -t physical-ai-backend .`
2. Push to container registry
3. Deploy to your preferred platform (AWS, GCP, Azure, etc.)

## Troubleshooting

- **Frontend build fails**: Ensure Node.js version is 18+
- **Backend can't connect to database**: Check environment variables and network connectivity
- **RAG queries return no results**: Verify embeddings were generated and loaded into Qdrant
- **API rate limits**: Check your OpenAI API quota and billing

## Next Steps

1. Review the architecture plan in `specs/0-physical-ai-humanoid-robotics/plan.md`
2. Check the data models in `specs/0-physical-ai-humanoid-robotics/data-model.md`
3. Explore the API contracts in `specs/0-physical-ai-humanoid-robotics/contracts/`
4. Review the detailed research in `specs/0-physical-ai-humanoid-robotics/research.md`