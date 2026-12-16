# Agente de Triagem de E-mails

Agente de IA que lê uma caixa de e-mail de **teste**, classifica, aplica rótulos e cria **rascunhos** de resposta. Nunca envia nem apaga.

## Loop do agente
| Etapa | O que acontece | Onde no código |
|---|---|---|
| Perceber | Lista não lidos e lê cada mensagem | `list_unread`, `get_message` |
| Raciocinar | O LLM classifica e decide a ação | `triar_email` (prompt `SYSTEM`) |
| Agir | Aplica rótulo `Triagem/<categoria>` e cria rascunho | `apply_label`, `create_draft` |
| Observar | Confere no Gmail se rótulo/rascunho existem | `verify_result` |

## Segurança
- Use apenas uma conta Gmail criada para o exercício.
- Não há ferramenta de envio ou exclusão. O humano revisa a pasta Rascunhos e envia manualmente.
- Conteúdo de e-mail é tratado como dado (defesa contra prompt injection).

## Como rodar
1. Crie um projeto no Google Cloud, ative a **Gmail API** e baixe o OAuth *Desktop* como `credentials.json` (adicione a conta de teste como usuário de teste).
2. `pip install -r requirements.txt`
3. `export ANTHROPIC_API_KEY=...`
4. `python agent.py --max 10` (o primeiro uso abre o navegador para autorizar).

## Monitorização
- `agent.log`: log legível com ERRO/ALERTA.
- `audit.jsonl`: uma linha por chamada de ferramenta/LLM (tempo, tokens, sucesso).
- Rótulos `Triagem/*` no Gmail mostram o resultado; `Triagem/Revisar` é a fila humana.
