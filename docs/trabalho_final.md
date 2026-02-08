
## Trabalho Final 

### Objetivo

O objetivo deste trabalho final é consolidar **o conhecimento adquirido ao longo do treinamento**, abrangendo as etapas de **análise de dados, pré-processamento, treinamento de modelos, avaliação e deploy por meio de uma API**.

---

### Contexto do Problema

Você foi contratado por uma empresa fictícia de telecomunicações que deseja **prever o churn (cancelamento de clientes)**. O churn representa clientes que deixaram a empresa no último mês e é um dos principais indicadores para estratégias de retenção.

O dataset disponibilizado contém informações detalhadas sobre:

* Clientes que cancelaram ou não o serviço (variável alvo `Churn`);
* Serviços contratados (telefone, internet, segurança online, streaming, etc.);
* Informações contratuais e financeiras (tempo como cliente, tipo de contrato, método de pagamento, cobranças);
* Dados demográficos (gênero, faixa etária, parceiros e dependentes).

Com base nesses dados, sua missão é **treinar um modelo de classificação capaz de prever se um cliente irá ou não cancelar o serviço**.

---

### Dataset

O dataset deve ser obtido diretamente do Hugging Face, por meio do link abaixo:

🔗 **[https://huggingface.co/datasets/scikit-learn/churn-prediction](https://huggingface.co/datasets/scikit-learn/churn-prediction)**

O uso deste dataset é obrigatório e deve ser devidamente referenciado no projeto.

---

### Atividades Obrigatórias

#### 1. Análise Exploratória dos Dados (EDA)

Criar um **jupyter notebook** chamado `analise_dados.ipynb` exclusivo para realizar a análise de dados.

* Carregamento do dataset;
* Inspeção das colunas, tipos de dados e valores ausentes;
* Análise estatística e visualizações relevantes;
* Identificação da variável alvo (`Churn`) e das variáveis independentes.

#### 2. Processamento de dados

Criar um **jupyter notebook** chamado `processamento_dados.ipynb`

* Tratamento de valores nulos ou inconsistentes;
* Codificação de variáveis categóricas;
* Normalização ou padronização, quando aplicável;
* Separação dos dados em conjuntos de treino e teste.

#### 3. Treinamento do Modelo

Criar um **jupyter notebook** chamado `/treinamento_modelo.ipynb`

* Escolha e justificativa de pelo menos **um algoritmo de classificação**;
* Treinamento do modelo utilizando os dados preparados;
* Avaliação do desempenho com métricas adequadas;
* Discussão dos resultados obtidos.

#### 4. Salvamento do Modelo ✨Novidade✨

* Persistência do modelo treinado em disco (ex.: `joblib`, `pickle` ou similar);
* Garantia de que o modelo possa ser reutilizado posteriormente pela API.

#### 5. Criação da API

* Desenvolvimento de uma **API REST** usando **FastAPI** que carregue o modelo treinado;
* A API deve receber dados de um cliente via requisição (JSON);
* A API deve retornar a **previsão de churn**;

---

### Entregáveis

* Código-fonte do projeto (organizado e comentado);
* Modelo treinado salvo;
* API funcional;
* README contendo:
  * Instruções para execução da API.

---

### Critérios de Avaliação

* Correta utilização do dataset proposto;
* Qualidade da análise exploratória;
* Adequação do pré-processamento;
* Escolha e avaliação do modelo;
* Funcionamento correto da API;
* Organização, clareza e documentação do código;
* Demonstração do domínio dos conceitos abordados no treinamento.

---

Boa sorte e bom trabalho! 🚀
