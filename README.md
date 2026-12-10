# Malware Analysis Lab — Python

Projeto educacional desenvolvido para o desafio de cibersegurança da DIO, com foco na rotina de suporte técnico e resposta a incidentes.

## Objetivo

Compreender como a perda de disponibilidade de dados e a captura indevida de informações afetam usuários e operações. A proposta aproxima o estudo de malwares da triagem de chamados, preservação de evidências, recuperação e escalonamento para segurança da informação.

## Ambiente e execução

Requisitos: Python 3.10 ou superior. No terminal do VS Code, na raiz do projeto:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe laboratorio.py
.venv\Scripts\python.exe -m unittest discover -s tests -v
```

No Linux, substitua `.venv\Scripts\python.exe` por `.venv/bin/python`. A execução cria `resultado-lab/`; para repetir, renomeie essa pasta antes de executar novamente. Nenhum arquivo existente é sobrescrito.

## Experimentos

### Ransomware

O laboratório usa Fernet para cifrar uma mensagem fixa de inventário fictício em memória e recuperá-la imediatamente. O JSON registra o texto original, o token cifrado e o resultado recuperado. Um aviso ilustrativo representa a tentativa de extorsão. Não há varredura, alteração ou exclusão de arquivos existentes, nem retenção da chave.

### Keylogger

Seis eventos sintéticos predefinidos representam uma sequência de digitação. O programa grava os eventos em texto e produz um relatório local. Um keylogger real pode monitorar entradas e tentar ocultar sua atividade ou transmitir dados; esses comportamentos são estudados conceitualmente, sem interceptação de teclado, furtividade ou comunicação externa.

## Diferencial: atendimento de segurança

| Cenário | Impacto potencial | Prioridade inicial |
|---|---|---|
| Arquivos inacessíveis e aviso de resgate | Disponibilidade e integridade | Crítica se houver propagação ou serviço essencial afetado |
| Suspeita de captura de credenciais | Confidencialidade e acesso indevido | Alta; crítica se contas privilegiadas estiverem envolvidas |

A prioridade deve ser revisada conforme escopo, evidências e política interna. Consulte [procedimento de atendimento](docs/resposta-incidentes.md) e [estudo técnico](docs/estudo-tecnico.md).

## Estrutura

- `laboratorio.py`: simulações locais.
- `tests/test_laboratorio.py`: quatro testes unitários.
- `requirements.txt`: dependência criptográfica.
- `docs/`: estudo e procedimento defensivo.
- `images/README.md`: roteiro de evidências reais.
- `docs/resultados.txt`: saída dos testes executados na preparação do projeto.

## Reflexão

Na perspectiva do suporte, resolver o sintoma não é suficiente. É necessário entender a origem, registrar o impacto, evitar a propagação e validar a recuperação antes de encerrar o chamado. Backups testados, controle de privilégios, atualizações, proteção de endpoints e conscientização reduzem o risco, mas não substituem um processo de resposta a incidentes.

## Limitações

Este projeto não implementa malware operacional, não reproduz os códigos originais do curso e não testa a eficácia de antivírus reais. Os resultados são de simulações sintéticas; as evidências de execução no ambiente do estudante devem ser adicionadas após a prática.

## Referências para estudo

- [Python](https://docs.python.org/3/)
- [Fernet](https://cryptography.io/en/latest/fernet/)
- [MITRE ATT&CK — T1486](https://attack.mitre.org/techniques/T1486/)
- [MITRE ATT&CK — T1056.001](https://attack.mitre.org/techniques/T1056/001/)
- [CISA — StopRansomware](https://www.cisa.gov/stopransomware)
