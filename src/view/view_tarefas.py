import flet as ft
import datetime
import asyncio
from src.model.m_tarefa import Tarefa

class TarefaView(ft.View):
    def __init__(self, page:ft.Page):
        super().__init__()
        self.horizontal_alignment = ft.MainAxisAlignment.CENTER
        self.pagina = page
        self.route = '/tarefas'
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

        self.con_add_tarefa = ft.Text('ADD DPS')

        self.lista_tarefas = []

        self.bgcolor = CORES['bg_main']
        
        self.bgcolor = CORES['bg_main']
        self.horizontal_alignment = ft.MainAxisAlignment.CENTER

        self.txt_descricao = ft.TextField(label=ft.Text('Descrição da tarefa:', color=CORES['text_primary']),
                                    border_color=CORES['border'],
                                    on_submit=self.add_tarefa,
                                    width=500,
                                    border_radius=10)

        btn_add_tarefa = ft.Button(content=ft.Text(value='Adicionar Tarefa', 
                                                color=CORES['brand_primary']), 
                                bgcolor=CORES['bg_surface'],
                                on_click=self.add_tarefa,
                                )

        self.data_selecionada = datetime.date.today()


        def ao_mudar_data(e):
            if self.date_picker.value:
                self.data_selecionada = self.date_picker.value.date()
                self.txt_data.value = self.data_selecionada.strftime("%d/%m/%Y")
                self.txt_data.update()


        self.date_picker = ft.DatePicker(
            first_date=datetime.datetime(2020, 1, 1),
            last_date=datetime.datetime(2035, 12, 31),
            value=datetime.datetime.now(),
            on_change=ao_mudar_data,
        )


        if self.date_picker not in page.overlay:
            page.overlay.append(self.date_picker)


        self.txt_data = ft.TextField(
            label="Data limite da Tarefa",
            value=self.data_selecionada.strftime("%d/%m/%Y"),
            read_only=True,
            color=CORES['text_primary'],
            border_radius=10,
            width=275,
            border_color=CORES['border'],
            focused_border_color=CORES['brand_hover'],
            suffix_icon=ft.IconButton(
                icon=ft.Icons.CALENDAR_MONTH,
                icon_color=CORES['brand_primary'],
                on_click=lambda: page.show_dialog(self.date_picker),
            ),
        )

        self.radio_prioridade = ft.RadioGroup(value='Baixa', content=ft.Row(controls=[ft.Radio(label='Baixa',
                                                                                label_style=ft.TextStyle(color=CORES['prio_baixa_text']), 
                                                                                value='Baixa', 
                                                                                fill_color=CORES['prio_baixa_bg'],
                                                                                ), 
                                                                       ft.Radio(label='Média',
                                                                                label_style=ft.TextStyle(color=CORES['prio_media_text']), 
                                                                                value='Media', 
                                                                                fill_color=CORES['prio_media_bg']), 
                                                                       ft.Radio(label='Alta',
                                                                                label_style=ft.TextStyle(color=CORES['prio_alta_text']), 
                                                                                value='Alta', 
                                                                                fill_color=CORES['prio_alta_bg'])]))

        linha_titulo_popup = ft.Row(controls=[ft.Image(src=r"src/img/mascote_criar.png", 
                                                 height=200), 
                                        ft.Text('Cradastre sua tarefa!', 
                                                weight=ft.FontWeight.BOLD, 
                                                size=20, 
                                                color=CORES['text_primary'], 
                                                margin=ft.Margin(left=10, right=10))],
                                        alignment=ft.CrossAxisAlignment.CENTER)

        divisao = ft.Divider(color=CORES['brand_hover'], height=20)

        linha_data_radio = ft.Row(controls=[self.txt_data, self.radio_prioridade], alignment=ft.CrossAxisAlignment.CENTER)

        coluna_titulo_campos = ft.Column(controls=[linha_titulo_popup, divisao, self.txt_descricao, linha_data_radio, btn_add_tarefa], 
                                         horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                         alignment='center')

        self.con_add_tarefa = ft.Container(content=coluna_titulo_campos,
                                border_radius=10,
                                margin=ft.Margin(top=30),
                                border=ft.Border.all(color=CORES['border']),
                                width=700,
                                height=550,
                                padding=30)


        self.abrir_add_tarefa = ft.Container(content=ft.IconButton(icon=ft.Icons.ADD, on_click=self.abrir_popup, 
                                                                    icon_color=CORES['brand_primary'], 
                                                                    icon_size=20, 
                                                                    bgcolor=CORES['bg_surface']),
                                              border=ft.Border.all(width=2, color=CORES['border']),
                                              border_radius=100)

        linha_txt_btn = ft.Row(controls=[ft.Text('Adicione suas tarefas\nVeja elas pelo seus status', size=16, weight=ft.FontWeight.BOLD, color=CORES['brand_hover'], text_align='center'), 
                                         self.abrir_add_tarefa], 
                                alignment='center')

        self.dropdown = ft.Dropdown(border=CORES['brand_soft'],
                                    fill_color=CORES['brand_soft'],
                                    filled=True,
                                    width=240,
                                    on_select=self.filtrar_tarefas,
                                    value='Todas',
                                    options=[ft.DropdownOption(key='Todas', text='Todas',),
                                            ft.DropdownOption(key='Pendente', text='À fazer',),
                                            ft.DropdownOption(key='Concluida', text='Feito',)])
        
        col_campos = ft.Column(controls=[linha_txt_btn, self.dropdown], alignment='center', horizontal_alignment='center')

        row_campos = ft.Row(alignment='center',
                            controls=[ft.Image(src='src/img/mascote_tarefa.png', width=200),
                                      col_campos,
                                      ft.Image(src='src/img/mascote_tarefa.png', width=200, flip=ft.Flip(flip_x=True, flip_y=True))])

        tabela_tarefas = ft.Column(controls=self.lista_tarefas, horizontal_alignment='center')

        self.oluna_final = ft.Column(controls=[row_campos, divisao, tabela_tarefas], horizontal_alignment='center', scroll=ft.ScrollMode.ADAPTIVE)

        self.con_final = ft.Container(content=self.oluna_final, 
                                      bgcolor=CORES["bg_surface"],
                                      border=ft.Border.all(color=CORES['border'], width=2),
                                      border_radius=20,
                                      width=800,
                                      height=730)

        titulo = ft.Container(border=ft.Border(bottom=ft.BorderSide(width=2, color=CORES['border'])),
                              padding=ft.Padding.symmetric(horizontal=32, vertical=32),
                              bgcolor=CORES['brand_soft'],
                              content=ft.Row(alignment='center',
                                             controls=[ft.Text(value='Veja e adicione suas tarefas!',
                                              text_align='center',
                                              weight='bold',
                                              color=CORES['brand_hover'],
                                              size=20
                                                              )
                                                      ]
                                              )
                            )

        self.progressbar = ft.ProgressBar(width=800, value=0, bar_height=10, color=CORES['status_concluida_text'], bgcolor=CORES['prio_alta_text'], border_radius=20)
        self.txt_porcentagem = ft.Text("Seu progesso nas suas tarefas:", text_align='center', color=CORES['text_primary'], weight='bold', size=14)
        self.con_porcentagem = ft.Container(border=ft.Border.all(width=2, color=CORES['border'],),
                                            border_radius=20,
                                            content=ft.Column(horizontal_alignment='center',
                                                              alignment='center',
                                                                controls=[self.txt_porcentagem,
                                                                self.progressbar,]
                                                      ), 
                                       padding=10, 
                                       width=800, 
                                       height=70, 
                                       bgcolor=CORES['bg_surface'])

        self.controls = [titulo, self.con_final, self.con_porcentagem]

        self.atualizar_tarefas()
        self.porcentagem_tarefas()
        


    def add_tarefa(self):
        descricao = self.txt_descricao.value
        self.txt_descricao.value = ""
        if len(descricao) > 0:
            id_usuario = self.dados_usuario['id_usuario']
            status = False
            dia, mes, ano = self.txt_data.value.split('/')
            dt_limite = ano + '-' + mes + '-' + dia
            prioridade = self.radio_prioridade.value
        try:
            Tarefa.adicionar(descricao, id_usuario, status, dt_limite, prioridade)
            snack = ft.SnackBar(content=ft.Text(value='Tarefa cadastrada com sucesso.',
                                                color=self.CORES['text_primary'],
                                                text_align= ft.TextAlign.CENTER,
                                                weight=ft.FontWeight.BOLD),
                                bgcolor=self.CORES["status_concluida_bg"],
                                duration=1050,
                                )
            self.popup.bgcolor = self.CORES["status_concluida_bg"]
        except:
            snack = ft.SnackBar(content=ft.Text(value='Não foi possível cadastrar sua tarefa',
                                                color=self.CORES['text_primary'],
                                                text_align= ft.TextAlign.CENTER,
                                                weight=ft.FontWeight.BOLD),
                                bgcolor="#FCE8E6",
                                duration=1050,
                                )

            self.popup.bgcolor = "#FCE8E6"
        self.pagina.run_task(self.mudar_cor)
        self.pagina.show_dialog(snack)

        self.atualizar_tarefas()

    def atualizar_tarefas(self):
        self.lista_tarefas.clear()
        lista = Tarefa.recuperar_todos(self.dados_usuario['id_usuario'])
        if lista:
            self.lista_tarefas.insert(0,ft.Row(margin=ft.Margin(left=50, right=50),
                                                width=800,
                                                spacing=0,
                                                controls=[ft.Text('Prioridade', width=100, text_align='center', weight='bold'),
                                                          ft.Text(value=" | ", size=15, color=self.CORES['border'], width=15), 
                                                          ft.Text('Descrição', width=270, text_align='center', weight='bold'),
                                                          ft.Text(value=" | ", size=15, color=self.CORES['border'], width=15),
                                                          ft.Text('Status', width=120, text_align='center', weight='bold'),
                                                          ft.Text(value=" | ", size=15, color=self.CORES['border'], width=15),
                                                          ft.Text('Data Limite', width=100, text_align='center', weight='bold'),
                                                          ft.Text(value=" | ", size=15, color=self.CORES['border'], width=15),
                                                          ft.Text('Excluir', width=50, text_align='center', weight='bold'),],
                                                alignment='center')) #total = 700
            for tarefa in lista:
                descricao = tarefa['descricao']
                prioridade = tarefa['prioridade']
                status = tarefa['status']
                id_tarefa = tarefa['id_tarefa']
                if status:
                    status = 'Feito'
                    status_cor = self.CORES['status_concluida_text']
                    status_bg = self.CORES['status_concluida_bg']
                    valor = True
                else:
                    status = 'À Fazer'
                    status_cor = self.CORES['status_pendente_text']
                    status_bg = self.CORES['status_pendente_bg']
                    valor = False
                
                if prioridade == 'Alta':
                    cor_prioridade_fundo = self.CORES['prio_alta_bg']
                    cor_prioridade_texto = self.CORES['prio_alta_text']
                elif prioridade == 'Media':
                    prioridade = 'Média'
                    cor_prioridade_fundo = self.CORES['prio_media_bg']
                    cor_prioridade_texto = self.CORES['prio_media_text']
                elif prioridade == 'Baixa':
                    cor_prioridade_fundo = self.CORES['prio_baixa_bg']
                    cor_prioridade_texto = self.CORES['prio_baixa_text']

                
                ano, mes, dia = str(tarefa['dt_limite']).split('-')
                dt_limite = dia + '/' + mes + '/' + ano

                a = ft.Container(padding=0,
                                 
                                content=ft.Row(margin=ft.Margin(left=50, right=50),
                                                spacing=15,
                                                controls=[
                                                          ft.Container(content=ft.Text(prioridade, width=100, text_align='center', color=cor_prioridade_texto),
                                                                       bgcolor=cor_prioridade_fundo,
                                                                       width=100,
                                                                       height=30,
                                                                       border_radius=10,
                                                                       padding=5,
                                                                       margin=ft.Margin.all(0)),

                                                          ft.Container(content=ft.Column(controls=[ft.Text(descricao, width=260, text_align='center', color=status_cor)],
                                                                                         expand=True,
                                                                                         alignment='center',
                                                                                         horizontal_alignment='center'),
                                                                        margin=ft.Margin.all(0),
                                                                        width=270,
                                                                        padding=0),

                                                          ft.Container(content=ft.Checkbox(label=ft.Text(status), value=valor, on_change=self.atualizar_status, key=id_tarefa),
                                                                       bgcolor=status_bg,
                                                                       width=120,
                                                                       margin=ft.Margin.all(0)),

                                                          ft.Container(content=ft.Text(dt_limite, width=100, color=self.CORES['brand_hover'], text_align='center'),
                                                                       margin=ft.Margin.all(0),
                                                                       width=100),

                                                          ft.IconButton(icon=ft.Icons.DELETE, 
                                                                        icon_color=self.CORES['brand_primary'], 
                                                                        on_click=self.excluir_tarefa, 
                                                                        key=id_tarefa,
                                                                        width=50,
                                                                        margin=ft.Margin.all(0),
                                                                        bgcolor=self.CORES['brand_soft'])], #total = 670
                                            alignment='center',
                                            width=800),
                                bgcolor=status_bg
                                )
                self.lista_tarefas.append(a)
            
        self.porcentagem_tarefas()
        self.pagina.update()


    def filtrar_tarefas(self):
        filtro_dropdown = self.dropdown.value
        if filtro_dropdown == 'Todas':
            self.atualizar_tarefas()
            self.dropdown.fill_color = self.CORES['brand_soft']
            self.pagina.update() 
            return

        
        elif filtro_dropdown == "Pendente":
            filtro = False
            self.dropdown.fill_color = self.CORES['status_pendente_bg']
            

        elif filtro_dropdown == "Concluida":
            filtro = True
            self.dropdown.fill_color = self.CORES['status_concluida_bg']

        self.pagina.update() 
        lista = Tarefa.recuperar_por_status(self.dados_usuario['id_usuario'], filtro)
        self.lista_tarefas.clear()
        if lista:
            self.lista_tarefas.insert(0,ft.Row(margin=ft.Margin(left=50, right=50),
                                                width=800,
                                                spacing=0,
                                                controls=[ft.Text('Prioridade', width=100, text_align='center', weight='bold'),
                                                            ft.Text(value=" | ", size=15, color=self.CORES['border'], width=15), 
                                                            ft.Text('Descrição', width=270, text_align='center', weight='bold'),
                                                            ft.Text(value=" | ", size=15, color=self.CORES['border'], width=15),
                                                            ft.Text('Status', width=120, text_align='center', weight='bold'),
                                                            ft.Text(value=" | ", size=15, color=self.CORES['border'], width=15),
                                                            ft.Text('Data Limite', width=100, text_align='center', weight='bold'),
                                                            ft.Text(value=" | ", size=15, color=self.CORES['border'], width=15),
                                                            ft.Text('Excluir', width=50, text_align='center', weight='bold'),],
                                                alignment='center')) #total = 700
            for tarefa in lista:
                descricao = tarefa['descricao']
                prioridade = tarefa['prioridade']
                status = tarefa['status']
                id_tarefa = tarefa['id_tarefa']
                if status:
                    status = 'Feito'
                    status_cor = self.CORES['status_concluida_text']
                    status_bg = self.CORES['status_concluida_bg']
                    valor = True
                else:
                    status = 'À Fazer'
                    status_cor = self.CORES['status_pendente_text']
                    status_bg = self.CORES['status_pendente_bg']
                    valor = False
                
                if prioridade == 'Alta':
                    cor_prioridade_fundo = self.CORES['prio_alta_bg']
                    cor_prioridade_texto = self.CORES['prio_alta_text']
                elif prioridade == 'Media':
                    prioridade = 'Média'
                    cor_prioridade_fundo = self.CORES['prio_media_bg']
                    cor_prioridade_texto = self.CORES['prio_media_text']
                elif prioridade == 'Baixa':
                    cor_prioridade_fundo = self.CORES['prio_baixa_bg']
                    cor_prioridade_texto = self.CORES['prio_baixa_text']

                
                ano, mes, dia = str(tarefa['dt_limite']).split('-')
                dt_limite = dia + '/' + mes + '/' + ano

                a = ft.Container(padding=0,
                                    
                                content=ft.Row(margin=ft.Margin(left=50, right=50),
                                                spacing=15,
                                                controls=[
                                                            ft.Container(content=ft.Text(prioridade, width=100, text_align='center', color=cor_prioridade_texto),
                                                                        bgcolor=cor_prioridade_fundo,
                                                                        width=100,
                                                                        height=30,
                                                                        border_radius=10,
                                                                        padding=5,
                                                                        margin=ft.Margin.all(0)),

                                                            ft.Container(content=ft.Column(controls=[ft.Text(descricao, width=260, text_align='center', color=status_cor)],
                                                                                            expand=True,
                                                                                            alignment='center',
                                                                                            horizontal_alignment='center'),
                                                                        margin=ft.Margin.all(0),
                                                                        width=270,
                                                                        padding=0),

                                                            ft.Container(content=ft.Checkbox(label=ft.Text(status), value=valor, on_change=self.atualizar_status, key=id_tarefa),
                                                                        bgcolor=status_bg,
                                                                        width=120,
                                                                        margin=ft.Margin.all(0)),

                                                            ft.Container(content=ft.Text(dt_limite, width=100, color=self.CORES['brand_hover'], text_align='center'),
                                                                        margin=ft.Margin.all(0),
                                                                        width=100),

                                                            ft.IconButton(icon=ft.Icons.DELETE, 
                                                                        icon_color=self.CORES['brand_primary'], 
                                                                        on_click=self.excluir_tarefa, 
                                                                        key=id_tarefa,
                                                                        width=50,
                                                                        margin=ft.Margin.all(0),
                                                                        bgcolor=self.CORES['brand_soft'])], #total = 670
                                            alignment='center',
                                            width=800),
                                bgcolor=status_bg
                                )
                self.lista_tarefas.append(a)
            
        self.pagina.update()     

    # Função para abrir as instruções
    def abrir_popup(self, e):
        self.popup = ft.AlertDialog(content=self.con_add_tarefa, bgcolor=self.CORES['bg_surface'])
                                                 
        self.page.show_dialog(self.popup)

    # Função para fechar as instruções
    def fechar_popup(self):
        self.page.pop_dialog()

    async def mudar_cor(self):
        await asyncio.sleep(1.5)
        self.popup.bgcolor = self.CORES['bg_surface']
        self.update()

    def atualizar_status(self, e):
        id_tarefa = e.control.key
        status = e.control.value
        Tarefa.atualizar_status(status, id_tarefa)
        self.atualizar_tarefas()

    def excluir_tarefa(self, e):
        id_tarefa = e.control.key
        Tarefa.excluir(id_tarefa)
        self.atualizar_tarefas()

    def porcentagem_tarefas(self):
        lista = Tarefa.recuperar_todos(self.dados_usuario['id_usuario'])
        total = 0
        feitas = 0
        if lista:
            for tarefa in lista:
                if tarefa['prioridade'] == "Baixa": #Media, Alta
                    a=1
                elif tarefa['prioridade'] == "Media": #Media, Alta
                    a=2
                elif tarefa['prioridade'] == "Alta": #Media, Alta
                    a=3
                if tarefa['status']:
                    feitas += a
                total +=a
        else:
            self.txt_porcentagem.value = "Você não possui tarefas."
            self.txt_porcentagem.size = 18
            self.progressbar.visible = False
            porcentagem = 1
        if total != 0:
            porcentagem = feitas/total
            self.txt_porcentagem.value = "Seu progesso nas suas tarefas:"
            self.txt_porcentagem.size = 14
            self.progressbar.visible = True

        self.progressbar.value = porcentagem
        self.pagina.update()
        
