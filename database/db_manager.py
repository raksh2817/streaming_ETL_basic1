"""
Database manager for ETL pipeline
Handles database connections and operations
"""
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from contextlib import contextmanager
import config
import os

class DatabaseManager:
    def __init__(self, database_url=None):
        self.database_url = database_url or config.DATABASE_URL
        self.engine = create_engine(self.database_url, echo=False)
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        self._initialize_database()
    
    def _initialize_database(self):
        """Initialize database schema"""
        schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
        with open(schema_path, 'r') as f:
            schema_sql = f.read()
        
        with self.engine.connect() as conn:
            # SQLite doesn't support multiple statements in execute, so split them
            statements = [s.strip() for s in schema_sql.split(';') if s.strip()]
            for statement in statements:
                if statement:
                    conn.execute(text(statement))
            conn.commit()
    
    @contextmanager
    def get_session(self):
        """Context manager for database sessions"""
        session = self.SessionLocal()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()
    
    def execute_query(self, query, params=None):
        """Execute a raw SQL query"""
        with self.get_session() as session:
            result = session.execute(text(query), params or {})
            return result.fetchall()
    
    def get_connection(self):
        """Get a database connection"""
        return self.engine.connect()

# Global database manager instance
db_manager = DatabaseManager()

