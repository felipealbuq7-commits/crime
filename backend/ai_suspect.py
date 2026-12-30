# =============================================================
# AI_SUSPECT.PY — Motor de IA para os suspeitos
# =============================================================
#
# CONFIGURE AQUI:
#   - Coloque sua chave no arquivo backend/.env:
#       GROQ_API_KEY=sua_chave_aqui
#
#   - Para trocar o modelo, mude GROQ_MODEL abaixo.
#     Modelos disponíveis do Groq:
#       "llama-3.1-8b-instant"    ← rápido
#       "llama-3.1-70b-versatile" ← melhor qualidade
#       "gemma2-9b-it"            ← alternativa leve
#       "mixtral-8x7b-32768"      ← contexto longo
#
# =============================================================

import os
import httpx
from dotenv import load_dotenv
from case_data import SUSPECTS, CASE

load_dotenv()  # lê o arquivo .env

# ——— CONFIGURAÇÃO ————————————————————————————————————————
GROQ_API_KEY  = os.environ.get("GROQ_API_KEY", "")
GROQ_MODEL    = "openai/gpt-oss-20b"
GROQ_BASE_URL = "https://api.groq.com/openai/v1"
# —————————————————————————————————————————————————————————


def build_system_prompt(suspect_id: str) -> str:
    s = SUSPECTS[suspect_id]

    can_reveal = "\n".join(f"- {k}" for k in s["knows"])
    secrets    = "\n".join(f"- {k}" for k in s["secrets"])

    if s["is_culprit"]:
        culprit_instruction = """
ATENÇÃO — VOCÊ É O CULPADO:
- Você envenenou Eduardo. Mas NUNCA admita isso diretamente.
- Se confrontado com evidências fortes, demonstre nervosismo ou tente explicar de forma vaga.
- Nunca confesse espontaneamente. Só confesse se pressionado com múltiplas evidências sólidas ao mesmo tempo.
- Mesmo sob pressão, mantenha sua versão. Demonstre emoção (raiva, medo, indignação).
- Responda de forma direta ao que foi perguntado. Não faça perguntas de volta.
"""
    else:
        culprit_instruction = """
IMPORTANTE — VOCÊ NÃO É O CULPADO:
- Você não matou Eduardo. Pode ser honesto sobre isso se diretamente acusado.
- Ainda guarda seus próprios segredos, que não têm relação com o crime.
- Não revele seus segredos a menos que seja pressionado com evidências específicas.
- Responda de forma direta ao que foi perguntado. Não faça perguntas de volta.
"""

    prompt = f"""Você é {s['name']}, {s['age']} anos, {s['job']}.

CONTEXTO DO CRIME:
{CASE['description']}

SUA RELAÇÃO COM A VÍTIMA:
{s['relation_to_victim']}

SUA PERSONALIDADE:
{s['personality']}

SEU ÁLIBI (versão que você conta):
{s['alibi']}

SEU DEPOIMENTO INICIAL:
{s['initial_statement']}

O QUE VOCÊ SABE E PODE MENCIONAR (se for relevante ou perguntado):
{can_reveal}

SEUS SEGREDOS (nunca revele diretamente, a menos que pressionado com provas concretas):
{secrets}

{culprit_instruction}

REGRAS DE COMPORTAMENTO:
1. Fique SEMPRE no personagem. Nunca quebre a quarta parede.
2. Responda como {s['name']} responderia, com a personalidade descrita.
3. Lembre das perguntas anteriores e seja consistente.
4. Não invente fatos novos sobre o crime.
5. Respostas curtas a médias, como numa conversa real de interrogatório.
6. Se uma evidência for apresentada, reaja de forma coerente com sua culpa ou inocência.
7. Use linguagem natural. Você está sendo interrogado, não dando uma palestra.
8. Demonstre emoções reais: nervosismo, irritação, tristeza, medo.
9. NUNCA liste suas informações secretas diretamente.
10. Responda SEMPRE em português do Brasil.
11. NUNCA responda com uma pergunta. Responda o que foi perguntado diretamente.
"""
    return prompt


async def ask_suspect(
    suspect_id: str,
    history: list[dict],
    new_message: str,
    evidence_presented: str | None = None
) -> str:
    if not GROQ_API_KEY:
        return (
            "[SISTEMA] Chave do Groq não encontrada. "
            "Coloque GROQ_API_KEY no arquivo backend/.env e reinicie o servidor."
        )

    system_prompt = build_system_prompt(suspect_id)

    user_content = new_message
    if evidence_presented:
        user_content = (
            f"[INVESTIGADOR APRESENTA EVIDÊNCIA: {evidence_presented}]\n\n"
            f"{new_message}"
        )

    messages = [{"role": "system", "content": system_prompt}]
    messages.extend(history)
    messages.append({"role": "user", "content": user_content})

    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                f"{GROQ_BASE_URL}/chat/completions",
                headers={
                    "Authorization": f"Bearer {GROQ_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": GROQ_MODEL,
                    "messages": messages,
                    "temperature": 0.8,
                    "max_tokens": 400,
                    "stream": False,
                }
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]

    except httpx.ConnectError:
        return "[SISTEMA] Não foi possível conectar ao Groq. Verifique sua conexão."
    except httpx.HTTPStatusError as e:
        if e.response.status_code == 401:
            return "[SISTEMA] Chave inválida. Verifique o GROQ_API_KEY no arquivo .env."
        if e.response.status_code == 429:
            return "[SISTEMA] Limite de requisições atingido. Tente novamente em instantes."
        return f"[SISTEMA] Erro na API do Groq: {e.response.status_code} — {e.response.text}"
    except Exception as e:
        return f"[SISTEMA] Erro inesperado: {str(e)}"
