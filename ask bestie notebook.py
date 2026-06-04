# Databricks notebook source
# MAGIC %pip
# MAGIC %pip install mlflow==2.10.1 langchain==0.1.5 sqlalchemy==2.0.30 databricks-sdk==0.11.0 mlflow[databricks] 
# MAGIC

# COMMAND ----------

# MAGIC %pip install -qU databricks-langchain

# COMMAND ----------

dbutils.library.restartPython()

# COMMAND ----------

import os

host = "https://" + spark.conf.get("spark.databricks.workspaceUrl")
token = os.environ.get("DATABRICKS_TOKEN")  # set this in your environment, never hardcode
os.environ["DATABRICKS_TOKEN"] = token
os.environ["DATABRICKS_HOST"] = host


# COMMAND ----------

from databricks.vector_search.client import VectorSearchClient
from langchain_community.vectorstores import DatabricksVectorSearch
from langchain_community.embeddings import DatabricksEmbeddings
import mlflow

embedding_model = DatabricksEmbeddings(endpoint = "databricks-bge-large-en")

def get_retriever(persist_dir: str = None):
    vsc = VectorSearchClient(workspace_url=host, personal_access_token=token)
    vs_index = vsc.get_index(
        endpoint_name = "bestegg-assistant",
        index_name = "bestegg-helpdesk.ask-bestie.ai_assistant_idx"
    )

    vectorstore = DatabricksVectorSearch(
        vs_index,
        text_column="examples",
        embedding=embedding_model,
    )
    
    return vectorstore.as_retriever(
        search_kwargs={
            "k": 20,
            "score_threshold": 0.5
        }
    )


# COMMAND ----------

# DBTITLE 1,Creating the RAG
from langchain.prompts import PromptTemplate
from langchain_community.chat_models import ChatDatabricks
from langchain.prompts import ChatPromptTemplate
from operator import itemgetter
from langchain.schema.runnable import RunnableLambda
from databricks.vector_search.client import VectorSearchClient  
from langchain_core.output_parsers import StrOutputParser

chat_model = ChatDatabricks(
    endpoint="databricks-llama-4-maverick",
    max_tokens=1000,
    temperature=0.02
)

prompt = ChatPromptTemplate.from_messages([
    ("system",
     """You are a helpful assistant that answers questions about JSM services to the employees at Best Egg. You will provide which service portal should be used for the issues they are having. If the question is not related to JSM services, you will respond with "I'm sorry, I'm not sure how to help with that. Can you please provide more information? 
"""),
    ("user",
     "Use the following context to answer the question:\n\n{context}\n\nQuestion: {question}")
])

# Get latest user query
def extract_user_query_string(chat_messages_array):
    return chat_messages_array[-1]["content"]


# RAG Chain

chain = (
    {
        "question": itemgetter("messages") | RunnableLambda(extract_user_query_string),

        "context": itemgetter("messages") | RunnableLambda(extract_user_query_string)
        | get_retriever()
    }
    | prompt
    | chat_model
    | StrOutputParser()
)

# COMMAND ----------

question = {"messages": [{"role": "user", "content": "service down"}]}

answer = chain.invoke(question)
print(answer)

# COMMAND ----------

from mlflow.models import infer_signature
import mlflow
import langchain

mlflow.set_registry_uri("databricks-uc")
model_name = "bestegg-helpdesk.ask-bestie.ask_bestie"

with mlflow.start_run(run_name="chatbot_run") as run:
    signature = infer_signature(question, answer)
    model_info = mlflow.langchain.log_model(
        chain,
        loader_fn=get_retriever,  # Load the retriever with DATABRICKS_TOKEN env as secret (for authentication).
        artifact_path="chain",
        registered_model_name=model_name,
        pip_requirements=[
            "mlflow==" + mlflow.__version__,
            "langchain==" + langchain.__version__,
            "databricks-vectorsearch",
        ],
        input_example=question,
        signature=signature
    )