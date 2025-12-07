from qdrant_client import QdrantClient
from ..models.settings import settings
from typing import Optional


class QdrantService:
    def __init__(self):
        self.client = QdrantClient(
            url=settings.qdrant_url,
            api_key=settings.qdrant_api_key,
            prefer_grpc=True
        )
        self.collection_name = "document_chunks"

    def create_collection(self):
        """Create the document chunks collection if it doesn't exist"""
        from qdrant_client.http import models

        # Check if collection exists
        try:
            self.client.get_collection(self.collection_name)
        except:
            # Create collection with vector configuration
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=models.VectorParams(
                    size=1536,  # For text-embedding-ada-002
                    distance=models.Distance.COSINE
                )
            )

    def add_document_chunks(self, chunks: list):
        """Add document chunks to the collection"""
        from qdrant_client.http import models

        points = []
        for chunk in chunks:
            points.append(
                models.PointStruct(
                    id=chunk["id"],
                    vector=chunk["embedding"],
                    payload={
                        "document_id": chunk["document_id"],
                        "content": chunk["content"],
                        "metadata": chunk["metadata"]
                    }
                )
            )

        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )

    def search_similar(self, query_vector: list, limit: int = 5):
        """Search for similar document chunks"""
        results = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_vector,
            limit=limit
        )
        return results


# Create a singleton instance
qdrant_service = QdrantService()