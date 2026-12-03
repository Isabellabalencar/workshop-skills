# Exercício 1 — Python Code Review Skill

Resolução do workshop Code for All — desenvolvimento manual de uma Skill no Codex.

## Como utilizar
1. Extraia o ZIP e abra a pasta `workshop-skills` como projeto no Codex.
2. Inicie uma nova sessão. A pasta oculta `.agents` contém a Skill.
3. Para testar a análise estática no terminal, a partir da raiz do projeto:

```bash
python .agents/skills/code-review/scripts/analyze_code.py example.py
```

Use `python3` caso necessário. Não existem dependências externas.

## Ativação explícita

```text
$code-review
Realiza uma revisão completa do ficheiro example.py, executa a análise estática, verifica os padrões internos de programação e gera o relatório técnico. Não alteres o ficheiro original.
```

## Ativação automática
Numa nova sessão, sem mencionar o nome da Skill:

```text
Analisa o ficheiro example.py deste projeto, identifica possíveis erros de programação e problemas de qualidade do código e apresenta sugestões de melhoria.
```

## Resultado esperado
O script identifica seis problemas de gravidade média: nomenclatura da função, ausência de docstring, duas anotações de parâmetros ausentes, ausência de anotação de retorno e except genérico. A IA deverá identificar adicionalmente a aceitação de valores negativos e explicar os riscos do tratamento genérico de exceções. O relatório deverá ser guardado como `code-review-report.md` sem alterar `example.py`.

O analisador é didático e não verifica automaticamente todos os padrões de programação ou riscos de segurança. A seleção automática depende do Codex.
