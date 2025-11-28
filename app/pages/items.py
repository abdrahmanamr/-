import reflex as rx
import reflex_enterprise as rxe
from app.states.items_state import ItemsState
from app.states.settings_state import SettingsState
from app.states.user_state import UserState
from app.components.item_dialog import item_dialog


def filter_pill(label: str, value: str) -> rx.Component:
    is_selected = ItemsState.filter_type == value
    return rx.el.button(
        label,
        on_click=lambda: ItemsState.set_filter_type(value),
        class_name=rx.cond(
            is_selected,
            "px-4 py-2 rounded-full bg-indigo-600 text-white text-sm font-medium transition-all shadow-sm",
            "px-4 py-2 rounded-full bg-white dark:bg-gray-800 text-gray-600 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-sm font-medium hover:bg-gray-50 dark:hover:bg-gray-700 transition-all",
        ),
    )


def get_type_icon(type_val: str) -> str:
    return rx.match(
        type_val,
        ("expense", "trending-down"),
        ("debt", "badge-alert"),
        ("saving", "piggy-bank"),
        ("past_due", "clock"),
        "circle",
    )


@rx.memo
def draggable_item_row(item: dict[str, str | float | int | bool]):
    drop_params = rxe.dnd.DropTarget.collected_params
    card_content = rx.el.div(
        rx.el.div(
            rx.icon(
                "grip-vertical", class_name="h-5 w-5 text-gray-400 cursor-move me-2"
            ),
            rx.el.div(
                rx.icon(
                    get_type_icon(item["type"]),
                    class_name=rx.cond(
                        item["type"] == "expense",
                        "h-5 w-5 text-blue-600 dark:text-blue-400",
                        rx.cond(
                            item["type"] == "debt",
                            "h-5 w-5 text-red-600 dark:text-red-400",
                            rx.cond(
                                item["type"] == "saving",
                                "h-5 w-5 text-purple-600 dark:text-purple-400",
                                "h-5 w-5 text-orange-600 dark:text-orange-400",
                            ),
                        ),
                    ),
                ),
                class_name=rx.cond(
                    item["type"] == "expense",
                    "p-2 rounded-lg bg-blue-50 dark:bg-blue-900/20",
                    rx.cond(
                        item["type"] == "debt",
                        "p-2 rounded-lg bg-red-50 dark:bg-red-900/20",
                        rx.cond(
                            item["type"] == "saving",
                            "p-2 rounded-lg bg-purple-50 dark:bg-purple-900/20",
                            "p-2 rounded-lg bg-orange-50 dark:bg-orange-900/20",
                        ),
                    ),
                ),
            ),
            class_name="flex items-center",
        ),
        rx.el.div(
            rx.el.h3(
                item["name"], class_name="font-semibold text-gray-900 dark:text-white"
            ),
            rx.el.div(
                rx.el.span(
                    SettingsState.tr[item["period"].to_string()],
                    class_name="text-xs px-2 py-0.5 rounded bg-gray-100 dark:bg-gray-700 text-gray-600 dark:text-gray-400 me-2",
                ),
                rx.el.span(
                    item["notes"],
                    class_name="text-sm text-gray-500 dark:text-gray-400 truncate max-w-[150px] md:max-w-xs",
                ),
                class_name="flex items-center mt-1",
            ),
            class_name="flex-1 mx-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    item["amount"].to_string(),
                    class_name="text-lg font-bold text-gray-900 dark:text-white",
                ),
                rx.el.span(
                    f" {UserState.currency_symbol}",
                    class_name="text-xs text-gray-500 ms-1",
                ),
                class_name="text-end",
            ),
            rx.cond(
                item.get("due_date"),
                rx.el.div(
                    rx.icon("calendar", class_name="h-3 w-3 me-1 text-red-500"),
                    rx.el.span(
                        item["due_date"].to_string(),
                        class_name="text-xs text-red-500 font-medium",
                    ),
                    class_name="flex items-center justify-end mb-1",
                ),
            ),
            rx.el.div(
                rx.el.button(
                    rx.icon("pencil", class_name="h-4 w-4"),
                    on_click=lambda: ItemsState.open_edit_dialog(item),
                    class_name="p-2 text-gray-400 hover:text-indigo-600 transition-colors",
                ),
                rx.el.button(
                    rx.icon("trash-2", class_name="h-4 w-4"),
                    on_click=lambda: ItemsState.delete_item(item["id"]),
                    class_name="p-2 text-gray-400 hover:text-red-600 transition-colors",
                ),
                class_name="flex items-center justify-end gap-1",
            ),
            class_name="flex flex-col items-end gap-1",
        ),
        class_name=rx.cond(
            drop_params.is_over,
            "flex items-center p-4 bg-indigo-50 dark:bg-indigo-900/30 rounded-2xl border-2 border-indigo-500 transition-all",
            "flex items-center p-4 bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700 shadow-sm hover:shadow-md transition-all",
        ),
    )
    return rxe.dnd.draggable(
        rxe.dnd.drop_target(
            card_content,
            accept=["item"],
            on_drop=lambda dropped_data: ItemsState.reorder_items_drag(
                dropped_data["id"], item["id"]
            ),
            key=item["id"].to_string() + "_drop",
        ),
        type="item",
        item={"id": item["id"].to_string()},
        key=item["id"].to_string() + "_drag",
    )


