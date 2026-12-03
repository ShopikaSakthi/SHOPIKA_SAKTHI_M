import os
import morse_ai


def run_support_helper(ticket: dict) -> dict:
    """Simulated helper function that checks a support ticket and produces a result."""
    status = ticket.get("status", "open")
    message = ticket.get("message", "")

    if status == "closed" and message.strip():
        return {
            "reply": f"Completed check for ticket {ticket.get('id')}: issue resolved.",
            "resolved": True,
        }

    return {
        "reply": f"Ticket {ticket.get('id')} is still open or needs follow-up.",
        "resolved": False,
    }


def process_ticket(ticket: dict) -> bool:
    """Runs the helper inside Amund's run tracker and records the real outcome."""
    # Reads MORSE_API_KEY from your environment variables (never paste secret keys in code)
    morse_ai.init()

    with morse_ai.run("support-helper-agent") as r:
        result = run_support_helper(ticket)

        # Outcome comes from a real check on the ticket/result, not a hardcoded value
        is_resolved = bool(result["resolved"])

        r.set_outcome(
            success=is_resolved,
            outcome="resolved" if is_resolved else "unresolved",
        )

        print("Agent output:", result["reply"])
        print("Outcome recorded:", "resolved" if is_resolved else "unresolved")
        return is_resolved


if __name__ == "__main__":
    sample_ticket = {
        "id": "TCK-001",
        "status": "closed",
        "message": "Customer needed help exporting monthly report.",
    }

    if not os.getenv("MORSE_API_KEY"):
        print("Tip: Set MORSE_API_KEY in your terminal before running this script.")

    process_ticket(sample_ticket)
    morse_ai.flush()
