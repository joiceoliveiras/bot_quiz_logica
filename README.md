# Quiz Bot de Lógica

## 📌 Sobre o Projeto
bot de quiz no terminal, feito em Python, que lê questões de um arquivo `questoes.json`, aplica perguntas ao usuário e corrige automaticamente as respostas, exibindo a explicação correta.  

## 🚀 O que Aprendi
- Como usar arquivos JSON para armazenar dados estruturados (questões, alternativas e respostas).
- Como ler arquivos com Python (`open`, `json.load`).
- Como embaralhar perguntas com `random.shuffle`.
- Como trabalhar com loops e listas para exibir questões uma a uma.
- Como criar funções para organizar melhor o código (`carregar_questoes`, `aplicar_quiz`).
- Como deixar o programa interativo no terminal (`input`, mensagens do bot).
- Pequenos detalhes de usabilidade, como:
  - Normalizar resposta (`.strip().upper()`)
  - Mostrar explicações após cada questão
  - Pausar o fluxo para dar efeito de “bot” (`time.sleep`)

## 📂 Estrutura de Arquivos
quiz-bot/
│── questoes.json # Banco de questões de lógica
│── quiz_bot.py # Código principal do bot
│── README.md # Este arquivo


## 💻 Como Executar
- Clone este repositório ou baixe os arquivos.  
- Certifique-se de ter Python 3 instalado.  
- No terminal, vá até a pasta e rode:  

- Escolha quantas questões responder e jogue no terminal. 🎉

## 🎯 Próximos Passos
- Embaralhar as alternativas (A, B, C, D) a cada execução.
- Salvar desempenho (acertos/erros) em um relatório CSV.
- Criar um banco maior de questões de lógica e programação.
