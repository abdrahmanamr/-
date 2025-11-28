import reflex as rx


class UserState(rx.State):
    worker_name: str = rx.LocalStorage("Worker", name="worker_name")
    worker_type: str = rx.LocalStorage("daily", name="worker_type")
    currency_symbol: str = rx.LocalStorage("EGP", name="currency_symbol")
    onboarding_completed: bool = rx.LocalStorage(False, name="onboarding_completed")

    @rx.event
    def set_worker_type(self, type_: str):
        self.worker_type = type_

    @rx.event
    def set_currency(self, symbol: str):
        self.currency_symbol = symbol

    @rx.event
    def update_name(self, name: str):
        self.worker_name = name

    @rx.event
    def complete_onboarding(self):
        self.onboarding_completed = True
        return rx.redirect("/")

    @rx.event
    def check_onboarding(self):
        if not self.onboarding_completed:
            return rx.redirect("/onboarding")