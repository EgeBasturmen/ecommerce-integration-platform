from typing import TypedDict


class AgentState(
    TypedDict
):
    question: str

    low_stock_data: list

    pending_orders_data: dict

    sync_data: list

    final_answer: str