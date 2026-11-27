# ₿ Análise exploratória do preço do Bitcoin

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![statsmodels](https://img.shields.io/badge/statsmodels-0.14-4C72B0)

Estudo estatístico da série diária do **BTC/USDT de 2017 a 2026**, com ciclos, risco, sazonalidade, estacionariedade e previsão com ARIMA. Cada afirmação vem acompanhada de um teste estatístico ou de uma comparação com baseline.

👉 **[Abrir o notebook](AnaliseBTC.ipynb)** (já executado, com todos os gráficos)

## Principais achados

| Tema | Resultado |
|---|---|
| **Volatilidade** | ~67% ao ano |
| **Caudas pesadas** | 55 dias com variação acima de 3σ, contra ~9 esperados numa distribuição normal (curtose em excesso ≈ 16) |
| **Drawdowns** | −83% (2017–18) e −77% (2021–22), cada um com mais de 2 anos para recuperar |
| **Sazonalidade** | Sem efeito significativo de dia da semana (p ≈ 0,11) nem de mês (p ≈ 0,50) |
| **Estacionariedade** | Preço não é estacionário; retornos são (teste ADF) |
| **ARIMA × ingênuo** | Mesmo erro de previsão (MAPE de 1,48% para os dois), consistente com passeio aleatório |

**Conclusão:** no Bitcoin, o que é estatisticamente robusto é o **risco**, não a direção do preço.

## Conteúdo do notebook

1. Evolução do preço em escala log, média de 200 dias, picos e vales e halvings
2. Retorno por ano
3. Distribuição dos retornos × normal, volatilidade móvel e *drawdowns*
4. Sazonalidade com intervalos de confiança e teste de Kruskal-Wallis, mais decomposição da série
5. Testes de estacionariedade (ADF)
6. ARIMA com ordem escolhida por AIC, previsão um passo à frente fora da amostra e comparação com o modelo ingênuo

## O que mudou em relação à v1

- **Reprodutível:** antes dependia de um CSV do Kaggle que não estava no repositório. Agora `dados.py` baixa os dados da API pública da Binance, e o arquivo usado está versionado em `data/`.
- **Conclusões testadas:** sazonalidade com teste de hipótese, ARIMA avaliado fora da amostra e comparado ao baseline. Antes o ARIMA era ajustado e plotado sobre os próprios dados de treino.
- **Narrativa:** cada seção explica o que o gráfico mostra e por que importa.
- Remove `pip install` de dentro do notebook, leituras duplicadas do CSV e a pasta aninhada `DataScience/crypto/`.

## Como reproduzir

```bash
pip install -r requirements.txt
jupyter lab AnaliseBTC.ipynb
```

Para atualizar os dados: `python -c "import dados; dados.carregar(atualizar=True)"`.

---

⚠️ Projeto educacional. Não é recomendação de investimento.

Desenvolvido por **Sérgio Mendes**
