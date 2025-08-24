"""
LangChain helper module for database query chain creation.
This module provides functionality to create a few-shot learning SQL query chain
using Google's Generative AI and semantic similarity for example selection.
"""

import json
import logging
from typing import Dict, List, Any

from langchain_google_genai import GoogleGenerativeAI
from langchain_community.utilities import SQLDatabase
from langchain_experimental.sql import SQLDatabaseChain
from langchain.prompts import SemanticSimilarityExampleSelector
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.prompts import FewShotPromptTemplate
from langchain.chains.sql_database.prompt import PROMPT_SUFFIX
from langchain.prompts.prompt import PromptTemplate

from config import Config
from few_shots import few_shots

# Setup logging
logger = logging.getLogger(__name__)


class DatabaseQueryChain:
    """
    A class to handle database query operations using LangChain and Google's Generative AI.
    """
    
    def __init__(self):
        """Initialize the DatabaseQueryChain with configuration validation."""
        Config.validate_config()
        self.config = Config()
        self._llm = None
        self._db = None
        self._chain = None
    
    def _get_llm(self) -> GoogleGenerativeAI:
        """Get or create the language model instance."""
        if self._llm is None:
            try:
                self._llm = GoogleGenerativeAI(
                    model=self.config.MODEL_NAME,
                    google_api_key=self.config.GOOGLE_API_KEY,
                    temperature=self.config.MODEL_TEMPERATURE
                )
                logger.info("Language model initialized successfully")
            except Exception as e:
                logger.error(f"Failed to initialize language model: {e}")
                raise
        return self._llm
    
    def _get_database(self) -> SQLDatabase:
        """Get or create the database connection."""
        if self._db is None:
            try:
                self._db = SQLDatabase.from_uri(
                    self.config.get_database_url(),
                    sample_rows_in_table_info=3
                )
                logger.info("Database connection established successfully")
            except Exception as e:
                logger.error(f"Failed to connect to database: {e}")
                raise
        return self._db
    
    def _create_vectorstore(self) -> Chroma:
        """Create a vector store from few-shot examples."""
        try:
            embeddings = HuggingFaceEmbeddings(model_name=self.config.EMBEDDING_MODEL)
            
            # Prepare text for vectorization
            to_vectorize = [
                " ".join(str(value) for value in example.values()) 
                for example in few_shots
            ]
            
            # Serialize metadata to handle complex data types
            serialized_metadatas = [
                self._serialize_metadata(example) for example in few_shots
            ]
            
            vectorstore = Chroma.from_texts(
                to_vectorize, 
                embeddings, 
                metadatas=serialized_metadatas
            )
            
            logger.info("Vector store created successfully")
            return vectorstore
            
        except Exception as e:
            logger.error(f"Failed to create vector store: {e}")
            raise
    
    @staticmethod
    def _serialize_metadata(metadata: Dict[str, Any]) -> Dict[str, str]:
        """Serialize metadata to handle complex data types."""
        serialized_metadata = {}
        for key, value in metadata.items():
            if isinstance(value, dict):
                serialized_metadata[key] = json.dumps(value)
            else:
                serialized_metadata[key] = str(value)
        return serialized_metadata
    
    def _get_mysql_prompt(self) -> str:
        """Get the MySQL-specific prompt template."""
        return """
You are a MySQL expert. Given an input question, first create a syntactically correct MySQL query to run, then look at the results of the query and return the answer to the input question.

Guidelines:
- Unless the user specifies a specific number of examples, query for at most {top_k} results using the LIMIT clause
- Never query for all columns from a table. Only query columns needed to answer the question
- Wrap each column name in backticks (`) to denote them as delimited identifiers
- Pay attention to use only the column names you can see in the tables below
- Be careful to not query for columns that do not exist
- Pay attention to which column is in which table
- Use CURDATE() function to get the current date, if the question involves "today"

Use the following format:

Question: Question here
SQLQuery: Query to run with no pre-amble
SQLResult: Result of the SQLQuery
Answer: Final answer here

No pre-amble.
"""
    
    def _create_few_shot_prompt(self) -> FewShotPromptTemplate:
        """Create a few-shot prompt template with semantic similarity."""
        try:
            vectorstore = self._create_vectorstore()
            
            example_selector = SemanticSimilarityExampleSelector(
                vectorstore=vectorstore,
                k=self.config.SIMILARITY_EXAMPLES
            )
            
            example_prompt = PromptTemplate(
                input_variables=["Question", "SQLQuery", "SQLResult", "Answer"],
                template="\nQuestion: {Question}\nSQLQuery: {SQLQuery}\nSQLResult: {SQLResult}\nAnswer: {Answer}"
            )
            
            few_shot_prompt = FewShotPromptTemplate(
                example_selector=example_selector,
                example_prompt=example_prompt,
                prefix=self._get_mysql_prompt(),
                suffix=PROMPT_SUFFIX,
                input_variables=["input", "table_info", "top_k"]
            )
            
            logger.info("Few-shot prompt template created successfully")
            return few_shot_prompt
            
        except Exception as e:
            logger.error(f"Failed to create few-shot prompt: {e}")
            raise
    
    def get_chain(self) -> SQLDatabaseChain:
        """Get or create the SQL database chain."""
        if self._chain is None:
            try:
                llm = self._get_llm()
                db = self._get_database()
                prompt = self._create_few_shot_prompt()
                
                self._chain = SQLDatabaseChain.from_llm(
                    llm, 
                    db, 
                    verbose=self.config.DEBUG, 
                    prompt=prompt
                )
                
                logger.info("SQL database chain created successfully")
                
            except Exception as e:
                logger.error(f"Failed to create database chain: {e}")
                raise
                
        return self._chain


def get_few_shots_db_chain() -> SQLDatabaseChain:
    """
    Get a configured database query chain with few-shot learning capabilities.
    
    Returns:
        SQLDatabaseChain: Configured chain for database queries
        
    Raises:
        ValueError: If configuration is invalid
        Exception: If chain creation fails
    """
    try:
        db_chain = DatabaseQueryChain()
        return db_chain.get_chain()
    except Exception as e:
        logger.error(f"Failed to get database chain: {e}")
        raise


if __name__ == "__main__":
    # Example usage
    try:
        chain = get_few_shots_db_chain()
        result = chain.run("How many t-shirts do we have in stock in total?")
        print(f"Query result: {result}")
    except Exception as e:
        logger.error(f"Error in main execution: {e}")
        print(f"Error: {e}")
