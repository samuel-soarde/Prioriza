import flet as ft
import os

from src.view.view_login import LoginView
from src.view.view_cadastro import CadastroView
from src.view.view_home import HomeView
from src.view.view_tarefas import TarefaView

def main(page:ft.Page):
    # script_dir = os.path.dirname(os.path.abspath(__file__))
    # icone_path = os.path.join(script_dir, "src", "img", "icone.ico")
    # page.window.icon = icone_path
    # page.update()

    CORES = {
            "bg_main": "#F8FAFC",
            "bg_surface": "#FFFFFF",
            "border": "#E2E8F0",
            "text_primary": "#0F172A",
            "text_secondary": "#64748B",
            "brand_primary": "#2563EB",
            "brand_hover": "#1D4ED8",
            "brand_soft": "#EFF6FF",
            "prio_alta_text": "#DC2626",
            "prio_alta_bg": "#FEE2E2",
            "prio_media_text": "#D97706",
            "prio_media_bg": "#FEF3C7",
            "prio_baixa_text": "#0284C7",
            "prio_baixa_bg": "#E0F2FE",
            "status_concluida_text": "#16A34A",
            "status_concluida_bg": "#DCFCE7",
            "status_pendente_text": "#475569",
            "status_pendente_bg": "#F1F5F9",
        }


    def navegacao(e):
        indice = e.control.selected_index

        if indice == 0:
            page.navigate("/home")

        if indice == 1:
            page.navigate("/tarefas")

        if indice == 2:
            page.navigate("/login")


    nav_bar = ft.NavigationBar(
        on_change=navegacao,
        selected_index=0,
        bgcolor=CORES['bg_surface'],
        destinations=[
            ft.NavigationBarDestination(
                icon=ft.Icons.HOME_OUTLINED,
                selected_icon=ft.Icons.HOME,
                label="Início",
            ),
            ft.NavigationBarDestination(
                icon=ft.Icons.ASSIGNMENT_ADD,
                selected_icon=ft.Icons.ASSIGNMENT_ADD,
                label="Tarefas",
            ),

            ft.NavigationBarDestination(
                icon=ft.Icons.EXIT_TO_APP,
                label="Sair",
            ),
        ],
    )
    
    page.window.maximized = True

    def roteamento(e=None):
        page.views.clear()
        if page.route == "/cadastro":
            cadastro_view = CadastroView(page)
            page.views.append(cadastro_view)

        elif page.route == "/login":
            login_view = LoginView(page)
            page.views.append(login_view)

        elif page.route == "/home":
            home_view = HomeView(page)
            home_view.navigation_bar = nav_bar
            page.views.append(home_view)

        elif page.route == '/tarefas':
            tarefa_view = TarefaView(page)
            page.views.append(tarefa_view)
            tarefa_view.navigation_bar = nav_bar

        page.update()

    page.on_route_change = roteamento
    roteamento()
    page.views.append(LoginView(page))
    
    page.theme_mode = ft.ThemeMode.LIGHT
    page.title = "Prioriza"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER


ft.run(main)