# Interrogatorio — Sistema de Investigacao Criminal

Jogo de investigacao criminal onde voce interroga suspeitos controlados por IA.

## Como rodar

### 1. Instalar dependencias

```
cd backend
python -m pip install -r requirements.txt
python -m pip install gtts python-dotenv
```

### 2. Configurar a chave do Groq

Crie o arquivo `backend/.env` com:

```
GROQ_API_KEY=sua_chave_aqui
```

Obtenha sua chave em: https://console.groq.com/keys

### 3. Iniciar o servidor

```
cd backend
python -m uvicorn main:app --reload --port 8000
```

### 4. Abrir no navegador

```
http://localhost:8000
```

> Nao abra os arquivos HTML diretamente. Use sempre o endereco acima.

---

## Estrutura

```
crime/
├── backend/
│   ├── main.py          — servidor FastAPI
│   ├── case_data.py     — caso, suspeitos e evidencias (verdade fixa)
│   ├── ai_suspect.py    — motor de IA (configure modelo e chave aqui)
│   ├── requirements.txt
│   ├── .env             — chave da API (nao enviar ao GitHub)
│   └── investigation.db — banco criado automaticamente
└── frontend/
    ├── index.html       — dashboard
    ├── suspects.html    — lista de suspeitos
    ├── interrogation.html — sala de interrogatorio (voz + audio)
    ├── evidence.html    — central de evidencias
    ├── timeline.html    — linha do tempo
    ├── conclusion.html  — acusacao final
    ├── style.css
    └── app.js
```

## Funcionalidades

- Interrogatorio por texto ou voz (microfone)
- Respostas dos suspeitos em audio (gTTS)
- 3 suspeitos com personalidades diferentes
- 12 evidencias
- Linha do tempo com inconsistencias
- Sistema de acusacao com avaliacao final

## Modelo de IA

Configurado em `backend/ai_suspect.py`:

```python
GROQ_MODEL = "llama-3.1-8b-instant"
```

Modelos disponiveis: https://console.groq.com/docs/models
