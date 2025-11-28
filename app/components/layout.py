import reflex as rx
from app.states.settings_state import SettingsState
from app.components.sidebar import sidebar
from app.components.header import header


def main_layout(content: rx.Component) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                sidebar(),
                rx.el.div(
                    header(),
                    rx.el.main(content, class_name="flex-1 p-6 md:p-8 overflow-y-auto"),
                    class_name="flex-1 flex flex-col min-w-0 h-screen bg-gray-50 dark:bg-gray-900 transition-colors duration-300",
                ),
                class_name="flex h-screen overflow-hidden",
            ),
            dir=SettingsState.dir,
            class_name=rx.cond(
                SettingsState.is_dark, "dark font-['Inter']", "font-['Inter']"
            ),
            style=rx.cond(
                SettingsState.language == "en",
                {"font-family": "'Inter', sans-serif"},
                {"font-family": "sans-serif"},
            ),
        ),
        class_name="text-gray-900 dark:text-gray-100 bg-white dark:bg-gray-900 min-h-screen",
    )