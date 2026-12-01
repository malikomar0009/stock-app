import flet as ft
import requests

DATA_URL = "https://raw.githubusercontent.com/malikomar0009/stock-bot/main/data.json"


def main(page: ft.Page):
    page.title = "NVDA & ANT Tracker"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 20
    page.scroll = ft.ScrollMode.AUTO

    status_text = ft.Text("Tap Refresh to load data", size=12, color=ft.Colors.GREY_400)
    ai_box = ft.Text("", size=14)
    stock_column = ft.Column(spacing=10)
    news_column = ft.Column(spacing=8)

    def load_data(e=None):
        status_text.value = "Fetching latest data..."
        page.update()

        try:
            res = requests.get(DATA_URL, timeout=15)
            res.raise_for_status()
            data = res.json()

            status_text.value = f"Last updated: {data.get('updated_at', 'Unknown')}"
            ai_box.value = data.get("ai_summary", "No summary yet.")
            stock_column.controls.clear()
            news_column.controls.clear()

            for s in data.get("stocks", []):
                color = ft.Colors.GREEN_400 if s["hour_change"] >= 0 else ft.Colors.RED_400
                stock_column.controls.append(
                    ft.Container(
                        bgcolor=ft.Colors.GREY_900,
                        padding=15,
                        border_radius=12,
                        content=ft.Column([
                            ft.Text(f"{s['ticker']}  •  ${s['price']:.2f}", size=24, weight=ft.FontWeight.BOLD),
                            ft.Text(
                                f"1h: {s['hour_change']:+.2f}%   |   24h: {s['day_change']:+.2f}%",
                                color=color,
                                size=14,
                            ),
                        ]),
                    )
                )

            for item in data.get("news", []):
                news_column.controls.append(
                    ft.TextButton(
                        text=f"• {item['title']}",
                        on_click=lambda _, url=item["link"]: page.launch_url(url),
                    )
                )
        except Exception as ex:
            status_text.value = f"Error: {ex}"

        page.update()

    page.add(
        ft.Row([
            ft.Text("📈 Market Feed", size=26, weight=ft.FontWeight.BOLD),
            ft.IconButton(icon=ft.Icons.REFRESH, on_click=load_data),
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        status_text,
        ft.Divider(),
        stock_column,
        ft.Container(
            bgcolor=ft.Colors.BLUE_GREY_900,
            padding=15,
            border_radius=12,
            content=ft.Column([
                ft.Text("🤖 AI Summary", size=16, weight=ft.FontWeight.BOLD),
                ai_box,
            ]),
        ),
        ft.Text("📰 Headlines", size=18, weight=ft.FontWeight.BOLD),
        news_column,
    )

    load_data()


ft.app(target=main)
