import flet as ft

def main(page: ft.Page):
    page.title = "Agencia de Vehículos"
    page.scroll = ft.ScrollMode.AUTO

    # Diccionario de categorías con marcas y vehículos
    vehiculos = {
        "Carros": {
            "Toyota": [("Corolla", 125000, "Sedán compacto, confiable y eficiente"),
                       ("Hilux", 220000, "Pickup resistente, ideal para trabajo pesado")],
            "Honda": [("Civic", 135000, "Sedán deportivo y moderno"),
                      ("CR-V", 240000, "SUV familiar con gran espacio")],
        },
        "Motos": {
            "Yamaha": [("FZ25", 15000, "Moto urbana de 250cc, eficiente y ágil"),
                       ("SZ150", 5000, "Modelo económico y de bajo consumo")],
            "Suzuki": [("GN125", 4000, "Moto clásica de 125cc, ideal para ciudad")],
        },
        "Barcos": {
            "Yamaha": [("WaveRunner VX", 12000, "Moto acuática versátil y rápida")],
            "Bayliner": [("Element E18", 25000, "Lancha deportiva con gran capacidad")],
        }
    }

    carrito = []
    clientes = []

    # ----------------- CONTROLES -----------------
    grid_carrito = ft.Column()
    total_text = ft.Text("Total: Q0.00", size=16, weight="bold")

    metodo_pago = ft.Dropdown(
        label="Método de Pago",
        options=[
            ft.dropdown.Option("Efectivo"),
            ft.dropdown.Option("Tarjeta"),
            ft.dropdown.Option("Transferencia"),
        ],
        value="Efectivo",
        width=200,
    )

    info_text = ft.Text("", size=14, italic=True, color=ft.Colors.GREY_700)

    # ----------------- FUNCIONES -----------------
    def actualizar_carrito():
        grid_carrito.controls.clear()
        for i, (categoria, marca, nombre, precio, descripcion, dias) in enumerate(carrito):
            precio_total_item = precio * dias
            dias_field = ft.TextField(
                value=str(dias),
                label="Días",
                width=80,
                on_change=lambda e, idx=i: actualizar_dias(idx, e.control.value)
            )

            grid_carrito.controls.append(
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(f"{categoria} - {marca}", size=12, weight="bold", color=ft.Colors.BLUE),
                            ft.Text(nombre, weight="bold", size=14),
                            ft.Text(f"Precio base: Q{precio:.2f}", size=12),
                            ft.Row([
                                dias_field,
                                ft.Text(f"Subtotal: Q{precio_total_item:.2f}", size=12, weight="bold")
                            ]),
                            ft.Row([
                                ft.TextButton("❌ Quitar", on_click=lambda e, idx=i: quitar_del_carrito(idx)),
                                ft.TextButton("ℹ️ Info", on_click=lambda e, d=descripcion: mostrar_info(d)),
                            ])
                        ],
                        alignment="center",
                        horizontal_alignment="center",
                    ),
                    bgcolor=ft.Colors.BLUE_50,
                    padding=10,
                    border_radius=10,
                )
            )

        total_text.value = f"Total: Q{sum(p[3] * p[5] for p in carrito):.2f}"
        page.update()

    def actualizar_dias(idx, value):
        try:
            dias = int(value)
            if dias < 1:
                dias = 1
        except:
            dias = 1
        categoria, marca, nombre, precio, descripcion, _ = carrito[idx]
        carrito[idx] = (categoria, marca, nombre, precio, descripcion, dias)
        actualizar_carrito()

    def agregar_al_carrito(categoria, marca, nombre, precio, descripcion):
        carrito.append((categoria, marca, nombre, precio, descripcion, 1))  # 1 día por defecto
        actualizar_carrito()

    def quitar_del_carrito(idx):
        carrito.pop(idx)
        actualizar_carrito()

    def mostrar_info(descripcion):
        info_text.value = f"ℹ️ {descripcion}"
        page.update()

    # ----------------- CREAR TABS DE CATEGORÍAS -----------------
    categoria_tabs = []

    for categoria, marcas in vehiculos.items():
        grid = ft.GridView(
            expand=True,
            runs_count=4,
            max_extent=220,
            spacing=10,
            run_spacing=10,
        )
        for marca, items in marcas.items():
            for nombre, precio, descripcion in items:
                grid.controls.append(
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text(f"{marca}", size=12, weight="bold", color=ft.Colors.BLUE),
                                ft.Text(nombre, weight="bold", size=14),
                                ft.Text(f"Precio por día: Q{precio:.2f}", size=12),
                                ft.Row([
                                    ft.ElevatedButton(
                                        "Agregar 🛒",
                                        on_click=lambda e, c=categoria, m=marca, n=nombre, p=precio, d=descripcion: agregar_al_carrito(c, m, n, p, d)
                                    ),
                                    ft.TextButton("ℹ️ Info", on_click=lambda e, d=descripcion: mostrar_info(d)),
                                ])
                            ],
                            alignment="center",
                            horizontal_alignment="center",
                        ),
                        bgcolor=ft.Colors.GREY_100,
                        padding=10,
                        border_radius=10,
                    )
                )

        categoria_tabs.append(
            ft.Tab(
                text=f"🚗 {categoria}" if categoria == "Carros" else ("🏍️ Motos" if categoria == "Motos" else "⛵ Barcos"),
                content=ft.Column(
                    [
                        ft.Text(f"Catálogo de {categoria}", size=22, weight="bold"),
                        grid
                    ],
                    scroll=ft.ScrollMode.AUTO
                )
            )
        )

    # ----------------- TAB CARRITO -----------------
    carrito_tab = ft.Tab(
        text="🛒 Carrito",
        content=ft.Column(
            [
                ft.Text("Carrito de Compras", size=20, weight="bold"),
                grid_carrito,
                total_text,
                metodo_pago,
                ft.Text("Información del vehículo:", size=16, weight="bold"),
                info_text,
            ],
            scroll=ft.ScrollMode.AUTO,
        )
    )

    # ----------------- TAB REGISTRO -----------------
    nombre_field = ft.TextField(label="Nombre")
    correo_field = ft.TextField(label="Correo")
    numero_field = ft.TextField(label="Número de teléfono")
    dpi_field = ft.TextField(label="DPI de Guatemala", max_length=13)

    def registrar_cliente(e):
        if nombre_field.value and correo_field.value and numero_field.value and dpi_field.value:
            clientes.append({
                "nombre": nombre_field.value,
                "correo": correo_field.value,
                "numero": numero_field.value,
                "dpi": dpi_field.value
            })
            page.snack_bar = ft.SnackBar(ft.Text(f"✅ Cliente {nombre_field.value} registrado."))
            page.snack_bar.open = True
            nombre_field.value = correo_field.value = numero_field.value = dpi_field.value = ""
            page.update()
        else:
            page.snack_bar = ft.SnackBar(ft.Text("⚠️ Completa todos los campos."))
            page.snack_bar.open = True
            page.update()

    registro_tab = ft.Tab(
        text="👤 Registro",
        content=ft.Column(
            [
                ft.Text("Registro de Cliente", size=20, weight="bold"),
                nombre_field,
                correo_field,
                numero_field,
                dpi_field,
                ft.ElevatedButton("Registrar", on_click=registrar_cliente)
            ],
            scroll=ft.ScrollMode.AUTO,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )

    # ----------------- AGREGAR TABS A LA INTERFAZ -----------------
    tabs_control = ft.Tabs(
        selected_index=0,
        animation_duration=300,
        tabs=categoria_tabs + [carrito_tab, registro_tab],
        expand=1,
    )

    page.add(tabs_control)

ft.app(target=main)