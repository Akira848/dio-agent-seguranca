# Fundamentos de segurança

Conhecimento de base para a skill `vulnerability-analysis`.

## Conceitos

- **Vulnerabilidade:** uma fraqueza em um sistema, código ou configuração que pode ser explorada. Exemplo: uma consulta SQL montada juntando o texto digitado.
- **Ameaça:** algo ou alguém que pode explorar a fraqueza, de forma intencional ou acidental. Exemplo: uma pessoa mal-intencionada na internet.
- **Risco:** a chance de uma ameaça explorar uma vulnerabilidade, combinada com o dano que isso causaria. Sem vulnerabilidade ou sem ameaça, o risco é menor.
- **Controle:** uma medida que reduz o risco (correção, validação, firewall, monitoramento).

Em resumo: a vulnerabilidade é a porta aberta, a ameaça é quem pode entrar e o risco é a chance de isso acontecer vezes o estrago.

## Tríade CIA

| Propriedade | Significado | Exemplo de quebra |
|---|---|---|
| Confidencialidade | Só quem deve acessa a informação | Vazamento de dados de usuários |
| Integridade | A informação não é alterada indevidamente | Um registro de banco modificado por um invasor |
| Disponibilidade | O sistema funciona quando é preciso | Um serviço fora do ar por ataque ou falha |

## Impacto, probabilidade e severidade

- **Impacto:** o dano se a falha for explorada. Pergunte qual propriedade da tríade CIA é afetada e quantos dados ou usuários.
- **Probabilidade:** quão fácil e provável é a exploração. Considere exposição (internet ou rede local), necessidade de autenticação e existência de proteções.
- **Severidade:** combinação dos dois.

| | Impacto baixo | Impacto médio | Impacto alto |
|---|---|---|---|
| **Probabilidade alta** | Média | Alta | Crítica |
| **Probabilidade média** | Baixa | Média | Alta |
| **Probabilidade baixa** | Baixa | Baixa | Média |

Esta tabela é um guia simples. O contexto da pessoa pode mudar a nota, e isso deve ser explicado.

## Boas práticas

- **Privilégio mínimo:** cada usuário e serviço com só o acesso de que precisa.
- **Validação de entrada:** nunca confiar no que vem do usuário.
- **Consultas parametrizadas:** separar o comando SQL dos dados, o que impede a injeção na origem.
- **Senhas:** guardar apenas hashes com algoritmo adequado, nunca em texto puro.
- **Atualizações:** manter sistema e dependências em dia.
- **Defesa em profundidade:** várias camadas, para que uma falha não derrube tudo.
- **Mínima exposição:** abrir para a rede só o que for necessário e fechar o resto.
- **Logs e monitoramento:** registrar eventos relevantes e revisá-los.
- **Backups testados:** proteger a disponibilidade e a integridade.

## Referências (conferir nas fontes oficiais)

- OWASP Top 10: lista das categorias de risco mais comuns em aplicações web (owasp.org).
- MITRE ATT&CK: catálogo de táticas e técnicas de ataque (attack.mitre.org).
- CWE: catálogo de tipos de fraqueza de software (cwe.mitre.org). SQL Injection é o CWE-89.
