import reflex as rx
from app.states.settings_state import SettingsState


def header() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "search",
                    class_name="absolute start-3 top-1/2 -translate-y-1/2 h-4 w-4 text-gray-400",
                ),
                rx.el.input(
                    type="text",
                    placeholder=SettingsState.tr["search"],
                    class_name="w-full md:w-80 ps-10 pe-4 py-2 rounded-xl bg-gray-100 dark:bg-gray-700 border-none focus:ring-2 focus:ring-indigo-500 text-sm text-gray-800 dark:text-white placeholder-gray-400",
                ),
                class_name="relative hidden sm:block",
            ),
            rx.el.div(
                rx.el.button(
                    SettingsState.tr["switch_lang"],
                    on_click=SettingsState.toggle_language,
                    class_name="px-3 py-1.5 text-sm font-medium text-gray-600 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-700 rounded-lg transition-colors",
                ),
                rx.el.button(
                    rx.cond(
                        SettingsState.is_dark,
                        rx.icon("sun", class_name="h-5 w-5"),
                        rx.icon("moon", class_name="h-5 w-5"),
                    ),
                    on_click=SettingsState.toggle_theme,
                    class_name="p-2 text-gray-600 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-700 rounded-full transition-colors",
                ),
                rx.el.button(
                    rx.icon("bell", class_name="h-5 w-5"),
                    class_name="p-2 text-gray-600 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-700 rounded-full transition-colors relative",
                ),
                rx.el.button(
                    rx.icon("menu", class_name="h-6 w-6"),
                    class_name="md:hidden p-2 text-gray-600 dark:text-gray-300",
                ),
                class_name="flex items-center gap-2",
            ),
            class_name="flex items-center justify-between h-full px-6",
        ),
        class_name="h-20 bg-white dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700 sticky top-0 z-30 transition-colors duration-300",
    )