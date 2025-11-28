import reflex as rx
import reflex_enterprise as rxe
from app.components.layout import main_layout
from app.pages.dashboard import dashboard_page
from app.pages.items import items_page
from app.pages.income import income_page
from app.pages.surplus import surplus_page
from app.pages.onboarding import onboarding_page
from app.pages.settings import settings_page
from app.pages.reports import reports_page
from app.pages.help import help_page
from app.states.settings_state import SettingsState
from app.states.notification_state import NotificationState
from app.states.user_state import UserState


def index() -> rx.Component:
    return main_layout(dashboard_page())


def items() -> rx.Component:
    return main_layout(items_page())


def income() -> rx.Component:
    return main_layout(income_page())


def surplus() -> rx.Component:
    return main_layout(surplus_page())


def settings() -> rx.Component:
    return main_layout(settings_page())


def reports() -> rx.Component:
    return main_layout(reports_page())


def help_doc() -> rx.Component:
    return main_layout(help_page())


app = rxe.App(
    theme=rx.theme(appearance="light"),
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap"
    ],
    head_components=[
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        )
    ],
)
app.add_page(
    index,
    route="/",
    title="Income Tracker",
    on_load=[NotificationState.check_and_notify, UserState.check_onboarding],
)
app.add_page(onboarding_page, route="/onboarding", title="Welcome")
app.add_page(
    items,
    route="/items",
    title="Items Management",
    on_load=NotificationState.check_and_notify,
)
app.add_page(
    income,
    route="/income",
    title="Daily Income",
    on_load=NotificationState.check_and_notify,
)
app.add_page(
    surplus,
    route="/surplus",
    title="Surplus Management",
    on_load=NotificationState.check_and_notify,
)
app.add_page(settings, route="/settings", title="Settings")
app.add_page(reports, route="/reports", title="Reports")
app.add_page(help_doc, route="/help", title="Help")