"""Fail-closed budgets and exact route policy for isolated guest applicants."""
from __future__ import annotations

import time

from fastapi import HTTPException, Request
from redis.asyncio import Redis

from app.config import settings

GUEST_DOMAIN = "@guest.mulyankan.invalid"

# Only ordinary applicant workflow endpoints are eligible. Their existing
# ownership checks remain mandatory. No audit, administrative or reviewer writes.
READ_ROUTES = frozenset({
    "/api/v1/proposals/",
    "/api/v1/proposals/{proposal_id}",
    "/api/v1/proposals/{proposal_id}/versions",
    "/api/v1/proposals/{proposal_id}/submission-package",
    "/api/v1/evaluations/{proposal_id}",
    "/api/v1/reviews/assignments",
    "/api/v1/reviews/proposals/{proposal_id}",
    "/api/v1/storage/documents/{document_id}/fields",
    "/api/v1/storage/documents/{document_id}/download-url",
    "/api/v1/governance/proposals/{proposal_id}/adjudications",
    "/api/v1/governance/proposals/{proposal_id}/committee-decision",
})
WRITE_ROUTES = {
    ("POST", "/api/v1/proposals/"): ("proposal", 2, 30),
    ("POST", "/api/v1/proposals/{proposal_id}/upload-url"): ("upload", 8, 160),
    ("POST", "/api/v1/storage/confirm-upload"): ("extract", 8, 160),
    ("POST", "/api/v1/proposals/{proposal_id}/submission-package/confirm"): ("seal", 4, 60),
    ("POST", "/api/v1/proposals/{proposal_id}/submit"): ("evaluate", 2, 20),
}


async def reserve_guest_budget(
    action: str, guest_id: str, *, per_guest: int, global_limit: int
) -> None:
    """Atomically count attempts in shared Redis; fail closed on failure."""
    day = int(time.time() // 86400)
    root = f"mulyankan:guest:{day}:{action}"
    redis = Redis.from_url(settings.redis_url, decode_responses=True)
    try:
        async with redis.pipeline(transaction=True) as pipe:
            pipe.incr(f"{root}:user:{guest_id}")
            pipe.expire(f"{root}:user:{guest_id}", 172800)
            pipe.incr(f"{root}:all")
            pipe.expire(f"{root}:all", 172800)
            user_count, _, all_count, _ = await pipe.execute()
    except Exception as exc:
        raise HTTPException(status_code=503, detail="Guest service temporarily unavailable") from exc
    finally:
        await redis.aclose()
    if int(user_count) > per_guest or int(all_count) > global_limit:
        raise HTTPException(status_code=429, detail="Guest daily capacity reached")


async def enforce_guest_request(request: Request | None, guest_id: str) -> None:
    if not settings.auth_guest_enabled or not settings.guest_isolated_deployment or request is None:
        raise HTTPException(status_code=403, detail="Guest access unavailable")
    route = getattr(request.scope.get("route"), "path", None)
    if not isinstance(route, str):
        raise HTTPException(status_code=403, detail="Action unavailable for guests")
    if request.method == "GET" and route in READ_ROUTES:
        await reserve_guest_budget("read", guest_id, per_guest=300, global_limit=7500)
        return
    budget = WRITE_ROUTES.get((request.method, route))
    if budget is None:
        raise HTTPException(status_code=403, detail="Action unavailable for guests")
    action, per_guest, global_limit = budget
    await reserve_guest_budget(action, guest_id, per_guest=per_guest, global_limit=global_limit)
