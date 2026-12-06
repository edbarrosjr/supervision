# construction progress (protótipo)

Protótipo de monitoramento de uma reforma de apartamento: 4 câmeras cobrem uma
área quadrada, cada pessoa da equipe usa um colete de cor própria, e o tempo que
cada uma passa em cada ambiente vira avanço das tarefas do cronograma (Excel),
que alimenta a Curva S planejado x realizado.

## Passo 1: planilha e Curva S planejada

A planilha `data/obra_exemplo.xlsx` tem quatro abas:

| aba | conteúdo |
| --- | --- |
| `Ambientes` | ambientes e seus retângulos na planta baixa, em metros |
| `Equipe` | pessoa, função, cor do colete e custo/hora |
| `Tarefas` | tarefa, ambiente, responsável, início, dias úteis, horas-homem, quantidade, predecessora |
| `Cameras` | câmeras, posição e ambientes que cobrem |

```bash
uv pip install -r requirements.txt
python create_sample_plan.py   # gera data/obra_exemplo.xlsx com dados fictícios
python planned_s_curve.py      # gera output/curva_s_planejada.csv e .png
```

O avanço é ponderado por horas-homem: cada tarefa distribui suas horas igualmente
pelos dias úteis (seg-sex) e a curva é o acumulado em %. Para usar outro Excel,
mantenha os nomes das abas e colunas e passe `--plan caminho.xlsx`.
