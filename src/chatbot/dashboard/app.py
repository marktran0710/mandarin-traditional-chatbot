from __future__ import annotations

from flask import Flask, jsonify, render_template, request

from chatbot.dashboard.analytics import DashboardAnalyticsService


def create_dashboard_app() -> Flask:
    app = Flask(
        __name__,
        template_folder="templates",
        static_folder="static",
        static_url_path="/dashboard-static",
    )
    service = DashboardAnalyticsService()

    def _parse_days(raw_days: str | None) -> int:
        allowed = {7, 14, 30}
        try:
            value = int(raw_days) if raw_days is not None else 14
        except ValueError:
            value = 14

        if value not in allowed:
            return 14

        return value

    @app.get("/admin/dashboard")
    def admin_dashboard() -> str:
        return render_template("dashboard.html")

    @app.get("/api/admin/dashboard")
    def dashboard_data():
        days = _parse_days(request.args.get("days"))
        return jsonify(service.dashboard_payload(days))

    @app.get("/api/admin/users/<user_id>/conversation")
    def user_conversation(user_id: str):
        messages = service.conversation_for_user(user_id)
        return jsonify(
            {
                "user_id": user_id,
                "messages": [
                    {"speaker": msg.speaker, "text": msg.text, "timestamp": msg.timestamp} for msg in messages
                ],
            }
        )

    return app
