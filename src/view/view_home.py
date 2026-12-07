import flet as ft
from src.model.m_tarefa import Tarefa

class HomeView(ft.View):
    def __init__(self, page:ft.Page):
        super().__init__()
        self.horizontal_alignment = ft.MainAxisAlignment.CENTER
        self.pagina = page
        self.route = '/home'
        self.padding = 0

        self.dados_usuario = page.session.store.get("usuario_logado")
        

        # Paleta de Cores "Finapp"
        # // --- Cores Principais e Estrutura ---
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

        self.CORES = CORES.copy()

        self.bgcolor = CORES["bg_main"]

        txt_titulo = ft.Text(value='O que fazer no Prioriza?', size=24, color=CORES['brand_hover'], weight=ft.FontWeight.BOLD)

        txt_sobrenos = ft.Text(spans=[ft.TextSpan(text="Foque no que realmente importa e mantenha sua rotina sob controle.\n",style=ft.TextStyle(weight=ft.FontWeight.BOLD)),

            ft.TextSpan(text="\nNo Prioriza, você centraliza suas atividades diárias de forma simples e visual. Cadastre suas pendências, classifique cada tarefa por nível de prioridade ("), 
            ft.TextSpan(text="Alta", style=ft.TextStyle(color=CORES['prio_alta_text'], weight='bold')), 
            ft.TextSpan(text=", ", style=ft.TextStyle(color=CORES["text_primary"])), 
            ft.TextSpan(text="Média", style=ft.TextStyle(color=CORES['prio_media_text'], weight='bold')), 
            ft.TextSpan(text=" ou ", style=ft.TextStyle(color=CORES["text_primary"])), 
            ft.TextSpan(text="Baixa", style=ft.TextStyle(color=CORES['prio_baixa_text'], weight='bold')), 
            ft.TextSpan(text=") defina prazos de entrega e utilize os filtros para visualizar rapidamente o que ainda precisa ser feito ou o que já foi concluído.", style=ft.TextStyle(color='#'))], 
                                text_align=ft.TextAlign.CENTER,
                                size=14,
                                color=CORES['text_primary'],)
        
        logo = ft.Image(src=r"src\img\logo.png", width=500)

        divisao = ft.Divider(color=CORES['brand_hover'], height=20)
        juncao = ft.Column(controls=[logo, txt_titulo, divisao, txt_sobrenos], 
                           horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                           alignment='center')
        
        sobrenos = ft.Container(content=juncao, 
                                width=800,
                                height=600,
                                bgcolor=CORES['bg_surface'], 
                                padding=30, border_radius=20, 
                                border=ft.Border.all(color=CORES['border']),
                                shadow=ft.BoxShadow(
                                        blur_radius=20,
                                        color="#1A000000",
                                        offset=ft.Offset(0, 5)
                                    ))

        btn_tutorial = ft.Button(content=ft.Text(f'Olá {self.dados_usuario['login']}! Quer um pequeno tutorial?', size=16),
                                 bgcolor=CORES['bg_surface'],
                                 color=CORES['brand_primary'],
                                 on_click=self.abrir_popup)

        oluna = ft.Column(controls=[sobrenos, btn_tutorial], expand=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER, alignment=ft.CrossAxisAlignment.CENTER)
        
        self.controls = [oluna]

    # Função para abrir as instruções
    def abrir_popup(self, e):
        popup = ft.AlertDialog(title=ft.Text('Como usar o Prioriza?', color=self.CORES['text_primary'], text_align='center'),
                               content=ft.Row(alignment=ft.CrossAxisAlignment.CENTER, height=300,
                                                 controls=[
                                                    ft.Image(src='src/img/mascote.png', width=200),
                                                    ft.Column(alignment='center',
                                                        controls=[ft.Text('1 - Cadastre suas tarefas com descrição e prazo.', color=self.CORES['text_primary'], size=16),
                                                                        ft.Text('2 - Defina o nível de prioridade (Alta, Média ou Baixa).', color=self.CORES['prio_alta_text'], size=16),
                                                                        ft.Text('3 - Filtre suas pendências para focar no que importa.', color=self.CORES['prio_media_text'], size=16),
                                                                        ft.Text('4 - Conclua suas atividades e acompanhe seu progresso.', color=self.CORES['prio_baixa_text'], size=16) ])
                                                    ] ),
                                                    )
                                                 
        self.page.show_dialog(popup)




    # Função para fechar as instruções
    def fechar_popup(self, popup):
        self.page.pop_dialog()