def items_list() -> rx.Component:
    return rx.el.div(
        rx.cond(
            ItemsState.filtered_items.length() > 0,
            rx.el.div(
                rx.foreach(
                    ItemsState.filtered_items,
                    lambda item: draggable_item_row(item=item, key=item["id"]),
                ),
                class_name="space-y-3",
            ),
            rx.el.div(
                rx.icon(
                    "clipboard-list",
                    class_name="h-12 w-12 text-gray-300 dark:text-gray-600 mb-3",
                ),
                rx.el.p(
                    SettingsState.tr["no_items"],
                    class_name="text-gray-500 dark:text-gray-400 font-medium",
                ),
                class_name="flex flex-col items-center justify-center py-12 bg-gray-50 dark:bg-gray-800/50 rounded-2xl border-2 border-dashed border-gray-200 dark:border-gray-700",
            ),
        ),
        class_name="w-full",
    )


def items_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    SettingsState.tr["items"],
                    class_name="text-2xl font-bold text-gray-900 dark:text-white",
                ),
                rx.el.button(
                    rx.icon("plus", class_name="h-5 w-5 me-2"),
                    SettingsState.tr["add_item"],
                    on_click=ItemsState.open_add_dialog,
                    class_name="flex items-center px-4 py-2 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl font-medium transition-colors shadow-sm",
                ),
                class_name="flex items-center justify-between mb-6",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "search",
                        class_name="absolute start-3 top-1/2 -translate-y-1/2 h-4 w-4 text-gray-400",
                    ),
                    rx.el.input(
                        placeholder=SettingsState.tr["search_items"],
                        on_change=ItemsState.set_search_query,
                        class_name="w-full ps-10 pe-4 py-2 rounded-xl bg-white dark:bg-gray-800 border border-gray-200 dark:border-gray-700 focus:ring-2 focus:ring-indigo-500 text-sm",
                    ),
                    class_name="relative flex-1 md:max-w-xs",
                ),
                rx.el.div(
                    filter_pill(SettingsState.tr["filter_all"], "all"),
                    filter_pill(SettingsState.tr["filter_expenses"], "expense"),
                    filter_pill(SettingsState.tr["filter_debts"], "debt"),
                    filter_pill(SettingsState.tr["filter_savings"], "saving"),
                    filter_pill(SettingsState.tr["filter_past_due"], "past_due"),
                    class_name="flex items-center gap-2 overflow-x-auto pb-2 md:pb-0 no-scrollbar",
                ),
                class_name="flex flex-col md:flex-row md:items-center gap-4 mb-6",
            ),
            class_name="mb-2",
        ),
        items_list(),
        item_dialog(),
        class_name="animate-fade-in max-w-5xl mx-auto",
    )