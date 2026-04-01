import tkinter as tk
from tkinter import font
import json
import os
import sys

# Importando o motor que criamos na pasta core
try:
    from core.path_manager import PathManager
except ImportError:
    # Caso o script seja rodado fora da estrutura correta
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    from core.path_manager import PathManager

class PATHUnited:
    def __init__(self, root):
        self.root = root
        self.pm = PathManager()
        
        # 1. Configurações de Identidade (Fallback)
        self.bg_chumbo = "#3F3F3F"
        self.purple_ict = "#E0B5FF"
        self.term_bg = "#1A1A1A"
        self.theme_name = "ICT_Industrial_Default"
        
        # 2. Carregar o DNA da ICT (JSON)
        self.load_theme_assets()
        
        # 3. Configurar Janela
        self.root.title(f"PATHUnited Engine - {self.theme_name}")
        self.root.geometry("950x650")
        self.root.configure(bg=self.bg_chumbo)
        
        self.setup_ui()
        self.boot_sequence()

    def load_theme_assets(self):
        """Busca as cores oficiais no theme.json"""
        json_path = os.path.join(os.path.dirname(__file__), 'assets', 'fonts', 'theme.json')
        if os.path.exists(json_path):
            try:
                with open(json_path, 'r') as f:
                    data = json.load(f)
                    self.bg_chumbo = data['colors'].get('background', self.bg_chumbo)
                    self.purple_ict = data['colors'].get('primary_text', self.purple_ict)
                    self.term_bg = data['colors'].get('terminal_bg', self.term_bg)
                    self.theme_name = data.get('theme_name', self.theme_name)
            except Exception as e:
                print(f"Erro ao carregar JSON: {e}")

    def setup_ui(self):
        """Construção da Interface Industrial"""
        # Header com o nome da Micronação
        self.header_frame = tk.Frame(self.root, bg=self.bg_chumbo)
        self.header_frame.pack(fill='x', pady=20)

        self.label_title = tk.Label(
            self.header_frame, 
            text="🏛️ PATHUNITED ENGINE",
            fg=self.purple_ict,
            bg=self.bg_chumbo,
            font=("Consolas", 24, "bold")
        )
        self.label_title.pack()

        self.label_subtitle = tk.Label(
            self.header_frame, 
            text="ICT / OS",
            fg=self.purple_ict,
            bg=self.bg_chumbo,
            font=("Consolas", 10, "italic")
        )
        self.label_subtitle.pack()

        # Terminal Console (Onde a mágica aparece)
        self.console_frame = tk.Frame(self.root, bg=self.bg_chumbo)
        self.console_frame.pack(expand=True, fill='both', padx=40, pady=(0, 40))

        self.console = tk.Text(
            self.console_frame,
            bg=self.term_bg,
            fg=self.purple_ict,
            insertbackground=self.purple_ict, # Cursor roxo
            font=("Consolas", 11),
            borderwidth=0,
            padx=20,
            pady=20,
            relief="flat"
        )
        self.console.pack(expand=True, fill='both')
        
        # Barra de Status inferior
        self.status_var = tk.StringVar(value="[SISTEMA PRONTO]")
        self.status_bar = tk.Label(
            self.root, 
            textvariable=self.status_var,
            bd=1, 
            relief="sunken", 
            anchor="w",
            bg=self.term_bg,
            fg=self.purple_ict,
            font=("Consolas", 9)
        )
        self.status_bar.pack(side="bottom", fill="x")

    def log(self, message):
        """Imprime mensagens no estilo terminal"""
        self.console.insert(tk.END, f">>> {message}\n")
        self.console.see(tk.END)

    def boot_sequence(self):
        """Executa a leitura do sistema no início"""
        self.log("INICIALIZANDO NÚCLEO ICT...")
        
        # Verifica o Disco P
        if self.pm.check_p_drive():
            self.log("STATUS DISCO P: CONECTADO [OK]")
        else:
            self.log("STATUS DISCO P: NÃO DETECTADO [AVISO]")

        self.log("LENDO VARIÁVEIS DE AMBIENTE (PATH)...")
        paths = self.pm.format_path_list()
        
        for p in paths[:6]: # Mostra os primeiros caminhos encontrados
            self.log(f"  DETECTADO: {p[:60]}...")
            
        self.log("SISTEMA ESTÁVEL. AGUARDANDO COMANDOS.")
        self.status_var.set(f"[SISTEMA OPERACIONAL - TEMA: {self.theme_name}]")

if __name__ == "__main__":
    root = tk.Tk()
    # Tenta colocar um ícone se existir, senão segue
    app = PATHUnited(root)
    root.mainloop()