# Fundamentos de segurança

Conhecimento de base para a skill `vulnerability-analysis`. Use em linguagem simples e com exemplos.

## Conceitos-chave

| Termo | O que é | Exemplo |
|-------|---------|---------|
| **Ativo** | Qualquer coisa que tem valor e precisa de proteção | Banco de dados de clientes |
| **Vulnerabilidade** | Fraqueza que pode ser explorada | Login que monta SQL juntando texto digitado |
| **Ameaça** | Algo ou alguém que pode explorar a fraqueza | Pessoa mal-intencionada, malware |
| **Exploração** | O ato de aproveitar a vulnerabilidade | Enviar entrada que altera a consulta |
| **Risco** | Chance de a ameaça explorar a vulnerabilidade e o dano causado | Vazamento de senhas num app exposto |
| **Controle** | Medida que reduz o risco | Consulta parametrizada, firewall, MFA |

Fórmula mental: **risco = ameaça × vulnerabilidade × impacto**. Sem um deles, o risco cai.

## Tríade CIA

- **Confidencialidade:** só quem pode, vê. (Falha: vazamento de dados.)
- **Integridade:** os dados não são alterados indevidamente. (Falha: alterar saldo ou registros.)
- **Disponibilidade:** o sistema está acessível quando preciso. (Falha: ataque de negação de serviço.)

Ao analisar uma falha, diga qual ou quais propriedades ela afeta.

## Impacto, probabilidade e severidade

- **Impacto:** o dano se acontecer (dados, dinheiro, reputação, parada).
- **Probabilidade:** quão fácil e provável é a exploração (exposição, complexidade, existência de proteção).
- **Severidade:** resultado da combinação dos dois, dependente do contexto.

Níveis: Baixo, Médio, Alto, Crítico. Sempre justifique.

## Referências

- **OWASP Top 10:** lista das categorias mais comuns de risco em aplicações web (ex.: Injection).
- **CWE:** catálogo de tipos de fraquezas (ex.: CWE-89, SQL Injection).
- **CVE:** identificador de uma vulnerabilidade específica e conhecida em um produto.
- **MITRE ATT&CK:** catálogo de táticas e técnicas de atacantes (ex.: T1190, Exploit Public-Facing Application). Confirme o ID em https://attack.mitre.org antes de citar.

## Boas práticas

1. **Menor privilégio:** cada usuário e serviço com só o acesso necessário.
2. **Defesa em camadas:** nunca depender de uma única proteção.
3. **Validar entrada, tratar saída:** desconfiar de tudo que vem de fora.
4. **Consultas parametrizadas** em vez de montar SQL com texto.
5. **Senhas com hash forte e salt** (bcrypt, argon2). Nunca em texto puro.
6. **Atualizar** sistema e dependências.
7. **Segredos fora do código** (variáveis de ambiente, cofres de segredos).
8. **Logs e monitoramento** para detectar e investigar incidentes.
9. **Reduzir a superfície de ataque:** fechar portas e desativar serviços não usados.
10. **Backups testados** e plano de recuperação.

## Postura ética

Teste apenas o que é seu ou o que você tem autorização por escrito para testar. Aprender segurança é aprender a defender.
