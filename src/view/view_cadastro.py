import flet as ft
import asyncio
from src.model.m_usuario import Usuario



# from src.model.usuario import Usuario

class CadastroView(ft.View):
    def __init__(self, page:ft.Page):
        super().__init__()

        self.route = '/cadastro'

        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        # Paleta de Cores "Finapp"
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

        async def ir_para_login():
            await page.push_route("/login")

        async def mudar_cores():
            await asyncio.sleep(1.5)
            con_inicio.bgcolor = CORES['bg_surface']
            campo_usuario.border_color = CORES['brand_primary']
            campo_senha.border_color = CORES['brand_primary']
            btn_cadastrar.color = CORES['brand_primary']
            btn_cadastrar.color = CORES['brand_primary']
            self.update()

        def cadastrar():
            usuario = campo_usuario.value
            senha = campo_senha.value
            verificacao = False

            if not (usuario == "" or senha == ""):
                verificacao = Usuario.cadastrar(usuario, senha)

            if verificacao:
                con_inicio.bgcolor = CORES["status_concluida_bg"]
                snack = ft.SnackBar(content=ft.Text(value='Cadastro efetuado com sucesso.',
                                                    color=CORES['text_primary'],
                                                    text_align= ft.TextAlign.CENTER,
                                                    weight=ft.FontWeight.BOLD),
                                    bgcolor=CORES["status_concluida_bg"],
                                    duration=1050,
                                    )
            else:
                con_inicio.bgcolor = "#FCE8E6"
                campo_usuario.border_color = "#E53935"
                campo_senha.border_color = "#E53935"
                btn_cadastrar.color = "#E53935"
                btn_cadastrar.color = "#E53935"
                snack = ft.SnackBar(content=ft.Text(value='Cadastro inválido.',
                                                    color=CORES['text_primary'],
                                                    text_align= ft.TextAlign.CENTER,
                                                    weight=ft.FontWeight.BOLD),
                                    bgcolor="#FCE8E6",
                                    duration=1050,
                                    )
            page.show_dialog(snack)
            page.run_task(mudar_cores)
            self.update()

        self.bgcolor = CORES['bg_main']

        logo = ft.Image(src=r'src\img\logo.png', width=300)

        txt_titulo = ft.Text("Crie sua conta:",
                             size=24,
                             color=CORES['text_primary'])

        campo_usuario = ft.TextField(label='Login:', 
                                    width=300, 
                                    border_radius=10,  
                                    border_color=CORES['brand_primary'], 
                                    focused_border_color=CORES['brand_hover'], 
                                    prefix_icon=ft.Icons.PERSON,
                                    color=CORES['text_primary'],
                                    on_submit=cadastrar)
        
        campo_senha = ft.TextField(label='Senha:', 
                                password=True, 
                                width=300, 
                                border_radius=10, 
                                can_reveal_password=True, 
                                border_color=CORES['brand_primary'], 
                                focused_border_color=CORES['brand_hover'], 
                                prefix_icon=ft.Icons.LOCK,
                                color=CORES['text_primary'],
                                on_submit=cadastrar)
        
        btn_cadastrar = ft.Button(content='Cadastrar', 
                            on_click=cadastrar,
                            width=300,
                            color={ft.ControlState.HOVERED: CORES['brand_hover'],
                                    ft.ControlState.DEFAULT: CORES['brand_primary']},
                            bgcolor={ft.ControlState.HOVERED: CORES['bg_surface'],
                                    ft.ControlState.DEFAULT: CORES['bg_main']}
                            )

        txt_logar = ft.Text(value='Já possui uma conta?')
        
        btn_logar = ft.Button(content=ft.Text('Entre',
                                                style=ft.TextStyle(decoration=ft.TextDecoration.UNDERLINE, 
                                                                        decoration_color=CORES['brand_hover'])),
                                color=CORES['brand_primary'],
                                bgcolor='transparent',
                                elevation=0,
                                on_click=ir_para_login)

        linha_logar = ft.Row(controls=[txt_logar, btn_logar], width=300, alignment=ft.CrossAxisAlignment.CENTER)

        campos = ft.Column(controls=[logo, txt_titulo, campo_usuario, campo_senha, btn_cadastrar, linha_logar], 
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=15)

        con_inicio = ft.Container(content=campos,
                                bgcolor=CORES['bg_surface'],
                                padding=30,
                                border_radius=15,
                                border=ft.Border.all(color=CORES['border']),
                                shadow=ft.BoxShadow(
                                            blur_radius=20,
                                            color="#1A000000",
                                            offset=ft.Offset(0, 5)
                                        ))
        


        self.controls = [con_inicio]

        