import reflex as rx
from app.states.settings_state import SettingsState
from app.states.user_state import UserState
from app.states.notification_state import NotificationState


class OnboardingState(rx.State):
    step: int = 0

    @rx.event
    def next_step(self):
        if self.step < 2:
            self.step += 1

    @rx.event
    def prev_step(self):
        if self.step > 0:
            self.step -= 1

    @rx.event
    def finish(self):
        return UserState.complete_onboarding


def step_indicator(active_step: int) -> rx.Component:
    return rx.el.div(
        rx.foreach(
            [0, 1, 2],
            lambda i: rx.el.div(
                class_name=rx.cond(
                    i == active_step,
                    "h-2 w-8 rounded-full bg-indigo-600 transition-all duration-300",
                    "h-2 w-2 rounded-full bg-gray-300 dark:bg-gray-700 transition-all duration-300",
                )
            ),
        ),
        class_name="flex items-center justify-center gap-2 mb-8",
    )


def slide_1() -> rx.Component:
    return rx.el.div(
        rx.image(
            src="/placeholder.svg",
            class_name="w-64 h-64 mx-auto mb-8 object-contain opacity-80",
        ),
        rx.el.h1(
            SettingsState.tr["ob_step1_title"],
            class_name="text-3xl font-bold text-gray-900 dark:text-white mb-4 text-center",
        ),
        rx.el.p(
            SettingsState.tr["ob_step1_desc"],
            class_name="text-lg text-gray-600 dark:text-gray-300 text-center max-w-md mx-auto",
        ),
        class_name="animate-fade-in flex-1 flex flex-col justify-center",
    )


def worker_type_card(icon: str, type_val: str, label_key: str) -> rx.Component:
    selected = UserState.worker_type == type_val
    return rx.el.button(
        rx.icon(
            icon,
            class_name=rx.cond(
                selected,
                "h-8 w-8 text-indigo-600 dark:text-indigo-400 mb-3",
                "h-8 w-8 text-gray-400 mb-3",
            ),
        ),
        rx.el.span(
            SettingsState.tr[label_key],
            class_name=rx.cond(
                selected,
                "font-bold text-indigo-900 dark:text-indigo-100",
                "font-medium text-gray-600 dark:text-gray-400",
            ),
        ),
        on_click=lambda: UserState.set_worker_type(type_val),
        class_name=rx.cond(
            selected,
            "flex flex-col items-center justify-center p-6 rounded-2xl bg-indigo-50 dark:bg-indigo-900/20 border-2 border-indigo-500 transition-all w-full",
            "flex flex-col items-center justify-center p-6 rounded-2xl bg-gray-50 dark:bg-gray-800 border-2 border-transparent hover:bg-gray-100 dark:hover:bg-gray-700 transition-all w-full",
        ),
    )


def slide_2() -> rx.Component:
    return rx.el.div(
        rx.el.h1(
            SettingsState.tr["ob_step2_title"],
            class_name="text-3xl font-bold text-gray-900 dark:text-white mb-4 text-center",
        ),
        rx.el.p(
            SettingsState.tr["ob_step2_desc"],
            class_name="text-lg text-gray-600 dark:text-gray-300 text-center mb-8",
        ),
        rx.el.div(
            worker_type_card("sun", "daily", "daily"),
            worker_type_card("calendar", "weekly", "weekly"),
            worker_type_card("calendar-days", "monthly", "monthly"),
            worker_type_card("calendar-range", "yearly", "yearly"),
            class_name="grid grid-cols-2 gap-4 w-full max-w-lg mx-auto",
        ),
        class_name="animate-fade-in flex-1 flex flex-col justify-center",
    )


def slide_3() -> rx.Component:
    return rx.el.div(
        rx.el.h1(
            SettingsState.tr["ob_step3_title"],
            class_name="text-3xl font-bold text-gray-900 dark:text-white mb-4 text-center",
        ),
        rx.el.p(
            SettingsState.tr["ob_step3_desc"],
            class_name="text-lg text-gray-600 dark:text-gray-300 text-center mb-8",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.label(
                    SettingsState.tr["name"],
                    class_name="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1",
                ),
                rx.el.input(
                    default_value=UserState.worker_name,
                    on_change=UserState.update_name,
                    class_name="w-full px-4 py-3 rounded-xl border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-800 focus:ring-2 focus:ring-indigo-500",
                ),
                class_name="mb-4",
            ),
            rx.el.div(
                rx.el.label(
                    SettingsState.tr["currency_symbol"],
                    class_name="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1",
                ),
                rx.el.input(
                    default_value=UserState.currency_symbol,
                    on_change=UserState.set_currency,
                    class_name="w-full px-4 py-3 rounded-xl border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-800 focus:ring-2 focus:ring-indigo-500",
                ),
                class_name="mb-4",
            ),
            rx.el.div(
                rx.el.label(
                    SettingsState.tr["reminder_time"],
                    class_name="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1",
                ),
                rx.el.input(
                    type="time",
                    default_value=NotificationState.reminder_time,
                    on_change=NotificationState.set_reminder_time,
                    class_name="w-full px-4 py-3 rounded-xl border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-800 focus:ring-2 focus:ring-indigo-500",
                ),
                class_name="mb-6",
            ),
            class_name="w-full max-w-md mx-auto",
        ),
        class_name="animate-fade-in flex-1 flex flex-col justify-center",
    )


def onboarding_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            step_indicator(OnboardingState.step),
            rx.cond(
                OnboardingState.step == 0,
                slide_1(),
                rx.cond(OnboardingState.step == 1, slide_2(), slide_3()),
            ),
            rx.el.div(
                rx.cond(
                    OnboardingState.step > 0,
                    rx.el.button(
                        SettingsState.tr["cancel"],
                        on_click=OnboardingState.prev_step,
                        class_name="px-6 py-3 rounded-xl text-gray-600 dark:text-gray-400 font-medium hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors",
                    ),
                    rx.el.div(),
                ),
                rx.cond(
                    OnboardingState.step < 2,
                    rx.el.button(
                        SettingsState.tr["ob_next"],
                        on_click=OnboardingState.next_step,
                        class_name="px-8 py-3 rounded-xl bg-indigo-600 text-white font-bold hover:bg-indigo-700 transition-colors shadow-lg shadow-indigo-200 dark:shadow-none",
                    ),
                    rx.el.button(
                        SettingsState.tr["ob_finish"],
                        on_click=OnboardingState.finish,
                        class_name="px-8 py-3 rounded-xl bg-emerald-600 text-white font-bold hover:bg-emerald-700 transition-colors shadow-lg shadow-emerald-200 dark:shadow-none",
                    ),
                ),
                class_name="flex justify-between items-center mt-8 w-full max-w-lg mx-auto",
            ),
            class_name="flex flex-col h-full max-w-4xl mx-auto w-full",
        ),
        class_name="min-h-screen bg-white dark:bg-gray-900 p-6 md:p-12 flex flex-col",
        dir=SettingsState.dir,
    )