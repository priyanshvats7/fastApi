# System Architecture Design Document

## AI-Assisted Decisions
The architecture of this Store Intelligence API was conceptualized to be modular, scalable, and highly performant for retail environments. During the design phase, several key decisions were shaped by AI-assisted analysis to ensure the system remains robust.

1. **Schema Validation Strategy**: We utilized LLM-driven architectural guidance to map the incoming unstructured CCTV event data into a standardized Pydantic model. The AI suggested using `Optional` types for metadata fields (such as `queue_depth`), which effectively resolved the schema mismatch issues encountered during the initial raw data ingestion. This design allows the system to remain resilient against evolving sensor output formats.

2. **Data Persistence Engine**: An AI-assisted trade-off analysis compared PostgreSQL and SQLite. While PostgreSQL was recommended for massive enterprise-grade sharding, we opted for SQLite due to the project's 'docker compose up' simplicity constraint. The AI provided the specific configuration for SQLite row-factory mapping, which ensures that the conversion rate and funnel logic queries remain highly efficient.

3. **Performance Monitoring**: The structured logging middleware (including trace IDs and latency tracking) was implemented following architectural best practices suggested by AI coding assistants. This ensures that the system is 'production-aware,' allowing engineering teams to debug high-latency endpoints like `/funnel` in real-time.

Overall, this architecture decouples the detection layer from the intelligence surface, allowing Apex Retail to ingest events from heterogeneous camera sources while maintaining a high-fidelity analytics view for store managers. The implementation ensures that the conversion rate—our North Star metric—is computed with absolute temporal accuracy.