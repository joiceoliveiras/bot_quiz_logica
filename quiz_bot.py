import json
import random
import time

def bot_msg(msg, delay=0.8):
    print(f"[Bot 🤖]: {msg}")
    time.sleep(delay)

def carregar_questoes(caminho="questoes.json"):
    with open(caminho, "r", encoding="utf-8") as f:
        questoes = json.load(f)
    return questoes

def aplicar_quiz(questoes):
    bot_msg("Quantas questões você quer responder?")
    qtd = int(input("👉 Digite um número: "))

    perguntas = questoes.copy()
    random.shuffle(perguntas)

    acertos = 0

    for i, q in enumerate(perguntas[:qtd], start=1):
        print("\n" + "-" * 40)
        bot_msg(f"Questão {i}: {q['enunciado']}")

        for alt in q["alternativas"]:
            print(alt)

        resp = input("👉 Sua resposta (A/B/C/D): ").strip().upper()

        if resp == q["resposta"]:
            bot_msg("✅ Correto!")
            acertos += 1
        else:
            bot_msg(f"❌ Errado! A resposta certa era {q['resposta']}")

        bot_msg(f"💡 Explicação: {q['explicacao']}")

    print("\n" + "=" * 40)
    bot_msg(f"Fim do quiz! Você acertou {acertos}/{qtd}.")

if __name__ == "__main__":
    questoes = carregar_questoes()
    aplicar_quiz(questoes)
