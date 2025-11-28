import reflex as rx
from app.states.items_state import ItemsState
from app.states.settings_state import SettingsState


def form_field(label: str, input_component: rx.Component) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label,
            class_name="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1",
        ),
        input_component,
        class_name="mb-4",
    )


def item_dialog() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.dialog.title(
                rx.cond(
                    ItemsState.editing_item_id,
                    SettingsState.tr["edit_item"],
                    SettingsState.tr["add_item"],
                ),
                class_name="text-lg font-bold text-gray-900 dark:text-white mb-4",
            ),
            rx.el.div(
                form_field(
                    SettingsState.tr["item_name"],
                    rx.el.input(
                        on_change=lambda v: ItemsState.update_form_field("name", v),
                        placeholder=SettingsState.tr["item_name"],
                        class_name="w-full px-4 py-2 rounded-xl border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-gray-900 dark:text-white focus:ring-2 focus:ring-indigo-500",
                        default_value=ItemsState.form_name,
                    ),
                ),
                rx.el.div(
                    form_field(
                        SettingsState.tr["item_type"],
                        rx.el.select(
                            rx.el.option(SettingsState.tr["expense"], value="expense"),
                            rx.el.option(SettingsState.tr["debt"], value="debt"),
                            rx.el.option(SettingsState.tr["saving"], value="saving"),
                            rx.el.option(
                                SettingsState.tr["past_due"], value="past_due"
                            ),
                            value=ItemsState.form_type,
                            on_change=lambda v: ItemsState.update_form_field("type", v),
                            class_name="w-full px-4 py-2 rounded-xl border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-gray-900 dark:text-white focus:ring-2 focus:ring-indigo-500",
                        ),
                    ),
                    form_field(
                        SettingsState.tr["item_period"],
                        rx.el.select(
                            rx.el.option(SettingsState.tr["monthly"], value="monthly"),
                            rx.el.option(SettingsState.tr["daily"], value="daily"),
                            rx.el.option(SettingsState.tr["weekly"], value="weekly"),
                            rx.el.option(SettingsState.tr["yearly"], value="yearly"),
                            value=ItemsState.form_period,
                            on_change=lambda v: ItemsState.update_form_field(
                                "period", v
                            ),
                            class_name="w-full px-4 py-2 rounded-xl border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-gray-900 dark:text-white focus:ring-2 focus:ring-indigo-500",
                        ),
                    ),
                    class_name="grid grid-cols-2 gap-4",
                ),
                rx.el.div(
                    form_field(
                        SettingsState.tr["item_amount"],
                        rx.el.input(
                            type="number",
                            on_change=lambda v: ItemsState.update_form_field(
                                "amount", v
                            ),
                            class_name="w-full px-4 py-2 rounded-xl border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-gray-900 dark:text-white focus:ring-2 focus:ring-indigo-500",
                            default_value=ItemsState.formatted_form_amount,
                        ),
                    ),
                    form_field(
                        SettingsState.tr["priority"],
                        rx.el.input(
                            type="number",
                            on_change=lambda v: ItemsState.update_form_field(
                                "priority", v
                            ),
                            class_name="w-full px-4 py-2 rounded-xl border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-gray-900 dark:text-white focus:ring-2 focus:ring-indigo-500",
                            default_value=ItemsState.formatted_form_priority,
                        ),
                    ),
                    class_name="grid grid-cols-2 gap-4",
                ),
                rx.cond(
                    ItemsState.form_type == "debt",
                    rx.el.div(
                        form_field(
                            SettingsState.tr["debt_from"],
                            rx.el.input(
                                on_change=lambda v: ItemsState.update_form_field(
                                    "debt_from", v
                                ),
                                class_name="w-full px-4 py-2 rounded-xl border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-gray-900 dark:text-white focus:ring-2 focus:ring-indigo-500",
                                default_value=ItemsState.form_debt_from,
                            ),
                        ),
                        form_field(
                            "Due Date",
                            rx.el.input(
                                type="date",
                                on_change=lambda v: ItemsState.update_form_field(
                                    "due_date", v
                                ),
                                class_name="w-full px-4 py-2 rounded-xl border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-gray-900 dark:text-white focus:ring-2 focus:ring-indigo-500",
                                default_value=ItemsState.form_due_date,
                            ),
                        ),
                        class_name="grid grid-cols-1 md:grid-cols-2 gap-4",
                    ),
                ),
                form_field(
                    SettingsState.tr["item_notes"],
                    rx.el.textarea(
                        on_change=lambda v: ItemsState.update_form_field("notes", v),
                        rows=3,
                        class_name="w-full px-4 py-2 rounded-xl border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-gray-900 dark:text-white focus:ring-2 focus:ring-indigo-500",
                        default_value=ItemsState.form_notes,
                    ),
                ),
                class_name="flex flex-col gap-2",
            ),
            rx.el.div(
                rx.el.button(
                    SettingsState.tr["cancel"],
                    on_click=ItemsState.close_dialog,
                    class_name="px-4 py-2 rounded-xl text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors",
                ),
                rx.el.button(
                    SettingsState.tr["save"],
                    on_click=ItemsState.save_item,
                    class_name="px-4 py-2 rounded-xl bg-indigo-600 text-white hover:bg-indigo-700 transition-colors",
                ),
                class_name="flex justify-end gap-2 mt-6",
            ),
            class_name="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-xl max-w-lg w-full mx-4",
        ),
        open=ItemsState.is_dialog_open,
        on_open_change=ItemsState.close_dialog,
    )