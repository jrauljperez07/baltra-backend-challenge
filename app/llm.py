"""
LLM initialization module for Amazon Bedrock using LangChain.
path: llm.py
"""
import boto3
import logging
from config.settings import settings
from langchain_aws import ChatBedrock

logger = logging.getLogger(__name__)

def get_llm():
    """Returns a LangChain-compatible Claude v3 instance using Amazon Bedrock."""
    try:
        session = boto3.Session(
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            region_name=settings.AWS_REGION,
        )

        client = session.client("bedrock-runtime")

        return ChatBedrock(
            client=client,
            model_id=settings.BEDROCK_MODEL_ID,
            model_kwargs={
                "max_tokens": 4096,
                "temperature": 0.0,
                "top_p": 1.0,
                "stop_sequences": ["\n\nHuman:"],
            }
        )
    except Exception as e:
        logger.exception("Failed to initialize LLM with Bedrock.")
        raise