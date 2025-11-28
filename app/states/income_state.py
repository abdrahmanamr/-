import reflex as rx
import uuid
import logging
from app.states.items_state import ItemsState
from app.states.surplus_state import SurplusState
from app.utils.calculations import calculate_daily_prorated, calculate_daily_by_due_date


class IncomeState(rx.State):
    daily_income_input: float = 0.0
    distribution_plan: list[dict] = []
    show_preview: bool = False
    remaining_after_dist: float = 0.0
    deficit_amount: float = 0.0
    use_surplus_option: bool = False

    @rx.var
    def formatted_deficit(self) -> str:
        return f"{self.deficit_amount:.2f}"

    @rx.var
    def formatted_remaining(self) -> str:
        return f"{self.remaining_after_dist:.2f}"

    @rx.event
    def set_daily_income(self, value: str):
        try:
            self.daily_income_input = float(value)
        except ValueError as e:
            logging.exception(f"Error setting daily income: {e}")
            self.daily_income_input = 0.0

    @rx.event
    async def calculate_distribution(self):
        try:
            items_state = await self.get_state(ItemsState)
            items = items_state.items
            sorted_items = sorted(
                [i for i in items if i.get("active", True)],
                key=lambda x: int(x.get("priority", 999)),
            )
            plan = []
            remaining_income = self.daily_income_input
            for item in sorted_items:
                if item.get("type") == "debt" and item.get("due_date"):
                    daily_share = calculate_daily_by_due_date(
                        float(item.get("amount", 0)),
                        float(item.get("current_balance", 0)),
                        item.get("due_date"),
                    )
                else:
                    daily_share = calculate_daily_prorated(
                        float(item.get("amount", 0)), item.get("period", "monthly")
                    )
                allocated = 0.0
                status = "full"
                if remaining_income >= daily_share:
                    allocated = daily_share
                    remaining_income -= daily_share
                else:
                    allocated = remaining_income
                    remaining_income = 0.0
                    status = "partial"
                if allocated > 0 or daily_share > 0:
                    plan.append(
                        {
                            "item_id": item["id"],
                            "name": item["name"],
                            "required": daily_share,
                            "allocated": allocated,
                            "status": status,
                            "type": item["type"],
                        }
                    )
            self.distribution_plan = plan
            self.remaining_after_dist = remaining_income
            total_required = sum((p["required"] for p in plan))
            total_allocated = sum((p["allocated"] for p in plan))
            self.deficit_amount = total_required - total_allocated
            self.show_preview = True
        except Exception as e:
            logging.exception(f"Error in calculate_distribution: {e}")
            rx.toast("Error calculating distribution.")

    @rx.event
    async def confirm_distribution(self):
        try:
            surplus_state = await self.get_state(SurplusState)
            items_state = await self.get_state(ItemsState)
            current_items = items_state.items
            for plan_item in self.distribution_plan:
                for item in current_items:
                    if item["id"] == plan_item["item_id"]:
                        current_bal = float(item.get("current_balance", 0.0))
                        item["current_balance"] = current_bal + plan_item["allocated"]
                        break
            if self.deficit_amount > 0 and self.use_surplus_option:
                if surplus_state.surplus_amount >= self.deficit_amount:
                    surplus_state.withdraw_from_surplus(
                        self.deficit_amount, "Auto-cover deficit"
                    )
                    for plan_item in self.distribution_plan:
                        if plan_item["status"] == "partial":
                            diff = plan_item["required"] - plan_item["allocated"]
                            for item in current_items:
                                if item["id"] == plan_item["item_id"]:
                                    item["current_balance"] += diff
                                    break
                    rx.toast("Deficit covered by surplus.")
                else:
                    rx.toast("Not enough surplus to cover deficit!")
            if self.remaining_after_dist > 0:
                surplus_state.add_to_surplus(
                    self.remaining_after_dist, "Daily Income Remainder"
                )
            items_state._save_items(current_items)
            self.show_preview = False
            self.daily_income_input = 0.0
            self.distribution_plan = []
            self.use_surplus_option = False
            rx.toast("Distribution confirmed!")
            return rx.redirect("/")
        except Exception as e:
            logging.exception(f"Error in confirm_distribution: {e}")
            rx.toast("Error confirming distribution.")

    @rx.event
    def toggle_use_surplus(self):
        self.use_surplus_option = not self.use_surplus_option