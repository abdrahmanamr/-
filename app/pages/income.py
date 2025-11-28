import reflex as rx
from app.states.income_state import IncomeState
from app.states.items_state import ItemsState
from app.states.settings_state import SettingsState
from app.states.surplus_state import SurplusState
from app.states.user_state import UserState


def distribution_row(plan_item: dict) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.p(
                plan_item["name"],
                class_name="font-medium text-gray-900 dark:text-white",
            ),
            rx.el.p(plan_item["type"], class_name="text-xs text-gray-500 capitalize"),
        ),
        rx.el.div(
            rx.el.span(
                f"{plan_item['allocated']} / {plan_item['required']}",
                class_name=rx.cond(
                    plan_item["status"] == "full",
                    "text-sm font-bold text-emerald-600 dark:text-emerald-400",
                    "text-sm font-bold text-amber-600 dark:text-amber-400",
                ),
            ),
            class_name="text-right",
        ),
        class_name="flex justify-between items-center p-3 bg-gray-50 dark:bg-gray-700/50 rounded-lg",
    )


def income_page() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            SettingsState.tr["required_today"],
            class_name="text-2xl font-bold text-gray-900 dark:text-white mb-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.label(
                    "Daily Net Income",
                    class_name="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2",
                ),
                rx.el.div(
                    rx.el.span(
                        UserState.currency_symbol,
                        class_name="absolute start-4 top-1/2 -translate-y-1/2 text-gray-500 font-bold",
                    ),
                    rx.el.input(
                        type="number",
                        placeholder="0.00",
                        on_change=IncomeState.set_daily_income,
                        class_name="w-full ps-12 pe-4 py-4 text-2xl font-bold rounded-xl border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-800 focus:ring-2 focus:ring-indigo-500",
                    ),
                    class_name="relative",
                ),
                class_name="mb-6",
            ),
            rx.el.div(
                rx.el.p(
                    "Target: ",
                    rx.el.span(
                        ItemsState.formatted_required_today,
                        class_name="font-bold text-indigo-600 dark:text-indigo-400",
                    ),
                    class_name="text-sm text-gray-500 dark:text-gray-400 mb-4",
                ),
                rx.el.button(
                    "Calculate Distribution",
                    on_click=IncomeState.calculate_distribution,
                    class_name="w-full py-3 px-4 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl font-bold shadow-lg transition-all active:scale-[0.98]",
                ),
            ),
            class_name="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-sm border border-gray-200 dark:border-gray-700 mb-6",
        ),
        rx.cond(
            IncomeState.show_preview,
            rx.el.div(
                rx.el.h3(
                    "Distribution Preview",
                    class_name="text-lg font-bold text-gray-900 dark:text-white mb-4",
                ),
                rx.el.div(
                    rx.foreach(IncomeState.distribution_plan, distribution_row),
                    class_name="space-y-2 mb-6 max-h-60 overflow-y-auto pr-1 custom-scrollbar",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.span(
                            "Deficit:", class_name="text-gray-600 dark:text-gray-400"
                        ),
                        rx.el.span(
                            IncomeState.formatted_deficit,
                            class_name="font-bold text-red-500",
                        ),
                        class_name="flex justify-between text-sm mb-1",
                    ),
                    rx.el.div(
                        rx.el.span(
                            "Surplus Addition:",
                            class_name="text-gray-600 dark:text-gray-400",
                        ),
                        rx.el.span(
                            IncomeState.formatted_remaining,
                            class_name="font-bold text-emerald-500",
                        ),
                        class_name="flex justify-between text-sm mb-3",
                    ),
                    class_name="mb-6 p-4 bg-gray-50 dark:bg-gray-700/30 rounded-xl",
                ),
                rx.cond(
                    IncomeState.deficit_amount > 0,
                    rx.el.div(
                        rx.el.label(
                            rx.el.input(
                                type="checkbox",
                                on_change=IncomeState.toggle_use_surplus,
                                checked=IncomeState.use_surplus_option,
                                class_name="w-4 h-4 text-indigo-600 rounded focus:ring-indigo-500 border-gray-300",
                            ),
                            rx.el.span(
                                f"Use available surplus ({SurplusState.surplus_amount}) to cover deficit",
                                class_name="ms-2 text-sm text-gray-700 dark:text-gray-300",
                            ),
                            class_name="flex items-center mb-4",
                        )
                    ),
                ),
                rx.el.button(
                    "Confirm & Save",
                    on_click=IncomeState.confirm_distribution,
                    class_name="w-full py-3 px-4 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl font-bold shadow-lg transition-all",
                ),
                class_name="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-sm border border-gray-200 dark:border-gray-700 animate-fade-in",
            ),
        ),
        class_name="max-w-xl mx-auto w-full",
    )