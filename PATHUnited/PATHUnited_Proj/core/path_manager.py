import winreg
import os

class PathManager:
    def __init__(self):
        self.registry_path = r'Environment' # Caminho das variáveis do Usuário
        
    def get_current_path(self):
        """Lê o PATH atual do Registro do Windows"""
        try:
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, self.registry_path, 0, winreg.KEY_READ)
            value, _ = winreg.QueryValueEx(key, 'Path')
            winreg.CloseKey(key)
            return value
        except Exception as e:
            return f"Erro ao ler PATH: {str(e)}"

    def check_p_drive(self):
        """Verifica se o Disco P: está montado no sistema"""
        return os.path.exists("P:/")

    def format_path_list(self):
        """Retorna o PATH como uma lista limpa para o Terminal da ICT"""
        raw_path = self.get_current_path()
        if ";" in raw_path:
            return raw_path.split(";")
        return [raw_path]