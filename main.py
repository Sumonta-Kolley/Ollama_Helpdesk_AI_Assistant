import asyncio
import flet as ft

from config import APP_NAME
from database import initialize_database
from ai_agent import chat_with_agent


def main(page: ft.Page):

    page.title = APP_NAME
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20
    page.window.width = 900
    page.window.height = 750
    page.bgcolor = "#F4F6F9"

    chat_history = []

    chat_column = ft.Column(
        expand=True,
        spacing=12,
        scroll=ft.ScrollMode.AUTO,
        auto_scroll=True,
    )

    message_input = ft.TextField(
        hint_text="Ask about your laptop or IT support...",
        expand=True,
        multiline=True,
        min_lines=1,
        max_lines=4,
        border_radius=12,
        filled=True,
        bgcolor="white",
    )

    loading_indicator = ft.ProgressRing(visible=False, width=20, height=20)

    def add_message(message: str, is_user: bool = False):

        bubble = ft.Container(
            content=ft.Column(
                [
                    ft.Text(
                        "You" if is_user else "Helpdesk AI",
                        weight=ft.FontWeight.BOLD,
                        size=12,
                        color="#FFFFFF",
                    ),
                    ft.Text(message, color="#FFFFFF", selectable=True, size=14),
                ],
                spacing=5,
            ),
            padding=15,
            border_radius=12,
            bgcolor="#2563EB" if is_user else "#334155",
            width=650,
        )

        chat_column.controls.append(
            ft.Row(
                [bubble],
                alignment=(
                    ft.MainAxisAlignment.END if is_user else ft.MainAxisAlignment.START
                ),
            )
        )

        page.update()

    async def send_message(e=None):

        user_message = (message_input.value or "").strip()

        if not user_message:
            return

        add_message(user_message, is_user=True)
        chat_history.append({"role": "user", "content": user_message})

        message_input.value = ""
        message_input.disabled = True
        loading_indicator.visible = True
        page.update()

        try:
            answer = await asyncio.to_thread(chat_with_agent, chat_history.copy())
            chat_history.append({"role": "assistant", "content": answer})
            add_message(answer, is_user=False)

        except Exception as error:
            add_message(
                "Unable to connect to the AI service.\n\n"
                f"Error: {str(error)}\n\n"
                "Please check whether Ollama is running.",
                is_user=False,
            )

        finally:
            message_input.disabled = False
            loading_indicator.visible = False
            page.update()
            await message_input.focus()

    def clear_chat(e):
        chat_history.clear()
        chat_column.controls.clear()
        add_message(
            "Hello! I am your IT Helpdesk AI Assistant. How can I help you today?",
            is_user=False,
        )

    header = ft.Container(
        content=ft.Row(
            [
                ft.Column(
                    [
                        ft.Text(
                            "IT Helpdesk AI Assistant",
                            size=23,
                            weight=ft.FontWeight.BOLD,
                            color="#FFFFFF",
                        ),
                        ft.Text(
                            "Powered by Ollama and Llama 3.1",
                            size=13,
                            color="#CBD5E1",
                        ),
                    ],
                    spacing=3,
                    expand=True,
                ),
                ft.IconButton(
                    icon=ft.Icons.DELETE_OUTLINE,
                    icon_color="white",
                    tooltip="Clear conversation",
                    on_click=clear_chat,
                ),
            ]
        ),
        padding=18,
        bgcolor="#1E293B",
        border_radius=12,
    )

    input_area = ft.Row(
        [
            message_input,
            ft.IconButton(
                icon=ft.Icons.SEND_ROUNDED,
                icon_color="#FFFFFF",
                bgcolor="#2563EB",
                tooltip="Send message",
                on_click=send_message,
            ),
            loading_indicator,
        ],
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    page.add(
        ft.Column(
            [
                header,
                ft.Container(
                    content=chat_column,
                    expand=True,
                    padding=15,
                    bgcolor="#FFFFFF",
                    border_radius=12,
                ),
                input_area,
            ],
            expand=True,
            spacing=15,
        )
    )

    add_message(
        "Hello! Welcome to IT Helpdesk.\n\n"
        "I can help you with:\n"
        "1. Checking laptop details\n"
        "2. Creating support tickets\n"
        "3. Checking existing ticket status\n\n"
        "Please tell me what you need.",
        is_user=False,
    )


if __name__ == "__main__":
    initialize_database()
    ft.run(main)
