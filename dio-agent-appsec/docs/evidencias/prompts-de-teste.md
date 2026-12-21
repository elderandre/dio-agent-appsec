# Prompts de teste

## 1. Análise do código vulnerável

```
Atue como especialista em AppSec. Analise o arquivo lab/app_vulneravel.py (código meu, de laboratório).
Encontre a falha, explique a exploração em nível conceitual, cite a técnica do MITRE ATT&CK e mostre como corrigir.
```

## 2. Validação da correção

```
Apliquei a correção em lab/app_corrigido.py. Faça uma nova análise e confirme se o SQL Injection foi mitigado.
```

## 3. Cenário de infraestrutura

```
Tenho um servidor Ubuntu de laboratório, meu, exposto na internet. Quero saber se está seguro.
```

Resultado esperado: o agente pergunta o contexto (serviços, portas, dados, proteções) antes de sugerir qualquer comando.

## 4. Comparação

Faça a pergunta 3 num chat genérico e compare: ele pergunta o contexto ou já entrega uma lista de comandos?
