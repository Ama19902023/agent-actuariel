# 🤖 Agent Actuariel IA

Agent IA spécialisé en actuariat, propulsé par **Llama 3.1 8B** en local sur **RTX 5060**.

## 🎯 Domaines couverts
- IFRS 17 (BBA, PAA, VFA)
- Solvency II (SCR, MCR, ORSA)
- Provisions techniques
- ALM / Duration
- Embedded Value

## 🛠️ Stack technique
- **LLM** : Llama 3.1 8B via Ollama (100% local)
- **Orchestration** : LangChain
- **Interface** : Streamlit
- **GPU** : NVIDIA RTX 5060 + CUDA 12.8

## 🚀 Installation

```bash
git clone https://github.com/Ama19902023/agent-actuariel.git
cd agent-actuariel
pip install -r requirements.txt
ollama pull llama3.1:8b
streamlit run src/app.py
```

## 👤 Auteur
Amine Meddour — Actuaire Senior | IFRS 17 | Solvency II | IA