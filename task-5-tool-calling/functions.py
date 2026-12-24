def calculate_downtime(hours: float, cost_per_hour: float) -> dict:
    """Calculate the total financial cost of equipment downtime."""

    total_cost = hours * cost_per_hour

    return {
        "tool": "calculate_downtime",
        "hours": hours,
        "cost_per_hour": cost_per_hour,
        "total_downtime_cost": round(total_cost, 2)
    }


def estimate_repair_cost(parts_cost: float, labor_cost: float) -> dict:
    """Estimate total repair cost from parts and labor."""

    total_cost = parts_cost + labor_cost

    return {
        "tool": "estimate_repair_cost",
        "parts_cost": parts_cost,
        "labor_cost": labor_cost,
        "total_repair_cost": round(total_cost, 2)
    }


def generate_summary(report_text: str) -> dict:
    """Generate a concise summary from a maintenance report."""

    cleaned_text = report_text.strip()

    if not cleaned_text:
        raise ValueError("Maintenance report cannot be empty.")

    sentences = cleaned_text.replace("\n", " ").split(".")
    summary = ". ".join(
        sentence.strip()
        for sentence in sentences[:3]
        if sentence.strip()
    )

    if summary and not summary.endswith("."):
        summary += "."

    return {
        "tool": "generate_summary",
        "summary": summary
    }