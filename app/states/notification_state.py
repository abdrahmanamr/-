import reflex as rx
import asyncio
from datetime import datetime
from app.states.settings_state import SettingsState


class NotificationState(rx.State):
    reminder_time: str = rx.LocalStorage("08:00", name="reminder_time")
    last_notified_date: str = rx.LocalStorage("", name="last_notified_date")
    notification_permission: str = "default"

    @rx.event
    async def check_and_notify(self):
        """Checks if it's time to notify and sends a notification if permission granted."""
        now = datetime.now()
        current_time = now.strftime("%H:%M")
        today_date = now.strftime("%Y-%m-%d")
        if self.last_notified_date != today_date:
            if current_time >= self.reminder_time:
                settings = await self.get_state(SettingsState)
                msg = (
                    "يلا بينا نحسب فلوسنا"
                    if settings.language == "ar"
                    else "Let's calculate our money"
                )
                rx.toast(msg, duration=10000, position="top-center")
                self.last_notified_date = today_date

    @rx.event
    def set_reminder_time(self, time_str: str):
        self.reminder_time = time_str
        rx.toast("Reminder time updated")

    @rx.event
    def request_permission(self):
        pass