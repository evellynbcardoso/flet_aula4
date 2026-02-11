import flet as ft

def main(page:ft.Page):
    page.bgcolor="purple"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER 
    def mostrar_mensagem(e):
        page.add(ft.Text("Minha banda é a melhor de todas !!",color="white"))
    page.add(
        ft.Text("Olá, Meu nome é Julie e eu tenho uma banda, conposta por " \
        "eu e 3 fantasmas!",
        color="white"),
        ft.Image(
            src="images/julie2.webp",
            height=200
        ),
        ft.Button(
            content="Clique aqui!",
            on_click=mostrar_mensagem
        )
    )

ft.app(main)