import reflex as rx
from app.states.settings_state import SettingsState


def sidebar_item(icon_name: str, label_key: str, path: str) -> rx.Component:
    active = rx.State.router.page.path == path
    return rx.el.a(
        rx.el.div(
            rx.icon(icon_name, class_name="h-5 w-5 shrink-0"),
            rx.el.span(
                SettingsState.tr[label_key], class_name="font-medium text-sm mx-3"
            ),
            class_name=rx.cond(
                active,
                "flex items-center p-3 rounded-xl bg-indigo-600 text-white shadow-md",
                "flex items-center p-3 rounded-xl text-gray-600 dark:text-gray-300 hover:bg-indigo-50 dark:hover:bg-gray-700 transition-colors",
            ),
        ),
        href=path,
        class_name="block mb-2",
    )


def sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "wallet",
                        class_name="h-8 w-8 text-indigo-600 dark:text-indigo-400",
                    ),
                    rx.el.h1(
                        SettingsState.tr["app_name"],
                        class_name="text-xl font-bold text-gray-800 dark:text-white mx-3",
                    ),
                    class_name="flex items-center",
                ),
                class_name="h-20 flex items-center px-6 border-b border-gray-100 dark:border-gray-700",
            ),
            rx.el.nav(
                sidebar_item("layout-dashboard", "dashboard", "/"),
                sidebar_item("wallet-cards", "required_today", "/income"),
                sidebar_item("list-todo", "items", "/items"),
                sidebar_item("piggy-bank", "surplus", "/surplus"),
                sidebar_item("bar-chart-3", "reports", "/reports"),
                sidebar_item("settings", "settings", "/settings"),
                sidebar_item("circle_plus", "help_faq", "/help"),
                class_name="p-4 flex-1 overflow-y-auto",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "user",
                            class_name="h-5 w-5 text-gray-600 dark:text-gray-300",
                        ),
                        class_name="h-10 w-10 rounded-full bg-gray-100 dark:bg-gray-700 flex items-center justify-center",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "Worker Name",
                            class_name="text-sm font-semibold text-gray-800 dark:text-white",
                        ),
                        rx.el.p(
                            "Basic Plan",
                            class_name="text-xs text-gray-500 dark:text-gray-400",
                        ),
                        class_name="mx-3",
                    ),
                    class_name="flex items-center",
                ),
                class_name="p-4 border-t border-gray-100 dark:border-gray-700",
            ),
            class_name="flex flex-col h-full",
        ),
        class_name="hidden md:flex flex-col w-72 bg-white dark:bg-gray-800 border-e border-gray-200 dark:border-gray-700 h-screen sticky top-0 transition-colors duration-300",
    )