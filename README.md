# Trabalho Final Formação IA 👽💅

## Descrição 🐈

O projeto apresentado inclui análise exploratória, processamento do conjunto de dados e treinamento dos modelos Random Forest e Rede Neural. O modelo Random Forest foi salvo em um arquivo com a extensão '.joblib' para posterior utilização pelo endpoint '/prediction' da API. A resposta do método é disponibilizada ao usuário contendo o resultado da classificação e a probabilidade. 

Exemplo Json de requisição: 

```
{
  "SeniorCitizen": true,
  "tenure": 24,
  "MonthlyCharges": 599,
  "Partner_Yes": true,
  "Dependents_Yes": false,
  "PhoneService_Yes": true,
  "gender": "Masculino",
  "PaperlessBilling_Y": false,
  "MultipleLine": "não",
  "InternetService": "sim",
  "OnlineSecurity": "sim",
  "OnlineBackup": "não",
  "DeviceProtection": "não",
  "TechSupport": "sim",
  "StreamingTV": "sim",
  "StreamingMovies": "não",
  "Contract_Type": "mensal",
  "PaymentMethod": "cartão de crédito"
}
```

Exemplo de resposta: 

```
{
  "result": false,
  "probability": 0.23
}
```
## Pré-requisitos 🛠️
- Python 3.12 ou superior
- pip
- Jupyter Notebook 

## Execução 🌺

1. Descompactar o arquivo zip trabalho_final.
2. Abra a pasta através do VSCode ou pelo terminal com o comando `code .`
3. Crie um ambiente virtual com o comando:
```
python -m venv venv 
```
4. Ative a venv com o comando 
```
.\venv\Scripts\activate
```
5. Instale as libs através no terminal com o comando 
```
 pip install -r requirements.txt
```
6. Execute todas as células do arquivo notebook `analise_dados.ipynb`
7. Execute todas as células do arquivo notebook `processamento_dados.ipynb`
8. Execute todas as células do arquivo notebook `treinamento_modelo.ipynb`
9. Acesse a pasta api escrevendo o comando `cd api` no terminal 
10. Execute o comando
```
uvicorn main:app --host 0.0.0.0 --port 5000 --reload
```
11. Acesse o endpoint através do localhost: http://localhost:5000/docs

## Uso 😺

Prever o cancelamento de clientes (churn) de serviços de uma empresa fictícia de telecomunicação. O churn representa clientes que deixaram a empresa no último mês e é um dos principais indicadores para estratégias de retenção.

## Contribuição 🦉

Esse trabalho tem como objetivo consolidar todos os conhecimentos aprendidos durante o curso de forma prática. Tal objetivo foi acançado, visto que tudo que foi abordado em sala de aula foi feito sem muitas dificuldades. Além disso foram encontrados novos desafios como a comunicação com o modelo através da API, foram necessários momentos de pesquisa e discussão com os colegos e professor Giancarlo Pandini para resolve-los. 
