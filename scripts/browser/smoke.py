#!/usr/bin/env python3
"""Run browser smoke tests against a local build with synthetic service responses."""
from __future__ import annotations

import base64
import json
import time
from urllib.parse import urlsplit

from playwright.sync_api import Browser, Route, expect, sync_playwright

ORIGIN = "http://127.0.0.1:4174"
USER_ID = "00000000-0000-4000-8000-000000000001"
EMAIL = "applicant@example.invalid"


def encoded(payload: dict[str, object]) -> str:
    return base64.urlsafe_b64encode(json.dumps(payload).encode()).decode().rstrip("=")


def session_fixture() -> dict[str, object]:
    expiry = int(time.time()) + 3600
    token = ".".join(
        [encoded({"alg": "HS256"}), encoded({"sub": USER_ID, "exp": expiry}), "fixture"]
    )
    return {
        "access_token": token,
        "token_type": "bearer",
        "expires_in": 3600,
        "expires_at": expiry,
        "refresh_token": "synthetic-refresh",
        "user": {
            "id": USER_ID, "aud": "authenticated", "role": "authenticated",
            "email": EMAIL, "app_metadata": {}, "user_metadata": {},
            "created_at": "2026-01-01T00:00:00Z",
        },
    }


def run_case(browser: Browser, case: str, *, mobile: bool = False) -> None:
    viewport = {"width": 390, "height": 844} if mobile else {"width": 1440, "height": 900}
    context = browser.new_context(viewport=viewport, service_workers="block")
    page = context.new_page()
    page.set_default_timeout(15000)
    errors: list[str] = []
    unexpected: list[str] = []
    page.on("pageerror", lambda error: errors.append(type(error).__name__))

    def mock(route: Route) -> None:
        url = urlsplit(route.request.url)
        if f"{url.scheme}://{url.netloc}" != ORIGIN:
            unexpected.append("external request")
            route.abort()
            return
        path = url.path
        if case == "guest" and path.startswith(("/auth/", "/api/")):
            unexpected.append("guest contacted a protected service")
            route.abort()
        elif path == "/auth/v1/token":
            route.fulfill(status=200, json=session_fixture())
        elif path == "/auth/v1/recover":
            route.fulfill(status=200, json={})
        elif path == "/auth/v1/logout":
            route.fulfill(status=204)
        elif path == "/auth/v1/user":
            route.fulfill(status=200, json=session_fixture()["user"])
        elif path == "/api/v1/admin/users/me":
            if case == "account_error":
                route.fulfill(status=503, json={"detail": "Synthetic unavailable"})
            else:
                route.fulfill(status=200, json={
                    "id": USER_ID, "email": EMAIL, "role": "applicant",
                    "is_active": case != "pending", "is_verified": True,
                })
        elif path == "/api/v1/proposals/":
            route.fulfill(status=200, json={"proposals": [], "total": 0, "skip": 0, "limit": 50})
        elif path == "/api/v1/reviews/assignments":
            route.fulfill(status=200, json={"assignments": [], "total": 0})
        elif path.startswith(("/auth/v1/", "/api/v1/")):
            unexpected.append("unhandled service route")
            route.fulfill(status=404, json={"detail": "Unexpected synthetic request"})
        else:
            route.continue_()

    context.route("**/*", mock)
    try:
        if case == "guest":
            page.goto(ORIGIN + "/workspace")
            expect(page.get_by_text("Public read-only workspace.", exact=True)).to_be_visible()
            expect(page.locator("#workspace-main")).to_be_visible()
            expect(page.get_by_role("heading", name="Standardise coal R&D proposal review.")).to_be_visible()
            expect(page.get_by_role("button", name="User management")).to_have_count(0)
            page.get_by_role("button", name="Start scrutiny").click()
            expect(page.get_by_role("heading", name="Coal R&D proposal")).to_be_visible()
            expect(page.locator('input[type="file"]')).to_have_count(0)
            expect(page.get_by_role("link", name="Sign in to seal package and run scrutiny")).to_be_visible()
            expect(page.locator('button[type="submit"]')).to_have_count(0)
            if mobile:
                page.get_by_role("button", name="Open navigation").click()
            page.get_by_role("button", name="Submission history").click()
            expect(page.get_by_text("Records hidden until sign-in")).to_be_visible()
            page.get_by_role("button", name="View blank evaluation report").click()
            expect(page.get_by_role("dialog")).to_be_visible()
            expect(page.get_by_role("heading", name="Evaluation framework — 23 criteria · 6 categories · 100 points")).to_be_visible()
            page.get_by_text("Novelty & Innovation · 20 marks", exact=True).click()
            expect(page.get_by_text("Uniqueness versus past work", exact=True)).to_be_visible()
            page.get_by_role("button", name="Close report").click()
            page.goto(ORIGIN + "/workspace?view=submit")
            expect(page.get_by_role("heading", name="Coal R&D proposal")).to_be_visible()
            page.goto(ORIGIN + "/workspace?view=history")
            expect(page.get_by_text("Records hidden until sign-in")).to_be_visible()
            page.goto(ORIGIN + "/workspace?view=report")
            expect(page.get_by_role("dialog")).to_be_visible()
            page.goto(ORIGIN + "/review.html")
            expect(page.get_by_role("heading", name="Mulyankan review guide")).to_be_visible()
            expect(page.get_by_role("link", name="Proposal submission")).to_have_attribute("href", "/workspace?view=submit")
            page.goto(ORIGIN + "/demo")
            expect(page.get_by_text("Public read-only workspace.", exact=True)).to_be_visible()
        elif case == "invalid_recovery":
            page.goto(ORIGIN + "/auth/reset-password")
            expect(page.get_by_role("heading", name="The password-reset link is invalid or has expired.")).to_be_visible()
            page.get_by_role("button", name="Return to sign in").click()
            expect(page.get_by_role("heading", name="Sign in to Mulyankan")).to_be_visible()
        else:
            page.goto(ORIGIN)
            expect(page.get_by_role("heading", name="Sign in to Mulyankan")).to_be_visible()
            if case == "anonymous":
                expect(page.locator("#workspace-main")).to_have_count(0)
                expect(page.get_by_role("link", name="Enter Mulyankan without login")).to_have_attribute("href", "/workspace")
                password = page.locator('input[autocomplete="current-password"]')
                password.fill("synthetic-password")
                page.get_by_role("button", name="Show password").click()
                expect(password).to_have_attribute("type", "text")
                page.get_by_role("button", name="Hide password").click()
                expect(password).to_have_attribute("type", "password")
                page.get_by_role("button", name="Forgot password?").click()
                page.get_by_label("Email address").fill(EMAIL)
                page.get_by_role("button", name="Send reset link").click()
                expect(page.get_by_text("If an account exists", exact=False)).to_be_visible()
                page.get_by_role("button", name="Back to sign in").click()
                expect(page.get_by_role("heading", name="Sign in to Mulyankan")).to_be_visible()
            else:
                page.get_by_label("Email address").fill(EMAIL)
                page.locator('input[autocomplete="current-password"]').fill("synthetic-password")
                page.get_by_role("button", name="Sign in securely").click()
                if case == "pending":
                    expect(page.get_by_role("heading", name="Approval required")).to_be_visible()
                    expect(page.locator("#workspace-main")).to_have_count(0)
                elif case == "account_error":
                    expect(page.get_by_role("heading", name="Unable to verify access")).to_be_visible()
                    expect(page.locator("#workspace-main")).to_have_count(0)
                elif case == "active":
                    expect(page.get_by_role("heading", name="Standardise coal R&D proposal review.")).to_be_visible()
                    expect(page.get_by_role("button", name="User management")).to_have_count(0)
                    expect(page.get_by_role("button", name="Validation laboratory")).to_have_count(0)
                    expect(page.get_by_role("button", name="Shadow review desk")).to_have_count(0)
                    page.get_by_role("button", name="Sign out").click()
                    expect(page.get_by_role("heading", name="Sign in to Mulyankan")).to_be_visible()
                else:
                    raise ValueError("Unknown smoke test")
        if mobile:
            assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1")
        assert not errors, "Unexpected browser runtime error"
        assert not unexpected, "Unexpected network request"
    finally:
        context.close()
    print(f"PASS: {case} ({'mobile' if mobile else 'desktop'})")


def main() -> None:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            for case in ("anonymous", "invalid_recovery", "pending", "account_error", "active"):
                run_case(browser, case)
            run_case(browser, "anonymous", mobile=True)
            run_case(browser, "guest")
            run_case(browser, "guest", mobile=True)
        finally:
            browser.close()


if __name__ == "__main__":
    main()
