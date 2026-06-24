from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI

from app.ai.state import OperationsAgentState
from app.ai.prompts import OPERATIONS_PROMPT
from app.ai.tools import (
    get_low_stock_products,
    get_pending_orders,
    get_recent_sync_runs,
)
from app.database.session import SessionLocal


def low_stock_node(
    state: OperationsAgentState,
) -> OperationsAgentState:
    db = SessionLocal()

    try:
        state["low_stock_data"] = get_low_stock_products(db)
        return state

    finally:
        db.close()


def pending_orders_node(
    state: OperationsAgentState,
) -> OperationsAgentState:
    db = SessionLocal()

    try:
        state["pending_orders_data"] = get_pending_orders(db)
        return state

    finally:
        db.close()


def sync_node(
    state: OperationsAgentState,
) -> OperationsAgentState:
    db = SessionLocal()

    try:
        state["sync_data"] = get_recent_sync_runs(db)
        return state

    finally:
        db.close()


def summary_node(
    state: OperationsAgentState,
) -> OperationsAgentState:
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
    )

    prompt = OPERATIONS_PROMPT.format(
        question=state["question"],
        low_stock_data=state["low_stock_data"],
        pending_orders_data=state["pending_orders_data"],
        sync_data=state["sync_data"],
    )

    response = llm.invoke(prompt)

    state["final_answer"] = response.content

    return state


def build_operations_agent():
    graph = StateGraph(OperationsAgentState)

    graph.add_node(
        "low_stock_node",
        low_stock_node,
    )

    graph.add_node(
        "pending_orders_node",
        pending_orders_node,
    )

    graph.add_node(
        "sync_node",
        sync_node,
    )

    graph.add_node(
        "summary_node",
        summary_node,
    )

    graph.add_edge(START, "low_stock_node")
    graph.add_edge("low_stock_node", "pending_orders_node")
    graph.add_edge("pending_orders_node", "sync_node")
    graph.add_edge("sync_node", "summary_node")
    graph.add_edge("summary_node", END)

    return graph.compile()