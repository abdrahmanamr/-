import reflex as rx
from app.states.settings_state import SettingsState


def faq_item(q: str, a: str) -> rx.Component:
    return rx.el.details(
        rx.el.summary(
            q,
            class_name="font-semibold text-gray-900 dark:text-white cursor-pointer p-4 bg-gray-50 dark:bg-gray-700/50 rounded-xl hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors",
        ),
        rx.el.div(a, class_name="p-4 text-gray-600 dark:text-gray-300 leading-relaxed"),
        class_name="mb-3 rounded-xl overflow-hidden",
    )


def help_page() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            SettingsState.tr["help_faq"],
            class_name="text-2xl font-bold text-gray-900 dark:text-white mb-6",
        ),
        rx.el.div(
            faq_item(SettingsState.tr["q1"], SettingsState.tr["a1"]),
            faq_item(SettingsState.tr["q2"], SettingsState.tr["a2"]),
            class_name="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-sm border border-gray-200 dark:border-gray-700 mb-8",
        ),
        rx.el.div(
            rx.el.h3(
                SettingsState.tr["help_contact"],
                class_name="text-lg font-bold text-gray-900 dark:text-white mb-4",
            ),
            rx.el.p(
                "If you need further assistance, please contact support at support@incometracker.com",
                class_name="text-gray-600 dark:text-gray-300",
            ),
            class_name="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-sm border border-gray-200 dark:border-gray-700",
        ),
        class_name="animate-fade-in max-w-3xl mx-auto",
    )