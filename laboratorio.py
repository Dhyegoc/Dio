"""Simulações locais com dados exclusivamente sintéticos."""
from pathlib import Path
from cryptography.fernet import Fernet
import json

EVENTOS = ('T', 'E', 'S', 'T', 'E', 'ENTER')
DADO = b'Inventario ficticio: computador LAB-001'

def simular_criptografia():
    cifra = Fernet(Fernet.generate_key())
    token = cifra.encrypt(DADO)
    return {'original': DADO.decode(), 'cifrado': token.decode(),
            'recuperado': cifra.decrypt(token).decode(),
            'aviso': 'SIMULACAO: dados indisponiveis. Nenhum pagamento solicitado.'}

def simular_eventos():
    return '\n'.join(f'{i:02d} | evento sintetico | {tecla}'
                     for i, tecla in enumerate(EVENTOS, 1)) + '\n'

def main():
    # Diretório novo e exclusivo; nunca sobrescreve arquivos existentes.
    saida = Path('resultado-lab')
    saida.mkdir(exist_ok=False)
    resultado = simular_criptografia()
    (saida / 'criptografia.json').write_text(json.dumps(resultado, indent=2, ensure_ascii=False), encoding='utf-8')
    (saida / 'eventos.txt').write_text(simular_eventos(), encoding='utf-8')
    (saida / 'aviso.txt').write_text(resultado['aviso'], encoding='utf-8')
    (saida / 'relatorio.txt').write_text('LAB: criptografia reversivel em memoria; seis eventos sinteticos; nenhum envio externo.\n', encoding='utf-8')
    print('Simulacao concluida. Consulte resultado-lab/.')

if __name__ == '__main__':
    main()
