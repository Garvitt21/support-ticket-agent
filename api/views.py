"""HTTP layer: Django views wrapping the LangGraph agent in src/triage."""

import json
import uuid

from django.db import models
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST

from api.models import Ticket
from triage.graph import build_graph

graph = build_graph()  # compiled once per process


@require_GET
def health(request):
    return JsonResponse({"ok": True})


@csrf_exempt  # JSON API called by the React dev server; add auth before exposing publicly
@require_POST
def submit_ticket(request):
    """Run one ticket through the graph and return the outcome."""
    try:
        data = json.loads(request.body)
        subject, body = data["subject"].strip(), data["body"].strip()
    except (ValueError, KeyError, AttributeError):
        return JsonResponse({"error": "JSON with 'subject' and 'body' is required"}, status=400)
    if not subject or not body:
        return JsonResponse({"error": "'subject' and 'body' must not be empty"}, status=400)

    state = {
        "ticket_id": f"T-{uuid.uuid4().hex[:6]}",
        "sender": data.get("sender", "customer@example.com"),
        "subject": subject,
        "body": body,
    }
    out = graph.invoke(state)

    resolution = out.get("resolution", "")
    ticket = Ticket.objects.create(
        ticket_id=state["ticket_id"],
        sender=state["sender"],
        subject=subject,
        body=body,
        category=out.get("category", ""),
        urgency=out.get("urgency", ""),
        confidence=out.get("confidence"),
        resolution=resolution,
        reply=out.get("draft_answer", "") if resolution == "auto_replied" else "",
        escalation_summary=out.get("escalation_summary", ""),
    )
    return JsonResponse(
        {
            "ticket_id": ticket.ticket_id,
            "category": ticket.category,
            "urgency": ticket.urgency,
            "confidence": ticket.confidence,
            "resolution": ticket.resolution,
            "reply": ticket.reply or None,
            "escalation_summary": ticket.escalation_summary or None,
        }
    )


@require_GET
def list_escalations(request):
    """The human queue: tickets the agent escalated, newest first."""
    rows = (
        Ticket.objects.filter(resolution="escalated")
        .values("ticket_id", "subject", "category", "urgency", "created_at")
        .annotate(summary=models.F("escalation_summary"))
    )
    return JsonResponse(list(rows), safe=False)
