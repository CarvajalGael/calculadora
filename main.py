import flet as ft

def main(page: ft.Page):
    page.title = "Propinas"
    page.window_width = 500
    page.window_height = 400
    page.vertical_alignment = ft.MainAxisAlignment.START

    monto_input = ft.TextField(
        label="Escriba el monto a pagar",
        value="450",
        width=250,
        keyboard_type=ft.KeyboardType.NUMBER
    )

    porcentaje_text = ft.Text("Propina: 5%", size=18)
    resultado_text = ft.Text("", size=18, weight=ft.FontWeight.BOLD)

    def calcular(e):
        try:
            monto = float(monto_input.value)
            porcentaje = slider.value

            propina = monto * porcentaje / 100
            total = monto + propina

            porcentaje_text.value = f"Propina: {int(porcentaje)}%"
            resultado_text.value = f"Propina: ${propina:.2f}   |   Total: ${total:.2f}"

            page.update()
        except:
            resultado_text.value = "Ingrese un número válido"
            page.update()

    slider = ft.Slider(
        min=0,
        max=30,
        divisions=6,
        value=5,
        on_change=calcular
    )

    page.add(
        ft.Column(
            [
                monto_input,
                porcentaje_text,
                slider,
                resultado_text
            ],
            spacing=20
        )
    )

ft.app(target=main)