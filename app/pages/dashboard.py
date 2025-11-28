import reflex as rx
from app.states.settings_state import SettingsState
from app.states.items_state import ItemsState
from app.components.dashboard_cards import dashboard_stats


def dashboard_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h2(
                SettingsState.tr["welcome"],
                class_name="text-2xl font-bold text-gray-900 dark:text-white",
            ),
            rx.el.p(
                "Here's what's happening with your money today.",
                class_name="text-gray-500 dark:text-gray-400 mt-1",
            ),
            class_name="mb-8",
        ),
        dashboard_stats(),
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    "Recent Activity",
                    class_name="text-lg font-bold text-gray-900 dark:text-white mb-4",
                ),
                rx.el.div(
                    rx.el.div(
                        "No recent transactions.",
                        class_name="text-center text-gray-500 dark:text-gray-400 py-8",
                    ),
                    class_name="bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700 p-6 shadow-sm h-64 flex items-center justify-center",
                ),
                class_name="lg:col-span-2",
            ),
            rx.el.div(
                rx.el.h3(
                    "Quick Actions",
                    class_name="text-lg font-bold text-gray-900 dark:text-white mb-4",
                ),
                rx.el.div(
                    rx.el.button(
                        rx.icon("plus", class_name="h-5 w-5 me-2"),
                        "Add Income",
                        on_click=rx.redirect("/income"),
                        class_name="w-full flex items-center justify-center py-3 px-4 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl font-medium transition-colors mb-3",
                    ),
                    rx.el.button(
                        rx.icon("minus", class_name="h-5 w-5 me-2"),
                        "Add Expense",
                        class_name="w-full flex items-center justify-center py-3 px-4 bg-white dark:bg-gray-800 border border-gray-200 dark:border-gray-700 hover:bg-gray-50 dark:hover:bg-gray-700 text-gray-700 dark:text-white rounded-xl font-medium transition-colors",
                    ),
                    class_name="bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700 p-6 shadow-sm",
                ),
                class_name="lg:col-span-1",
            ),
            class_name="grid grid-cols-1 lg:grid-cols-3 gap-6",
        ),
        class_name="animate-fade-in",
    )