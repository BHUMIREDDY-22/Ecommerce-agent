
import re

from langchain_ollama import ChatOllama

import db_service


# ==========================================
# CREATE LOCAL LLM
# ==========================================

llm = ChatOllama(
    model="gemma3:4b",
    temperature=0
)


# ==========================================
# CUSTOMER SUPPORT AGENT
# ==========================================

def customer_support(question):

    question_lower = question.lower()

    # Extract order ID
    match = re.search(
        r"\bORD\d+\b",
        question,
        re.IGNORECASE
    )

    order_id = match.group(0).upper() if match else None

    # ======================================
    # GET ORDER STATUS
    # ======================================

    if any(word in question_lower for word in [
        "status", "track", "tracking", "where is", "order update"
    ]):

        if not order_id:
            return "Please provide your order ID. Example: ORD1001"

        result = db_service.get_order_status(order_id)

        prompt = f"""
        You are an ecommerce customer support assistant.

        Customer Question: {question}

        Order Information: {result}

        Explain the order information clearly.

        Do not invent order details.
        """

        response = llm.invoke(prompt)

        return response.content

    # ======================================
    # CANCEL ORDER
    # ======================================

    if any(word in question_lower for word in [
        "cancel", "cancellation"
    ]):

        if not order_id:
            return "Please provide your order ID to cancel."

        result = db_service.cancel_order(order_id)

        prompt = f"""
        You are an ecommerce customer support assistant.

        Customer Question: {question}

        Cancellation Result: {result}

        Explain the result politely and clearly.
        Do not claim cancellation succeeded unless the result confirms it.
        """

        response = llm.invoke(prompt)

        return response.content

    # ======================================
    # GENERAL QUESTIONS
    # ======================================

    prompt = f"""
    You are a helpful ecommerce customer support assistant.

    Answer the customer's question simply and politely.

    Do not invent order information.
    If the customer asks about a specific order,
    request their order ID when necessary.

    Customer Question: {question}
    """

    response = llm.invoke(prompt)

    return response.content
