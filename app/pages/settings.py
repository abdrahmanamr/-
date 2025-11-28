import reflex as rx
import json
import urllib.parse
import logging
from app.states.settings_state import SettingsState
from app.states.user_state import UserState
from app.states.items_state import ItemsState
from app.states.surplus_state import SurplusState
from app.states.notification_state import NotificationState


class DataSettingsState(rx.State):
    @rx.event
    async def clear_all_data(self):
        try:
            items_state = await self.get_state(ItemsState)
            surplus_state = await self.get_state(SurplusState)
            items_state.clear_all()
            surplus_state.clear_all()
            rx.toast(SettingsState.tr["data_cleared"])
        except Exception as e:
            logging.exception(f"Error clearing data: {e}")
            rx.toast("Error clearing data")

    @rx.event
    async def export_data(self):
        try:
            items_state = await self.get_state(ItemsState)
            surplus_state = await self.get_state(SurplusState)
            user_state = await self.get_state(UserState)
            data = {
                "user": {
                    "name": user_state.worker_name,
                    "type": user_state.worker_type,
                    "currency": user_state.currency_symbol,
                },
                "items": items_state.items,
                "surplus": {
                    "amount": surplus_state.surplus_amount,
                    "history": surplus_state.history,
                },
            }
            json_str = json.dumps(data, indent=2)
            uri = f"data:application/json;charset=utf-8,{urllib.parse.quote(json_str)}"
            return rx.download(url=uri, filename="income_tracker_backup.json")
        except Exception as e:
            logging.exception(f"Error exporting data: {e}")
            rx.toast("Error exporting data")

    @rx.event
    async def handle_import(self, files: list[rx.UploadFile]):
        try:
            for file in files:
                try:
                    content = await file.read()
                    if not content:
                        raise ValueError("Empty file")
                    data = json.loads(content)
                    items_state = await self.get_state(ItemsState)
                    surplus_state = await self.get_state(SurplusState)
                    user_state = await self.get_state(UserState)
                    if "items" in data and isinstance(data["items"], list):
                        items_state.import_items(data["items"])
                    if "surplus" in data and isinstance(data["surplus"], dict):
                        s_data = data["surplus"]
                        surplus_state.import_data(
                            float(s_data.get("amount", 0.0)), s_data.get("history", [])
                        )
                    if "user" in data and isinstance(data["user"], dict):
                        u_data = data["user"]
                        if "name" in u_data:
                            user_state.update_name(u_data["name"])
                        if "type" in u_data:
                            user_state.set_worker_type(u_data["type"])
                        if "currency" in u_data:
                            user_state.set_currency(u_data["currency"])
                    rx.toast(SettingsState.tr["data_imported"])
                except json.JSONDecodeError as e:
                    logging.exception(f"Invalid JSON file format: {e}")
                    rx.toast("Invalid JSON file format")
                except Exception as e:
                    logging.exception(f"Nested import error: {e}")
                    rx.toast("Error importing file content")
        except Exception as e:
            logging.exception(f"Outer import error: {e}")
            rx.toast("System error during import")


def setting_section(title: str, content: rx.Component) -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            title,
            class_name="text-lg font-bold text-gray-900 dark:text-white mb-4 pb-2 border-b border-gray-100 dark:border-gray-700",
        ),
        content,
        class_name="mb-8",
    )


def setting_item(label: str, control: rx.Component) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label, class_name="text-base font-medium text-gray-700 dark:text-gray-300"
        ),
        control,
        class_name="flex items-center justify-between py-3",
    )


