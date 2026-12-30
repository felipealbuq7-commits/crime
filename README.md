# Interrogatório — Sistema de Investigação Criminal

## Como rodar

### 1. Instalar dependências

```
cd backend
pip install -r requirements.txt
```

### 2. Configurar o Ollama

No arquivo `backend/ai_suspect.py`, localize o bloco marcado com `CONFIGURE AQUI` e ajuste:

```python
OLLAMA_BASE_URL = "http://localhost:11434"   # endereço do seu Ollama
OLLAMA_MODEL    = "llama3"                   # modelo instalado (ex: llama3, mistral, gemma2)
```

Para instalar um modelo no Ollama (no terminal):
```
ollama pull llama3
```

Para iniciar o Ollama (no terminal):
```
ollama serve
```

### 3. Iniciar o servidor

```
cd backend
uvicorn main:app --reload --port 8000
```

### 4. Abrir o site

Acesse no navegador: http://localhost:8000

---

## Estrutura

```
crime/
├── backend/
│   ├── main.py          ← servidor FastAPI
│   ├── case_data.py     ← o caso, suspeitos e evidências (verdade fixa)
│   ├── ai_suspect.py    ← motor de IA + CONFIGURAÇÃO DO OLLAMA
│   ├── requirements.txt
│   └── investigation.db ← banco criado automaticamente
└── frontend/
    ├── index.html       ← dashboard
    ├── suspects.html    ← lista de suspeitos
    ├── interrogation.html ← sala de interrogatório
    ├── evidence.html    ← central de evidências
    ├── timeline.html    ← linha do tempo
    ├── conclusion.html  ← acusação final
    ├── style.css
    └── app.js
```

## Onde configurar a API

**Arquivo:** `backend/ai_suspect.py`
**Linha:** procure o comentário `# CONFIGURE AQUI`
