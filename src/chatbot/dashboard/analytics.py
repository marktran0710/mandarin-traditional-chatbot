from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timedelta
from random import Random
from typing import Dict, List


@dataclass
class Message:
    speaker: str
    text: str
    timestamp: str


class AnalyticsRepository:
    """In-memory analytics source used by the admin dashboard."""

    def __init__(self) -> None:
        self._users = self._build_users()
        self._daily_usage = self._build_daily_usage()

    def _build_users(self) -> List[Dict[str, object]]:
        return [
            {"id": "u-101", "name": "Alex", "level": "Beginner", "country": "USA"},
            {"id": "u-204", "name": "Mina", "level": "Intermediate", "country": "Japan"},
            {"id": "u-319", "name": "Noah", "level": "Beginner", "country": "Germany"},
            {"id": "u-442", "name": "Leila", "level": "Advanced", "country": "Egypt"},
            {"id": "u-587", "name": "Marco", "level": "Intermediate", "country": "Italy"},
        ]

    def _build_daily_usage(self) -> List[Dict[str, object]]:
        rng = Random(42)
        today = date.today()
        records: List[Dict[str, object]] = []

        for offset in range(44, -1, -1):
            day = today - timedelta(days=offset)
            for user in self._users:
                minutes = max(0, int(rng.gauss(26, 11)))
                # Users do not use the app every day.
                if rng.random() < 0.22:
                    minutes = 0

                user_messages = int(minutes * 0.75) + rng.randint(0, 4)
                bot_messages = user_messages + rng.randint(0, 3)

                records.append(
                    {
                        "date": day.isoformat(),
                        "user_id": user["id"],
                        "minutes": minutes,
                        "user_messages": user_messages,
                        "bot_messages": bot_messages,
                    }
                )

        return records

    def users(self) -> List[Dict[str, object]]:
        return self._users

    def usage_records(self) -> List[Dict[str, object]]:
        return self._daily_usage


class DashboardAnalyticsService:
    def __init__(self, repository: AnalyticsRepository | None = None) -> None:
        self.repository = repository or AnalyticsRepository()

    def _window_start(self, days: int) -> date:
        return date.today() - timedelta(days=days - 1)

    def _records_in_window(self, days: int) -> List[Dict[str, object]]:
        start = self._window_start(days)
        return [
            record
            for record in self.repository.usage_records()
            if datetime.fromisoformat(record["date"]).date() >= start
        ]

    def summary_metrics(self, days: int) -> Dict[str, object]:
        records = self._records_in_window(days)
        users = self.repository.users()

        total_minutes = sum(int(r["minutes"]) for r in records)
        active_users = len({r["user_id"] for r in records if int(r["minutes"]) > 0})
        total_messages = sum(int(r["user_messages"]) + int(r["bot_messages"]) for r in records)

        daily_average = 0.0
        if days > 0:
            daily_average = total_minutes / days

        return {
            "total_users": len(users),
            "active_users": active_users,
            "total_minutes": total_minutes,
            "avg_daily_minutes": round(daily_average, 1),
            "total_messages": total_messages,
            "days": days,
        }

    def daily_trend(self, days: int) -> List[Dict[str, object]]:
        records = self._records_in_window(days)
        by_day: Dict[str, Dict[str, int]] = {}

        for record in records:
            day = str(record["date"])
            if day not in by_day:
                by_day[day] = {"minutes": 0, "user_messages": 0, "bot_messages": 0}

            by_day[day]["minutes"] += int(record["minutes"])
            by_day[day]["user_messages"] += int(record["user_messages"])
            by_day[day]["bot_messages"] += int(record["bot_messages"])

        return [
            {
                "date": day,
                "minutes": values["minutes"],
                "user_messages": values["user_messages"],
                "bot_messages": values["bot_messages"],
            }
            for day, values in sorted(by_day.items())
        ]

    def user_breakdown(self, days: int) -> List[Dict[str, object]]:
        records = self._records_in_window(days)
        users = {u["id"]: u for u in self.repository.users()}

        aggregate: Dict[str, Dict[str, object]] = {}
        for record in records:
            user_id = str(record["user_id"])
            if user_id not in aggregate:
                user_info = users[user_id]
                aggregate[user_id] = {
                    "user_id": user_id,
                    "name": user_info["name"],
                    "level": user_info["level"],
                    "country": user_info["country"],
                    "minutes": 0,
                    "messages": 0,
                }

            aggregate[user_id]["minutes"] = int(aggregate[user_id]["minutes"]) + int(record["minutes"])
            aggregate[user_id]["messages"] = int(aggregate[user_id]["messages"]) + int(record["user_messages"]) + int(
                record["bot_messages"]
            )

        return sorted(aggregate.values(), key=lambda item: int(item["minutes"]), reverse=True)

    def conversation_for_user(self, user_id: str) -> List[Message]:
        now = datetime.now().replace(microsecond=0, second=0)
        seed = sum(ord(ch) for ch in user_id)
        rng = Random(seed)

        prompts = [
            "How do I greet politely in Taiwan?",
            "Can you explain the difference between ni and nin?",
            "Give me a sentence with xiexie in traditional characters.",
            "I need help ordering tea in Mandarin.",
            "What is the tone pattern in zhongwen?",
        ]
        replies = [
            "Use nin hao for formal situations and ni hao with friends.",
            "Great attempt. Try this: wo xiang he zhenzhu naicha.",
            "Traditional writing: xie xie is xie xie in pinyin and xie xie in speech.",
            "You can say qing gei wo yi bei cha, xie xie.",
            "Try repeating with rising tone on wen for clearer pronunciation.",
        ]

        conversation: List[Message] = []
        for index in range(6):
            user_ts = (now - timedelta(minutes=27 - index * 5)).isoformat(timespec="minutes")
            bot_ts = (now - timedelta(minutes=25 - index * 5)).isoformat(timespec="minutes")

            conversation.append(
                Message(speaker="user", text=prompts[rng.randint(0, len(prompts) - 1)], timestamp=user_ts)
            )
            conversation.append(
                Message(speaker="bot", text=replies[rng.randint(0, len(replies) - 1)], timestamp=bot_ts)
            )

        return conversation

    def dashboard_payload(self, days: int) -> Dict[str, object]:
        users = self.repository.users()
        user_breakdown = self.user_breakdown(days)

        return {
            "summary": self.summary_metrics(days),
            "daily_trend": self.daily_trend(days),
            "users": users,
            "user_breakdown": user_breakdown,
            "top_user_id": user_breakdown[0]["user_id"] if user_breakdown else None,
        }
