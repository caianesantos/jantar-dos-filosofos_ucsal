# Simulação do Jantar dos Filósofos em Python

## 📖 Descrição

Este projeto é uma implementação em Python do clássico problema de concorrência da ciência da computação conhecido como **"O Jantar dos Filósofos"**. O objetivo é demonstrar e resolver problemas de sincronização, *deadlock* e alocação de recursos em um ambiente multithreading.

A simulação utiliza a biblioteca `threading` do Python para representar cada filósofo como uma thread independente. Eles alternam entre dois estados: "pensando" e "comendo". Para comer, um filósofo precisa de dois garfos (um à sua esquerda e outro à sua direita). O desafio é evitar que um filósofo morra de fome (starvation) ou que todos fiquem presos em um impasse (*deadlock*), esperando indefinidamente por um garfo que nunca será liberado.

Esta implementação utiliza as seguintes estratégias para gerenciar a concorrência:

  * **Locks (`threading.Lock`)**: Cada garfo é representado por um *lock*, garantindo que apenas um filósofo possa usá-lo por vez.
  * **Semáforo (`threading.Semaphore`)**: Um semáforo limita o número de filósofos que podem tentar pegar os garfos simultaneamente (simulando uma "mesa" com capacidade limitada), reduzindo a chance de *deadlock*.
  * **Timeouts**: Ao tentar pegar um garfo, o filósofo aguarda por um curto período. Se não conseguir, ele solta o garfo que já possui (se tiver um) e volta a pensar, evitando impasses.

Ao final da simulação, o script exibe estatísticas detalhadas, como o tempo total de execução, o número de refeições de cada filósofo e o tempo total que cada um passou comendo.

## 🛠️ Instalação e Execução

Siga os passos abaixo para configurar e executar o projeto em seu ambiente local.

### Pré-requisitos

Antes de começar, você vai precisar ter as seguintes ferramentas instaladas em sua máquina:

  * [Python 3.7+](https://www.python.org/downloads/)
  * [Git](https://git-scm.com/downloads/)

### 1\. Clonando o Repositório

Primeiro, clone este repositório para a sua máquina local usando o Git:

```bash
git clone https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git
cd SEU-REPOSITORIO
```

*(Lembre-se de substituir `SEU-USUARIO/SEU-REPOSITORIO` pelo link correto do seu projeto)*

### 2\. Configurando o Ambiente Virtual

É uma prática essencial usar um **ambiente virtual** para isolar as dependências do projeto, evitando conflitos com outras aplicações Python em sua máquina.

**Por que usar um ambiente virtual?**

> Um ambiente virtual (ou *venv*) cria uma pasta com uma cópia isolada do interpretador Python. Quando você o ativa, qualquer biblioteca instalada com o `pip` fica restrita a esse ambiente, mantendo seu sistema global limpo e garantindo que o projeto tenha exatamente as dependências de que precisa para funcionar.

Para criar e ativar o ambiente virtual, execute os seguintes comandos no terminal:

```bash
# Comando para criar o ambiente virtual (uma pasta chamada "venv" será criada)
python -m venv venv

# Ativar o ambiente virtual
# No Windows:
.\venv\Scripts\activate
# No macOS/Linux:
source venv/bin/activate
```

Após a ativação, você verá `(venv)` no início da linha do seu terminal.

### 3\. Instalando as Dependências

As dependências do projeto estão listadas no arquivo `requirements.txt`. Este arquivo permite instalar todas as bibliotecas necessárias de uma só vez.

**O que é o arquivo `requirements.txt`?**

> É um arquivo de texto que lista todos os pacotes Python dos quais seu projeto depende para funcionar. Usar este arquivo garante que qualquer pessoa que for rodar o projeto instale exatamente as mesmas versões das bibliotecas que você usou, garantindo a consistência do ambiente e a reprodutibilidade do projeto.

Com o ambiente virtual ativado, instale as dependências com o seguinte comando:

```bash
pip install -r requirements.txt
```

## 🎮 Como Usar

Com o ambiente e as dependências devidamente configurados, você pode executar a simulação diretamente pelo terminal.

Execute o script `main.py` com o seguinte comando:

```bash
python main.py
```

A simulação será executada por um período padrão de 10 segundos. O terminal exibirá em tempo real as ações de cada filósofo: pensando, tentando pegar os garfos, comendo e liberando os garfos.

### Exemplo de Saída

Ao final da execução, serão exibidas as estatísticas consolidadas:

```
==================================================
===== INÍCIO DA SIMULAÇÃO DO JANTAR DOS FILÓSOFOS ====
==================================================

[Filósofo 1] Pensando...
[Filósofo 2] Pensando...
[Filósofo 3] Pensando...
...
[Filósofo 4] Pegou o garfo esquerdo
[Filósofo 4] Falha ao pegar o garfo direito
[Filósofo 4] Só ficou com o garfo esquerdo — largando e voltando a pensar
...
[Filósofo 2] Tem os dois garfos, começando a comer
[Filósofo 2] Terminou de comer (873.12 ms)
...
--------------------------------------------------
Tempo total de execução: 10.02 segundos
Estatísticas por filósofo:
Filósofo     Refeições  Tempo (ms)
--------------------------------------------------
Filósofo 1   4          2450.13
Filósofo 2   3          1890.45
Filósofo 3   4          2910.77
Filósofo 4   3          2005.31
Filósofo 5   3          2211.98
--------------------------------------------------
```

## 👥 Autores

Este projeto foi desenvolvido com a colaboração de:

  * **Alisson Brito da Silva** - [GitHub](https://www.google.com/search?q=https://github.com/arissusilva) | [LinkedIn](https://www.google.com/search?q=https://www.linkedin.com/in/alisson-brito-da-silva-2a740a227/)
  * **Caiane Santos da Silva** - [GitHub](https://www.google.com/search?q=https://github.com/caianesantos) | [LinkedIn](https://www.google.com/search?q=https://www.linkedin.com/in/caianesantos/)
  * **Caio Fábio Alves Castro** - [GitHub](https://www.google.com/search?q=https://github.com/cai0-castr0) | [LinkedIn](https://www.google.com/search?q=https://www.linkedin.com/in/caiocastro/)
   * **Igor Santos Machado de Souza** - [GitHub](https://www.google.com/search?q=https://github.com/souzalift) | [LinkedIn](https://www.google.com/search?q=https://www.linkedin.com/in/Souzalift/)
    * **Meilin Ribeiro Batista** - [GitHub](https://www.google.com/search?q=https://github.com/meilinrb) | [LinkedIn](https://www.google.com/search?q=https://www.linkedin.com/in/meilin-batista-ba501022a/)

## 🤝 Como Contribuir

Contribuições são sempre bem-vindas\! Se você tem ideias para melhorar este projeto, como otimizar o algoritmo ou adicionar novas funcionalidades, sinta-se à vontade para colaborar.

1.  **Faça um Fork** deste repositório.
2.  Crie uma nova **Branch** para sua funcionalidade (`git checkout -b feature/minha-feature`).
3.  Faça o **Commit** de suas alterações (`git commit -m 'feat: Adiciona minha feature'`).
4.  Envie suas alterações para o seu fork (`git push origin feature/minha-feature`).
5.  Abra um **Pull Request** para que sua contribuição possa ser revisada.

## 📜 Licença

Este projeto está licenciado sob a Licença MIT. Veja o arquivo `LICENSE` para mais detalhes.