from google.adk.agents.llm_agent import Agent


def calculate_tip(bill_amount: float, tip_percent: float) -> dict[str, float]:
    """Calculate the tip and total for a bill.

    Args:
        bill_amount: The bill amount before the tip.
        tip_percent: The tip percentage, such as 15 for a 15% tip.
    """
    if bill_amount < 0:
        raise ValueError("bill_amount must be non-negative.")
    if tip_percent < 0:
        raise ValueError("tip_percent must be non-negative.")

    tip_amount = round(bill_amount * tip_percent / 100, 2)
    return {
        "bill_amount": round(bill_amount, 2),
        "tip_percent": tip_percent,
        "tip_amount": tip_amount,
        "total_amount": round(bill_amount + tip_amount, 2),
    }


root_agent = Agent(
    model="groq/openai/gpt-oss-120b",
    name="tip_calculator_agent",
    description="Calculates a restaurant tip and the final bill total.",
    instruction=(
        "You help users calculate restaurant tips. When a user gives a bill "
        "amount and tip percentage, call the calculate_tip tool. Then clearly "
        "report the bill amount, tip, and final total. If either value is "
        "missing, ask the user for it."
    ),
    tools=[calculate_tip],
)
