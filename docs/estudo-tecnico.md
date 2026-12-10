# Estudo técnico

Ransomware pode tornar dados indisponíveis e exigir pagamento; algumas campanhas também envolvem roubo de dados. A criptografia legítima não é, por si só, maliciosa: o contexto, a autorização e o efeito sobre os dados distinguem o uso legítimo do abuso. T1486 (Data Encrypted for Impact) descreve o comportamento de criptografia para causar impacto, não a demonstração benigna deste laboratório.

Keyloggers podem registrar entradas e expor credenciais, mensagens e informações pessoais. T1056.001 (Keylogging) descreve essa técnica. Ocultação e transmissão externa são riscos estudados conceitualmente, não funcionalidades implementadas. A simulação usa somente uma sequência fixa de eventos fictícios.

## Controles defensivos

- Antivírus/EDR: investigar alertas e correlações de processos; não presumir que ausência de alerta significa ausência de ameaça.
- Firewall e segmentação: restringir comunicações desnecessárias e reduzir propagação; não impedem toda captura local.
- Sandboxing: analisar amostras autorizadas em ambiente isolado, sem dados ou credenciais reais.
- Backups: manter cópias isoladas ou imutáveis e testar restauração.
- MFA, menor privilégio, atualizações e conscientização: reduzir oportunidades de comprometimento; MFA não elimina todos os riscos de roubo de sessão.

## Indicadores a investigar

Alterações anormais em arquivos, falhas simultâneas de acesso, avisos de extorsão, alertas de endpoint e autenticações incomuns. Nenhum indicador isolado comprova infecção. Correlacionar horários, ativos e registros disponíveis.
