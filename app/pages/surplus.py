import reflex as rx
import logging
from app.states.surplus_state import SurplusState
from app.states.settings_state import SettingsState
from app.states.user_state import UserState


class SurplusLocalState(rx.State):
    amount: str = ""
    note: str = ""

    @rx.event
    def set_amount(self, val: str):
        self.amount = val

    @rx.event
    def set_note(self, val: str):
        self.note = val

    @rx.event
    async def handle_add(self):
        try:
            if not self.amount.strip():
                return rx.toast("Please enter an amount")
            val = float(self.amount)
            if val > 0:
                state = await self.get_state(SurplusState)
                state.add_to_surplus(val, self.note)
                self.amount = ""
                self.note = ""
            else:
                rx.toast("Amount must be positive")
        except ValueError as e:
            logging.exception(f"Invalid amount format: {e}")
            rx.toast("Invalid amount format")
        except Exception as e:
            logging.exception(f"Error in handle_add: {e}")
            rx.toast("An error occurred")

    @rx.event
    async def handle_withdraw(self):
        try:
            if not self.amount.strip():
                return rx.toast("Please enter an amount")
            val = float(self.amount)
            if val > 0:
                state = await self.get_state(SurplusState)
                state.withdraw_from_surplus(val, self.note)
                self.amount = ""
                self.note = ""
            else:
                rx.toast("Amount must be positive")
        except ValueError as e:
            logging.exception(f"Invalid amount format: {e}")
            rx.toast("Invalid amount format")
        except Exception as e:
            logging.exception(f"Error in handle_withdraw: {e}")
            rx.toast("An error occurred")


def history_item(item: dict) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.p(
                item["note"], class_name="font-medium text-gray-900 dark:text-white"
            ),
            rx.el.p(item["date"], class_name="text-xs text-gray-500"),
            class_name="flex flex-col",
        ),
        rx.el.div(
            rx.el.span(
                rx.cond(item["type"] == "in", "+", "-"),
                class_name=rx.cond(
                    item["type"] == "in",
                    "me-1 text-emerald-600 font-bold",
                    "me-1 text-red-600 font-bold",
                ),
            ),
            rx.el.span(
                item["amount"].to_string(),
                class_name=rx.cond(
                    item["type"] == "in",
                    "text-emerald-600 font-bold",
                    "text-red-600 font-bold",
                ),
            ),
            class_name="flex items-center",
        ),
        class_name="flex justify-between items-center p-4 border-b border-gray-100 dark:border-gray-700 last:border-0 hover:bg-gray-50 dark:hover:bg-gray-700/50 transition-colors",
    )


def surplus_page() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            SettingsState.tr["surplus"],
            class_name="text-2xl font-bold text-gray-900 dark:text-white mb-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Current Balance",
                    class_name="text-sm text-gray-500 dark:text-gray-400 uppercase tracking-wider font-semibold",
                ),
                rx.el.h1(
                    rx.el.span(SurplusState.formatted_surplus_amount),
                    rx.el.span(
                        f" {UserState.currency_symbol}",
                        class_name="text-2xl text-gray-400 font-normal ms-2",
                    ),
                    class_name="text-5xl font-bold text-gray-900 dark:text-white mt-2",
                ),
            ),
            rx.el.div(
                rx.icon(
                    "trending-up", class_name="h-12 w-12 text-emerald-500 opacity-20"
                ),
                class_name="p-4 bg-emerald-50 dark:bg-emerald-900/20 rounded-2xl",
            ),
            class_name="flex justify-between items-start bg-white dark:bg-gray-800 p-8 rounded-3xl shadow-sm border border-gray-200 dark:border-gray-700 mb-8",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    "Manage Funds",
                    class_name="text-lg font-bold text-gray-900 dark:text-white mb-4",
                ),
                rx.el.div(
                    rx.el.input(
                        placeholder="Amount",
                        type="number",
                        on_change=SurplusLocalState.set_amount,
                        class_name="w-full px-4 py-2 rounded-xl border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-900",
                        default_value=SurplusLocalState.amount,
                    ),
                    rx.el.input(
                        placeholder="Note (Optional)",
                        on_change=SurplusLocalState.set_note,
                        class_name="w-full px-4 py-2 rounded-xl border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-900",
                        default_value=SurplusLocalState.note,
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4",
                ),
                rx.el.div(
                    rx.el.button(
                        rx.icon("plus", class_name="h-5 w-5 me-2"),
                        "Add Funds",
                        on_click=SurplusLocalState.handle_add,
                        class_name="flex-1 flex items-center justify-center py-2.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl font-medium transition-colors",
                    ),
                    rx.el.button(
                        rx.icon("minus", class_name="h-5 w-5 me-2"),
                        "Withdraw",
                        on_click=SurplusLocalState.handle_withdraw,
                        class_name="flex-1 flex items-center justify-center py-2.5 bg-red-600 hover:bg-red-700 text-white rounded-xl font-medium transition-colors",
                    ),
                    class_name="flex gap-4",
                ),
                class_name="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-sm border border-gray-200 dark:border-gray-700 mb-8",
            )
        ),
        rx.el.div(
            rx.el.h3(
                "Transaction History",
                class_name="text-lg font-bold text-gray-900 dark:text-white mb-4",
            ),
            rx.el.div(
                rx.cond(
                    SurplusState.history.length() > 0,
                    rx.foreach(SurplusState.history, history_item),
                    rx.el.p(
                        "No transactions yet",
                        class_name="text-center py-8 text-gray-500",
                    ),
                ),
                class_name="bg-white dark:bg-gray-800 rounded-2xl shadow-sm border border-gray-200 dark:border-gray-700 overflow-hidden",
            ),
        ),
        class_name="max-w-3xl mx-auto",
    )