import reflex as rx
from app.states.settings_state import SettingsState
from app.states.items_state import ItemsState
from app.states.surplus_state import SurplusState
from app.states.user_state import UserState


def stat_box(title: str, value: str, color: str) -> rx.Component:
    return rx.el.div(
        rx.el.p(title, class_name="text-sm text-gray-500 dark:text-gray-400 mb-1"),
        rx.el.h4(value, class_name=f"text-xl font-bold {color}"),
        class_name="bg-gray-50 dark:bg-gray-700/50 p-4 rounded-xl",
    )


def reports_page() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            SettingsState.tr["reports"],
            class_name="text-2xl font-bold text-gray-900 dark:text-white mb-6",
        ),
        rx.el.div(
            rx.el.h3(
                SettingsState.tr["financial_health"],
                class_name="text-lg font-bold text-gray-900 dark:text-white mb-4",
            ),
            rx.el.div(
                stat_box(
                    SettingsState.tr["expense"],
                    f"{ItemsState.formatted_required_today} {UserState.currency_symbol} / day",
                    "text-blue-600",
                ),
                stat_box(
                    SettingsState.tr["savings"],
                    f"{ItemsState.formatted_savings_balance} {UserState.currency_symbol}",
                    "text-purple-600",
                ),
                stat_box(
                    SettingsState.tr["debts"],
                    f"{ItemsState.formatted_debts_remaining} {UserState.currency_symbol}",
                    "text-red-600",
                ),
                stat_box(
                    SettingsState.tr["surplus"],
                    f"{SurplusState.formatted_surplus_amount} {UserState.currency_symbol}",
                    "text-emerald-600",
                ),
                class_name="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-8",
            ),
            class_name="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-sm border border-gray-200 dark:border-gray-700 mb-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    SettingsState.tr["total_income_dist"],
                    class_name="text-lg font-bold text-gray-900 dark:text-white mb-4",
                ),
                rx.recharts.pie_chart(
                    rx.recharts.pie(
                        data=ItemsState.items,
                        data_key="amount",
                        name_key="name",
                        cx="50%",
                        cy="50%",
                        outer_radius=80,
                        fill="#8884d8",
                        stroke="#fff",
                        stroke_width=2,
                        label=True,
                    ),
                    rx.recharts.tooltip(),
                    height=300,
                    width="100%",
                ),
                class_name="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-sm border border-gray-200 dark:border-gray-700",
            ),
            rx.el.div(
                rx.el.h3(
                    SettingsState.tr["surplus_history"],
                    class_name="text-lg font-bold text-gray-900 dark:text-white mb-4",
                ),
                rx.recharts.bar_chart(
                    rx.recharts.bar(
                        data_key="amount",
                        stroke="#10b981",
                        fill="#10b981",
                        name="Amount",
                    ),
                    rx.recharts.x_axis(data_key="date"),
                    rx.recharts.y_axis(),
                    rx.recharts.tooltip(),
                    data=SurplusState.history,
                    height=300,
                    width="100%",
                ),
                class_name="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-sm border border-gray-200 dark:border-gray-700",
            ),
            class_name="grid grid-cols-1 lg:grid-cols-2 gap-6",
        ),
        class_name="animate-fade-in max-w-6xl mx-auto",
    )