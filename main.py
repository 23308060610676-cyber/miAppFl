import flet as ft

def main(page: ft.Page):
    page.title = "Calculadora con Slider"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    numero = ft.TextField(label="Número base", width=200)
    texto_porcentaje = ft.Text("Porcentaje: 13%")
    resultado = ft.Text(size=20)

    def calcular(e):
        try:
            num = float(numero.value)
            porc = slider.value
            res = num * porc / 100
            texto_porcentaje.value = f"Porcentaje: {porc:.0f}%"
            resultado.value = f"Resultado: {res:.2f}"
        except:
            resultado.value = "Ingresa un número válido"

        page.update()

    slider = ft.Slider(
        min=0,
        max=100,
        divisions=100,  
        value=13,
        on_change=calcular,
    )

    page.add(
        numero,
        texto_porcentaje,
        slider,
        resultado
    )

ft.app(target=main)