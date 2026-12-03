# Relatório técnico de revisão de código Python

## 1. Informações gerais

- Ficheiro analisado — `example.py`
- Data da revisão — 3 de dezembro de 2026
- Estado da análise — concluída com Python 3.13.7. O analisador devolveu `status: completed` e código de saída 0.

## 2. Resumo do código

A função `CalculateTotal` multiplica o preço pela quantidade e devolve o produto. Se ocorrer uma exceção durante a operação, devolve zero. A linha 14 chama a função com um preço negativo e imprime o resultado no nível do módulo.

## 3. Análise automatizada

Comando executado a partir da raiz do projeto.

```powershell
python .agents/skills/code-review/scripts/analyze_code.py example.py
```

O JSON registou seis ocorrências, todas de severidade média. As mensagens abaixo estão traduzidas.

| Linha | Ocorrência | Severidade |
| --- | --- | --- |
| 1 | O nome da função deve usar `snake_case`. | Média |
| 1 | Falta uma docstring. | Média |
| 1 | Falta a anotação de tipo de `price`. | Média |
| 1 | Falta a anotação de tipo de `quantity`. | Média |
| 1 | Falta a anotação do tipo de retorno. | Média |
| 9 | Existe uma cláusula `except` sem tipo de exceção. | Média |

## 4. Análise complementar por IA

| Problema | Explicação | Severidade |
| --- | --- | --- |
| O cálculo aceita valores negativos (linhas 1–7 e 14). | Com os argumentos da linha 14, o produto seria `-50`. Uma quantidade negativa também é aceite. Ambos os casos violam a regra para funções financeiras. | Alta |
| Tipos inesperados podem produzir resultados inválidos (linhas 1–7). | A multiplicação aceita, por exemplo, texto por um inteiro e devolve texto repetido. Valores booleanos também participam na aritmética. Entradas numéricas não finitas podem propagar-se ao total. | Alta |
| O retorno zero oculta falhas (linhas 9–11). | Uma falha de tipo, como a multiplicação de `None` por um inteiro, é apresentada ao chamador como um total válido de zero. A cláusula genérica também pode interceptar interrupções como `KeyboardInterrupt` enquanto o bloco está em execução. | Alta |
| A importação tem um efeito lateral (linha 14). | Uma primeira importação normal executaria a demonstração e escreveria na saída padrão, o que interfere com a reutilização do módulo. | Média |

A inspeção do ficheiro não encontrou palavras-passe ou chaves de API embutidas, nem registos de dados sensíveis. A origem dos argumentos fornecidos por futuros chamadores fica fora do âmbito deste ficheiro.

## 5. Conformidade com os padrões internos

| Requisito | Estado |
| --- | --- |
| Funções em `snake_case` | Incumprido na linha 1. |
| Variáveis em `snake_case` | Cumprido para `price`, `quantity` e `total`. |
| Classes em `PascalCase` | Não aplicável. O ficheiro não define classes. |
| Constantes em `UPPER_CASE` | Não aplicável. O ficheiro não declara constantes. |
| Docstrings nas funções | Incumprido na linha 1. |
| Anotação de todos os parâmetros | Incumprido para ambos os parâmetros na linha 1. |
| Anotação do retorno | Incumprido na linha 1. |
| Validação antes do processamento | Incumprido. A função multiplica diretamente os argumentos. |
| Tratamento de exceções previsíveis | Incumprido. O retorno genérico oculta a causa da falha. |
| Ausência de cláusulas `except` sem tipo | Incumprido na linha 9. |
| Ausência de erros ignorados silenciosamente | Incumprido nas linhas 9–11. |
| Ausência de palavras-passe e chaves de API embutidas | Cumprido no ficheiro revisto. |
| Ausência de dados sensíveis nos registos | Cumprido no ficheiro revisto. A saída atual contém apenas o total da demonstração. |
| Validação de entradas externas | Incumprido na interface da função, que aceita argumentos sem verificar os tipos ou o domínio dos valores. |
| Rejeição de valores negativos em funções financeiras | Incumprido para o preço e a quantidade. |
| Mensagens de erro em inglês | Não aplicável ao código atual. A função não fornece mensagens de erro. |
| As funções devolvem resultados | Cumprido na função, nas linhas 7 e 11. A impressão ocorre no nível do módulo, na linha 14. |

## 6. Código corrigido proposto

A proposta assume um preço monetário em `Decimal` e uma quantidade inteira. Os chamadores devem converter valores monetários textuais para `Decimal` antes da chamada. A alteração do nome, dos tipos aceites e do comportamento em caso de erro exige a atualização dos chamadores existentes. O produto segue a precisão e o arredondamento do contexto decimal ativo. A política de arredondamento da moeda deve ser definida pela aplicação.

```python
from decimal import Decimal, DecimalException


def calculate_total(price: Decimal, quantity: int) -> Decimal:
    """Calcula o total para um preço finito e uma quantidade inteira não negativa."""
    if not isinstance(price, Decimal):
        raise TypeError("Price must be a Decimal.")
    if isinstance(quantity, bool) or not isinstance(quantity, int):
        raise TypeError("Quantity must be an integer.")
    if not price.is_finite() or price < 0:
        raise ValueError("Price must be finite and non-negative.")
    if quantity < 0:
        raise ValueError("Quantity must be non-negative.")

    try:
        total = price * quantity
    except DecimalException as error:
        raise ValueError("Total cannot be calculated in the active decimal context.") from error
    if not total.is_finite():
        raise ValueError("Total must be finite.")
    return total
```

## 7. Recomendações finais

1. Validar os argumentos antes da multiplicação e comunicar entradas inválidas com exceções específicas. Reservar o retorno zero para cálculos válidos.
2. Atualizar os chamadores para `calculate_total`, definir a precisão e o arredondamento monetários e retirar a demonstração do nível do módulo.
3. Cobrir em testes um produto válido, preço e quantidade iguais a zero, um valor negativo em cada parâmetro, tipos inválidos, valores decimais não finitos, falhas do contexto decimal e a importação sem saída na consola.

## 8. Validação

- Análise estática executada — sim, com seis ocorrências de severidade média.
- Código original executado ou importado — não.
- Ficheiro original modificado — não.
- A proposta é apresentada para revisão e o seu comportamento em execução ainda não foi testado.

