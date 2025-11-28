import reflex as rx
from app.states.settings_state import SettingsState
from app.states.items_state import ItemsState
from app.states.surplus_state import SurplusState
from app.states.user_state import UserState


def stat_card(
    title: str, amount: str, icon: str, color_class: str, bg_class: str
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    title,
                    class_name="text-sm font-medium text-gray-500 dark:text-gray-400 mb-1",
                ),
                rx.el.h3(
                    rx.el.span(
                        amount,
                        class_name="text-2xl font-bold text-gray-900 dark:text-white",
                    ),
                    rx.el.span(
                        f" {UserState.currency_symbol}",
                        class_name="text-sm font-normal text-gray-500 ms-1",
                    ),
                ),
            ),
            rx.el.div(
                rx.icon(icon, class_name=f"h-6 w-6 {color_class}"),
                class_name=f"h-12 w-12 rounded-xl {bg_class} flex items-center justify-center",
            ),
            class_name="flex justify-between items-start",
        ),
        rx.el.div(
            rx.el.span(
                SettingsState.tr["view_details"],
                class_name="text-sm font-medium text-indigo-600 dark:text-indigo-400 hover:text-indigo-700 cursor-pointer",
            ),
            class_name="mt-4 pt-4 border-t border-gray-100 dark:border-gray-700",
        ),
        class_name="bg-white dark:bg-gray-800 rounded-2xl p-6 shadow-sm border border-gray-200 dark:border-gray-700 hover:shadow-md transition-all duration-200",
    )


def dashboard_stats() -> rx.Component:
    return rx.el.div(
        stat_card(
            SettingsState.tr["surplus"],
            SurplusState.formatted_surplus_amount,
            "trending-up",
            "text-emerald-600 dark:text-emerald-400",
            "bg-emerald-50 dark:bg-emerald-900/20",
        ),
        stat_card(
            SettingsState.tr["required_today"],
            ItemsState.formatted_required_today,
            "calendar-clock",
            "text-blue-600 dark:text-blue-400",
            "bg-blue-50 dark:bg-blue-900/20",
        ),
        stat_card(
            SettingsState.tr["savings"],
            ItemsState.formatted_savings_balance,
            "piggy-bank",
            "text-purple-600 dark:text-purple-400",
            "bg-purple-50 dark:bg-purple-900/20",
        ),
        stat_card(
            SettingsState.tr["debts"],
            ItemsState.formatted_debts_remaining,
            "badge_alert",
            "text-red-600 dark:text-red-400",
            "bg-red-50 dark:bg-red-900/20",
        ),
        class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8",
    )