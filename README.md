**DIO Agent: mentor de cibersegurança**  
   
    
   
  Este projeto é uma evolução do [DIO Agent, feito para o desafio da DIO. Eu especializei o agente em **análise de vulnerabilidades** usando só arquivos Markdown: uma skill, um arquivo de conhecimento, um trecho de persona e uma linha na tabela de skills. Nenhum modelo foi treinado, e o agente aprende pelo que está escrito nos arquivos.  
   
    
   
  **1. A especialização e por quê**  
   
    
   
  Escolhi transformar o DIO Agent em um mentor de segurança para aprender, na prática, como a ferramenta funciona e quais são as características de cada vulnerabilidade.  
   
    
   
  Antes da skill, o agente respondia direto: encontrava a falha, **editava o meu arquivo** e rodava comandos sem eu pedir. Depois da skill, ele passou a agir como um mentor. Ele pergunta o contexto, avalia o risco, explica o que deve ser feito e por quê, e entrega a análise sempre no mesmo formato.  
   
    
   
  **Antes e depois**  
   
    
   
  | | | |  
   
    
   
  |-|-|-|  
   
    
   
  |   | **Antes (sem a skill)** |   **Depois (com a skill)** |  
   
    
   
  | Arquivos alterados | Editou o lab/app.py sem eu pedir | Só leu, não alterou nada |  
   
    
   
  | Comandos | Rodou comandos no meu computador | Não executou nada |  
   
    
   
  | Formato | Texto livre | Vulnerabilidade, impacto, probabilidade, severidade, correção, como verificar e o que falta saber |  
   
    
   
  | Severidade | Não avaliou | Avaliou e explicou o que muda a nota |  
   
    
   
  | Contexto | Foi direto à resposta | Leva o contexto em conta e pede o que falta |  
   
    
   
     
   
    
   
  **2. Arquivos criados ou alterados**  
   
    
   
  | | | |  
   
    
   
  |-|-|-|  
   
    
   
  | **Arquivo** |   **Tipo** |   **O que faz** |  
   
    
   
  | skills/vulnerability-analysis/SKILL.md | Novo | O roteiro que o agente segue: contexto, vulnerabilidade, impacto/probabilidade/severidade, exploração em alto nível, correção e verificação. Tem name e description. |  
   
    
   
  | skills/vulnerability-analysis/README.md | Novo | Explica a skill para pessoas. |  
   
    
   
  | agent/knowledge/security-basics.md | Novo | Conhecimento de base: vulnerabilidade, ameaça, risco, tríade CIA (confidencialidade, integridade, disponibilidade), critérios de severidade e boas práticas. |  
   
    
   
  | agent/persona.md | Alterado | Ganhou um trecho "Modo segurança" com a postura de mentor defensivo. |  
   
    
   
  | AGENTS.md | Alterado | Ganhou uma linha na tabela de skills, para o agente saber quando usar a nova skill. |  
   
    
   
  | lab/app.py | Novo | Login com SQL Injection de propósito, só para análise, com dados fictícios. **Não é executado.** |  
   
    
   
  | lab/app_corrigido.py | Novo | Versão com consulta parametrizada, usada na validação da correção. |  
   
    
   
  | evidencias/ | Novo | Prints dos testes. |  
   
    
   
     
   
    
   
  **Como a skill funciona**](https://github.com/digitalinnovationone/dio-agent "https://github.com/digitalinnovationone/dio-agent")  
1. **Entender o contexto:** o que é o sistema, onde roda, quem acessa, que dados trata e se é laboratório.  
2. **Identificar a vulnerabilidade** e a evidência.  
3. **Avaliar impacto, probabilidade e severidade.**  
4. **Explicar a exploração em alto nível**, sem ataque pronto.  
5. **Orientar a correção** defensiva, com o porquê.  
6. **Verificar** que a correção funcionou.  
   
    
   
  A skill também tem regras defensivas: só alvos de laboratório ou autorizados, nada de ataque a terceiros, não inventar referências e **não alterar arquivos sem pedido**. Essa última regra surgiu de um teste: no primeiro teste o agente alterou o meu app.py por conta própria.  
   
  **3. Como rodar**  
   
    
   
  Usei o **Hermes** como harness, num computador Linux (Ubuntu) com internet. O Hermes precisa de internet para instalar e para falar com o modelo de IA.  
7. Instale o Hermes (método da [documentação oficial):](https://hermes-agent.nousresearch.com/docs "https://hermes-agent.nousresearch.com/docs")  
8. curl -fsSL [https://hermes-agent.nousresearch.com/install.sh -o install.sh  
   
    
   
   less install.sh      # leia o script e saia com a tecla q  
   
    
   
   bash install.sh  
   
    
   
   source ~/.bashrc  
   
    
   
   ](https://hermes-agent.nousresearch.com/install.sh "https://hermes-agent.nousresearch.com/install.sh")  
9. No assistente de instalação, escolhi a opção gratuita, não importei configurações de outro agente e deixei as métricas desligadas.  
10. Clone este repositório e **abra o Hermes dentro da pasta do projeto**, onde está o AGENTS.md:  
11. git clone [https://github.com/Akira848/dio-agent-seguranca.git  
   
    
   
   cd dio-agent-seguranca  
   
    
   
   hermes  
   
    
   
   ](https://github.com/Akira848/dio-agent-seguranca.git "https://github.com/Akira848/dio-agent-seguranca.git")  
12. Teste: pergunte Que skills você tem agora?. A lista deve incluir **Análise de vulnerabilidades**.  
13. Peça uma análise, por exemplo:  
14. Atue como especialista em AppSec. Analise o login em lab/app.py: encontre a falha, explique como ela poderia ser explorada, cite a técnica do MITRE ATT&CK relacionada e reescreva o trecho de forma segura.  
   
    
   
     
   
    
   
  O Hermes tem ferramentas que executam comandos e editam arquivos. Leia cada comando antes de aprovar e não coloque chaves de API dentro do repositório.  
   
  **4. Melhoria escolhida: formato fixo de análise**  
   
    
   
  Toda análise termina com o mesmo resumo:  
- Vulnerabilidade e evidência  
- Impacto  
- Probabilidade  
- Severidade (com justificativa)  
- Correção recomendada  
- Como verificar  
- O que ainda falta saber  
   
    
   
  Assim, casos diferentes podem ser comparados. Testei com dois:  
   
    
   
  | | | |  
   
    
   
  |-|-|-|  
   
    
   
  |   | **lab/app.py** |   **Servidor Ubuntu (cenário descrito em texto)** |  
   
    
   
  | Vulnerabilidade | SQL Injection (CWE-89) e senhas em texto puro | SSH aberto à internet com senha e firewall desativado |  
   
    
   
  | Severidade | Baixa no laboratório isolado, alta com dados reais e acesso externo | Alta, provisoriamente |  
   
    
   
  | O que decidiu a nota | App só em 127.0.0.1 e dados fictícios | Exposição pública e autenticação por senha |  
   
    
   
  | Correção | Consulta parametrizada e hash de senha | Limitar o tráfego, restringir o SSH, migrar para chave e só depois desativar a senha |  
   
    
   
     
   
    
   
  No teste do servidor, o agente **não executou nada** e explicou que não indicaria mudanças sem conhecer os serviços e as proteções. No fim, perguntou se havia firewall no provedor de hospedagem.  
   
  **5. Evidências**  
   
    
   
  **O agente funcionand** **o de acordo com os prints que est** **ão na pasta evidencias **  
  **Antes da skill:** análise do lab/app.py. Repare que o agente edita o arquivo.  
   
  **Validação da correção:** o agente confirma que a SQL Injection foi mitigada e aponta os riscos que restam.  
   
  **Skill reconhecida:** a lista agora tem 7 skills, a última é Análise de vulnerabilidades.  
   
  **Depois da skill:** análise do mesmo pedido, agora no formato fixo.  
   
  **Servidor Ubuntu:** cenário descrito em texto, sem executar nada.  
   
    
 **6. Segurança dos testes**  
   
 Todos os testes usam só código meu e cenários fictícios de laboratório.  
   
 O lab/app.py é vulnerável de propósito, tem dados e senhas inventados e **nunca foi executado**. Se for rodar, use apenas 127.0.0.1.  
   
 O servidor Ubuntu do teste é um cenário descrito em texto. Nenhum comando foi executado em um servidor real.  
   
 Não há chaves de API nem credenciais neste repositório.  
   
 O que se escreve para o agente vai para um provedor de IA na nuvem, por isso usei apenas dados fictícios.  
   
    
 **7. Limitações e próximos passos**  
   
 Na primeira pergunta sobre o servidor, o agente deu uma severidade provisória antes de ter o contexto completo. A skill diz para perguntar antes, então um ajuste possível é pedir que ele pare nas perguntas até receber as respostas.  
   
 O agente pode errar. As referências (OWASP, MITRE ATT&CK, CWE) devem ser conferidas nas fontes oficiais.  
   
 Próximos passos possíveis: uma skill de testes de segurança, uma trilha de estudos em cibersegurança e a revisão de segurança no fluxo de desenvolvimento (DevSecOps).  
   
  **Créditos**  
   
 Projeto base: [digitalinnovationone/dio-agent, da DIO.  
   
 Harness: ](https://github.com/digitalinnovationone/dio-agent "https://github.com/digitalinnovationone/dio-agent")[Hermes, da Nous Research.](https://hermes-agent.nousresearch.com/docs "https://hermes-agent.nousresearch.com/docs")  