def settings_page() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            SettingsState.tr["settings"],
            class_name="text-2xl font-bold text-gray-900 dark:text-white mb-6",
        ),
        rx.el.div(
            setting_section(
                SettingsState.tr["general_settings"],
                rx.el.div(
                    setting_item(
                        SettingsState.tr["theme"],
                        rx.el.button(
                            rx.cond(
                                SettingsState.is_dark,
                                rx.icon("sun", class_name="h-5 w-5"),
                                rx.icon("moon", class_name="h-5 w-5"),
                            ),
                            on_click=SettingsState.toggle_theme,
                            class_name="p-2 bg-gray-100 dark:bg-gray-700 rounded-lg",
                        ),
                    ),
                    setting_item(
                        SettingsState.tr["language"],
                        rx.el.button(
                            SettingsState.tr["switch_lang"],
                            on_click=SettingsState.toggle_language,
                            class_name="px-3 py-1 bg-gray-100 dark:bg-gray-700 rounded-lg text-sm font-medium",
                        ),
                    ),
                    class_name="space-y-2",
                ),
            ),
            setting_section(
                SettingsState.tr["worker_info"],
                rx.el.div(
                    rx.el.div(
                        rx.el.label(
                            SettingsState.tr["name"],
                            class_name="block text-sm font-medium text-gray-700 dark:text-gray-400 mb-1",
                        ),
                        rx.el.input(
                            on_change=UserState.update_name,
                            class_name="w-full px-4 py-2 rounded-xl border border-gray-300 dark:border-gray-600 bg-gray-50 dark:bg-gray-900",
                            default_value=UserState.worker_name,
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.label(
                            SettingsState.tr["currency_symbol"],
                            class_name="block text-sm font-medium text-gray-700 dark:text-gray-400 mb-1",
                        ),
                        rx.el.input(
                            on_change=UserState.set_currency,
                            class_name="w-full px-4 py-2 rounded-xl border border-gray-300 dark:border-gray-600 bg-gray-50 dark:bg-gray-900",
                            default_value=UserState.currency_symbol,
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.label(
                            SettingsState.tr["reminder_time"],
                            class_name="block text-sm font-medium text-gray-700 dark:text-gray-400 mb-1",
                        ),
                        rx.el.input(
                            type="time",
                            on_change=NotificationState.set_reminder_time,
                            class_name="w-full px-4 py-2 rounded-xl border border-gray-300 dark:border-gray-600 bg-gray-50 dark:bg-gray-900",
                            default_value=NotificationState.reminder_time,
                        ),
                    ),
                ),
            ),
            setting_section(
                SettingsState.tr["data_management"],
                rx.el.div(
                    rx.el.div(
                        rx.el.button(
                            rx.icon("download", class_name="h-5 w-5 me-2"),
                            SettingsState.tr["export_data"],
                            on_click=DataSettingsState.export_data,
                            class_name="w-full flex items-center justify-center px-4 py-3 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white font-medium transition-colors",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.upload.root(
                            rx.el.button(
                                rx.icon("upload", class_name="h-5 w-5 me-2"),
                                SettingsState.tr["import_data"],
                                class_name="w-full flex items-center justify-center px-4 py-3 rounded-xl bg-white dark:bg-gray-700 border border-gray-300 dark:border-gray-600 hover:bg-gray-50 dark:hover:bg-gray-600 text-gray-700 dark:text-white font-medium transition-colors",
                            ),
                            accept={"application/json": [".json"]},
                            max_files=1,
                            multiple=False,
                            on_drop=DataSettingsState.handle_import,
                            class_name="w-full",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.dialog.root(
                            rx.dialog.trigger(
                                rx.el.button(
                                    rx.icon("trash-2", class_name="h-5 w-5 me-2"),
                                    SettingsState.tr["clear_data"],
                                    class_name="w-full flex items-center justify-center px-4 py-3 rounded-xl bg-red-50 dark:bg-red-900/20 text-red-600 dark:text-red-400 hover:bg-red-100 dark:hover:bg-red-900/40 font-medium transition-colors",
                                )
                            ),
                            rx.dialog.content(
                                rx.dialog.title(
                                    SettingsState.tr["clear_data"],
                                    class_name="text-xl font-bold mb-2",
                                ),
                                rx.dialog.description(
                                    SettingsState.tr["clear_confirm"],
                                    class_name="text-gray-500 mb-6",
                                ),
                                rx.el.div(
                                    rx.dialog.close(
                                        rx.el.button(
                                            SettingsState.tr["cancel"],
                                            class_name="px-4 py-2 rounded-lg bg-gray-100 hover:bg-gray-200 text-gray-700 font-medium",
                                        )
                                    ),
                                    rx.dialog.close(
                                        rx.el.button(
                                            SettingsState.tr["delete"],
                                            on_click=DataSettingsState.clear_all_data,
                                            class_name="px-4 py-2 rounded-lg bg-red-600 hover:bg-red-700 text-white font-medium",
                                        )
                                    ),
                                    class_name="flex justify-end gap-3",
                                ),
                                class_name="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-xl max-w-sm w-full",
                            ),
                        )
                    ),
                ),
            ),
            class_name="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-sm border border-gray-200 dark:border-gray-700",
        ),
        class_name="max-w-2xl mx-auto w-full animate-fade-in",
    )