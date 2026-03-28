import flet as ft

def main(page: ft.Page):
    page.title = "AutoSync"
    page.window_width = 380
    page.window_height = 750
    page.padding = 0
    page.bgcolor = "#0F172A" 
    
    def create_product_card(name, price, img_url, bg_color):
        return ft.Container(
            width=160,
            bgcolor="#1E293B",
            border_radius=25,
            padding=15,
            shadow=ft.BoxShadow(blur_radius=20, color=ft.Colors.BLACK54),
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        height=100,
                        width=100,
                        border_radius=50,
                        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                        content=ft.Image(src=img_url, fit=ft.BoxFit.COVER),
                    ),
                    ft.Text(name, weight=ft.FontWeight.BOLD, size=14, color=ft.Colors.WHITE, text_align=ft.TextAlign.CENTER),
                    ft.Text(price, color="#FACC15", size=13),
                ]
            )
        )

    def home_view():
        return ft.View(
            route="/",
            padding=0,
            controls=[
                ft.Container(
                    expand=True,
                    content=ft.Container(
                        margin=ft.margin.only(left=20, right=20, top=60, bottom=40),
                        bgcolor="#111827",
                        border_radius=40,
                        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                        content=ft.Column(
                            scroll=ft.ScrollMode.AUTO,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Container(
                                    height=350,
                                    image=ft.DecorationImage(
                                        src="https://images.unsplash.com/photo-1502877338535-766e1452684a",
                                        fit=ft.BoxFit.COVER,
                                    ),
                                    border_radius=ft.border_radius.only(bottom_left=80, bottom_right=80),
                                ),
                                ft.Container(
                                    padding=30,
                                    content=ft.Column(
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                        controls=[
                                            ft.Text("Luxury Car Experience", size=26, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE, text_align=ft.TextAlign.CENTER),
                                            ft.Text("Buy, Sell & Explore Premium Cars", size=14, color=ft.Colors.GREY_400, text_align=ft.TextAlign.CENTER),
                                            ft.Container(height=20),
                                            ft.ElevatedButton(
                                                "GET STARTED",
                                                bgcolor="#FACC15",
                                                color=ft.Colors.BLACK,
                                                on_click=lambda _: navigate_to("/dashboard")
                                            ),
                                        ],
                                    ),
                                ),
                            ],
                        ),
                    ),
                )
            ],
        )

    def dashboard_view():
        main_content = ft.Container(
            expand=True,
            padding=20,
            content=ft.Column(
                scroll=ft.ScrollMode.AUTO,
                controls=[
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Icon(ft.Icons.GRID_VIEW_ROUNDED, color=ft.Colors.WHITE),
                            ft.Text("AUTO SYNC", weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE, size=18),
                            ft.Icon(ft.Icons.SEARCH, color=ft.Colors.WHITE),
                        ]
                    ),
                    ft.Container(height=20),
                    ft.Container(
                        height=140,
                        bgcolor="#FACC15",
                        border_radius=20,
                        padding=20,
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Column([
                                    ft.Text("Find Your Dream Car", weight=ft.FontWeight.BOLD, size=18),
                                    ft.ElevatedButton("EXPLORE", bgcolor="#000000", color=ft.Colors.WHITE, on_click=lambda _: navigate_to("/store"))
                                ]),
                                ft.Icon(ft.Icons.DIRECTIONS_CAR, size=80, color=ft.Colors.BLACK)
                            ]
                        )
                    ),
                    ft.Container(height=20),
                    ft.Row([ft.Text("Luxury Cars", weight=ft.FontWeight.BOLD, size=18, color=ft.Colors.WHITE)],
                           alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    ft.Row(
                        scroll=ft.ScrollMode.AUTO,
                        controls=[
                            create_product_card("Lamborghini", "$450,000", "https://images.unsplash.com/photo-1549924231-f129b911e442", None),
                            create_product_card("Ferrari", "$380,000", "https://images.unsplash.com/photo-1503376780353-7e6692767b70", None),
                            create_product_card("Rolls Royce", "$520,000", "https://images.unsplash.com/photo-1511919884226-fd3cad34687c", None),
                             create_product_card("Lamborghini", "$450,000", "https://images.unsplash.com/photo-1549924231-f129b911e442", None),
                            create_product_card("Ferrari", "$380,000", "https://images.unsplash.com/photo-1503376780353-7e6692767b70", None),
                            create_product_card("Rolls Royce", "$520,000", "https://images.unsplash.com/photo-1511919884226-fd3cad34687c", None),
                        ]
                    ),
                ]
            )
        )

        return ft.View(
            route="/dashboard",
            padding=0,
            controls=[main_content]
        )

    def store_view():
        products = [
            ("Bugatti Chiron", "$3M", "https://images.unsplash.com/photo-1544636331-e26879cd4d9b"),
            ("Porsche 911", "$120K", "https://images.unsplash.com/photo-1503736334956-4c8f8e92946d"),
            ("BMW M4", "$80K", "https://images.unsplash.com/photo-1555215695-3004980ad54e"),
            ("Audi R8", "$170K", "https://images.unsplash.com/photo-1519681393784-d120267933ba"),
            ("Bugatti Chiron", "$3M", "https://images.unsplash.com/photo-1544636331-e26879cd4d9b"),
            ("Porsche 911", "$120K", "https://images.unsplash.com/photo-1503736334956-4c8f8e92946d"),
            ("BMW M4", "$80K", "https://images.unsplash.com/photo-1555215695-3004980ad54e"),
            ("Audi R8", "$170K", "https://images.unsplash.com/photo-1519681393784-d120267933ba"),
            ("Bugatti Chiron", "$3M", "https://images.unsplash.com/photo-1544636331-e26879cd4d9b"),
            ("Porsche 911", "$120K", "https://images.unsplash.com/photo-1503736334956-4c8f8e92946d"),
            ("BMW M4", "$80K", "https://images.unsplash.com/photo-1555215695-3004980ad54e"),
            ("Audi R8", "$170K", "https://images.unsplash.com/photo-1519681393784-d120267933ba"),
        ]

        grid = ft.ResponsiveRow(
            spacing=15,
            run_spacing=15,
            controls=[
                ft.Container(
                    col={"xs": 6},
                    bgcolor="#1E293B",
                    border_radius=20,
                    padding=10,
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Container(
                                height=80,
                                width=80,
                                border_radius=40,
                                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                                content=ft.Image(src=img_url, fit=ft.BoxFit.COVER),
                            ),
                            ft.Text(name, size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE, text_align="center"),
                            ft.Text(price, size=11, color="#FACC15"),
                        ],
                    ),
                ) for name, price, img_url in products
            ],
        )

        return ft.View(
            route="/store",
            padding=0,
            controls=[
                ft.Container(
                    expand=True,
                    bgcolor="#0F172A",
                    content=ft.Column(
                        scroll=ft.ScrollMode.AUTO,
                        controls=[
                            ft.Container(
                                bgcolor="#FACC15",
                                padding=20,
                                border_radius=ft.border_radius.only(bottom_left=30, bottom_right=30),
                                content=ft.Row(
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                    controls=[
                                        ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda _: navigate_to("/dashboard")),
                                        ft.Text("Luxury Garage", size=22, weight=ft.FontWeight.BOLD),
                                        ft.Icon(ft.Icons.STAR),
                                    ],
                                ),
                            ),
                            ft.Container(content=grid, padding=20),
                        ],
                    ),
                )
            ],
        )

    def route_change(e):
        page.views.clear()
        if page.route == "/":
            page.views.append(home_view())
        elif page.route == "/dashboard":
            page.views.append(dashboard_view())
        elif page.route == "/store":
            page.views.append(store_view())
        page.update()

    def navigate_to(route_path):
        page.route = route_path
        page.on_route_change(None)

    page.on_route_change = route_change
    navigate_to("/")

ft.run(main)
