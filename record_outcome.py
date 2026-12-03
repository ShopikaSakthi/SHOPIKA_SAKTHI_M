import json
import os
import urllib.error
import urllib.request


def send_outcome(
    api_key: str,
    key_type: str,
    key_value: str,
    success: bool,
    outcome: str,
    event_id: str | None = None,
    dry_run: bool = False,
) -> dict:
    """Sends a record outcome event to Amund's Record outcomes API."""
    url = "https://api.amundai.com/api/v1/outcomes/by-key"

    payload = {
        "key_type": key_type,
        "key_value": str(key_value),
        "success": bool(success),
        "outcome": outcome,
        "dry_run": bool(dry_run),
    }
    if event_id:
        payload["event_id"] = event_id

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            body = resp.read().decode("utf-8")
            return json.loads(body) if body else {"status": resp.status}
    except urllib.error.HTTPError as exc:
        error_body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} from Amund API: {error_body}") from exc


if __name__ == "__main__":
    # Set MORSE_API_KEY in your terminal before running — never paste secret keys into GitHub code
    api_key = os.getenv("MORSE_API_KEY", "").strip()
    if not api_key:
        raise SystemExit(
            "Missing MORSE_API_KEY. Set it in your terminal first, e.g.:\n"
            "  Command Prompt: set MORSE_API_KEY=mhq_your_key_here\n"
            "  PowerShell:     $env:MORSE_API_KEY=\"mhq_your_key_here\""
        )

    result = send_outcome(
        api_key=api_key,
        key_type="support_ticket",
        key_value="TCK-001",
        success=True,
        outcome="resolved",
        event_id="ticket-TCK-001-resolved-001",
        dry_run=False,
    )
    print("API response:", json.dumps(result, indent=2))
