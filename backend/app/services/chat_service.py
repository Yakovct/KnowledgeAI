import traceback
import re

from app.services.retriever import retrieve_chunks
from app.services.intent_router import (
    IntentRouter,
    QueryIntent,
)

from app.services.prompts import (
    QUESTION_PROMPT,
    GREETING_PROMPT,
)

from app.services.llm_service import (
    generate_chat_response,
    generate_greeting,
)

from app.repositories.message_repository import MessageRepository

message_repo = MessageRepository()


def handle_greeting(query):

    answer = generate_greeting(
        [
            {
                "role": "system",
                "content": GREETING_PROMPT,
            },
            {
                "role": "user",
                "content": query,
            },
        ]
    )

    return {
        "answer": answer,
        "sources": [],
    }


def handle_question(conversation_id, query):

    # Save user's message
    message_repo.create(
        conversation_id,
        "user",
        query,
    )

    # Conversation history
    history = message_repo.get_history(
        conversation_id,
    )

    MAX_HISTORY = 8

    recent_history = history[-MAX_HISTORY:]

    # Retrieve chunks
    retrieved_chunks = retrieve_chunks(query)

    # No documents uploaded
    if not retrieved_chunks:

        answer = (
            "No documents have been uploaded yet. "
            "Upload a document before asking questions."
        )

        message_repo.create(
            conversation_id,
            "assistant",
            answer,
        )

        return {
            "answer": answer,
            "sources": [],
        }

    ##################################################
    # Build context
    ##################################################

    context = ""
    chunk_map = {}

    for i, chunk in enumerate(retrieved_chunks, start=1):

        source_id = f"SOURCE_{i}"

        chunk_map[source_id] = chunk

        context += f"""
##################################################
BEGIN {source_id}
##################################################

Source: {chunk["metadata"]["source"]}
Page: {chunk["metadata"]["page"]}

Content:

{chunk["content"]}

##################################################
END {source_id}
##################################################

"""

    ##################################################
    # Build messages
    ##################################################

    messages = [
        {
            "role": "system",
            "content": QUESTION_PROMPT,
        }
    ]

    # Previous conversation
    for message in recent_history[:-1]:

        messages.append(
            {
                "role": message["role"],
                "content": message["content"],
            }
        )

    # Current question
    messages.append(
        {
            "role": "user",
            "content": f"""
CONTEXT

{context}

====================================================

USER QUESTION

{query}
""",
        }
    )

    ##################################################
    # LLM
    ##################################################

    answer = generate_chat_response(messages)

    ##################################################
    # Parse USED_SOURCES block
    ##################################################

    used_source_ids = []

    match = re.search(
        r"<USED_SOURCES>(.*?)</USED_SOURCES>",
        answer,
        flags=re.DOTALL | re.IGNORECASE,
    )

    if match:

        used_source_ids = [
            line.strip()
            for line in match.group(1).splitlines()
            if line.strip()
        ]

        answer = re.sub(
            r"<USED_SOURCES>.*?</USED_SOURCES>",
            "",
            answer,
            flags=re.DOTALL | re.IGNORECASE,
        ).strip()

    ##################################################
    # Save assistant reply
    ##################################################

    message_repo.create(
        conversation_id,
        "assistant",
        answer,
    )

    ##################################################
    # Build references
    ##################################################

    sources = []
    seen = set()

    for source_id in used_source_ids:

        if source_id not in chunk_map:
            continue

        metadata = chunk_map[source_id]["metadata"]

        key = (
            metadata["source"],
            metadata["page"],
        )

        if key in seen:
            continue

        seen.add(key)

        sources.append(metadata)

    ##################################################
    # Return
    ##################################################

    return {
        "answer": answer,
        "sources": sources,
    }


def handle_summary():

    return {
        "answer": "Summary generation is coming soon.",
        "sources": [],
    }


def handle_study():

    return {
        "answer": "Study tools are coming soon.",
        "sources": [],
    }


def generate_answer(
    conversation_id,
    query,
):

    try:

        print("=" * 60)
        print("Query:", query)

        intent = IntentRouter.classify(query)

        print("Intent:", intent)

        if intent == QueryIntent.GREETING:

            return handle_greeting(query)

        elif intent == QueryIntent.SUMMARY:

            return handle_summary()

        elif intent == QueryIntent.STUDY:

            return handle_study()

        return handle_question(
            conversation_id,
            query,
        )

    except Exception:

        traceback.print_exc()

        return {
            "answer": "An unexpected error occurred.",
            "sources": [],
        }