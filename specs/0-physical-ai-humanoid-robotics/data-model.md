# Data Model: Physical AI & Humanoid Robotics

## Book Content Entities

### Chapter
- **id**: UUID (primary key)
- **module_id**: UUID (foreign key to Module)
- **title**: String (max 200, required)
- **slug**: String (URL-friendly, unique per module, required)
- **content**: Text (MDX format, required)
- **order**: Integer (determines position in module, required)
- **overview**: Text (brief description of chapter content)
- **concepts**: JSON (key concepts covered in the chapter)
- **examples**: JSON (code examples in the chapter)
- **exercises**: JSON (practice exercises for the chapter)
- **assessments**: JSON (quizzes/evaluations for the chapter)
- **created_at**: DateTime (timestamp)
- **updated_at**: DateTime (timestamp)

### Module
- **id**: UUID (primary key)
- **title**: String (max 200, required)
- **slug**: String (URL-friendly, unique, required)
- **description**: Text (overview of module content)
- **order**: Integer (determines position in book, required)
- **status**: Enum ['draft', 'in_review', 'published'] (default: 'draft')
- **created_at**: DateTime (timestamp)
- **updated_at**: DateTime (timestamp)

## RAG System Entities

### DocumentChunk
- **id**: UUID (primary key)
- **document_id**: String (identifier for source document)
- **content**: Text (chunked content, max 1000 chars)
- **embedding**: Vector (1536 dimensions for text-embedding-ada-002)
- **metadata**: JSON (source file, page number, chapter info)
- **hash**: String (SHA256 hash for deduplication)
- **created_at**: DateTime (timestamp)

### QueryLog
- **id**: UUID (primary key)
- **session_id**: UUID (identifies conversation session)
- **query_text**: Text (original user query)
- **retrieved_chunks**: JSON (IDs of retrieved document chunks)
- **response_text**: Text (AI-generated response)
- **grounded_confidence**: Float (0.0-1.0, how well response is grounded in book)
- **user_feedback**: Enum ['positive', 'negative', null] (user rating of response)
- **created_at**: DateTime (timestamp)

### ConversationSession
- **id**: UUID (primary key)
- **user_id**: UUID (nullable, for registered users)
- **title**: String (auto-generated from first query)
- **active**: Boolean (whether session is currently active)
- **created_at**: DateTime (timestamp)
- **updated_at**: DateTime (timestamp)

## Backend API Entities

### APIKey
- **id**: UUID (primary key)
- **key_hash**: String (hashed API key, required)
- **name**: String (description of key purpose)
- **active**: Boolean (whether key is active)
- **created_at**: DateTime (timestamp)

### SystemHealth
- **id**: UUID (primary key)
- **service_name**: String (name of monitored service)
- **status**: Enum ['healthy', 'degraded', 'unhealthy']
- **message**: Text (optional status details)
- **checked_at**: DateTime (timestamp)

## Validation Rules

### Chapter
- Title must be 5-200 characters
- Content must be valid MDX
- Order must be unique within module
- All required fields must be present

### Module
- Title must be 5-200 characters
- Slug must be unique across all modules
- Order must be unique across all modules
- Status must be one of allowed values

### DocumentChunk
- Content must be 50-1000 characters
- Embedding must have 1536 dimensions
- Hash must be unique (no duplicate chunks)
- Metadata must include source document reference

### QueryLog
- Query text must be 5-1000 characters
- Response text must be present
- Grounded confidence must be between 0.0 and 1.0
- Created_at must be current timestamp

## Relationships

- Module (1) → Chapter (Many): A module contains multiple chapters
- DocumentChunk (Many) → QueryLog (Many): A query log references multiple chunks
- ConversationSession (1) → QueryLog (Many): A session contains multiple queries