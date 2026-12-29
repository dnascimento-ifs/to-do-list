# Relatório de Aquecimento para o Sprint

**Projeto**: To-Do List

**Período**: 25 - 28 de dezembro de 2026

**Tecnologia**: Python

**Objetivo**: Aquecimento para o sprint diagnóstico

## Objetivo do Aquecimento
- Me preparar para o ritmo diário do Sprint;
- Entender se eu gosto de construir e corrigir software;
- Experimentar desenvolver uma aplicação simples;
- Praticar Python;
  - Saber se eu ainda lembro a sintaxe básica da linguagem;
  - Saber se eu quero continuar com a linguagem;
  - Saber se eu sei buscar soluções na linguagem, não pegar elas prontas.
- Praticar minha lógica de programação;
- Observar minhas difilcudades.

## Problema Escolhido
`Um problema simples, muitas pessoas tem dificuldade de lembrar da tarefas que precisam fazer, de acompanhar quais já foram realizadas e organizar elas, por isso resolvi desenvolver uma aplicação de lista de tarefas para ajudar os usuários a lembrar, acompanhar e organizar seus afazeres do dia a dia.`

**Por que uma To-Do List?**
Eu escolhi resolver esse problema porque;
  - Escopo relativamente pequeno;
  - Dor fácil de entender;
  - Permite praticar entrada/saída, estado e persistência de dados (2 assuntos novos para mim);
  - Precisa de funcionalidades simples que permitem ver o resultado rápido (3 dias).

## Escopo Inicial - Funcionalidades que Planejei
- Criar Tarefa;
- Visualizar a Lista de Tarefas;
- Editar dados básicos como estado e descrição de uma tarefa;
- Excluir Tarefas;
- Salvar manualmente as alterações.

## Modelo de Dados
```
{
    "id_tarefa": "0",   
    "descricao_tarefa": "Terminar o Projeto",
    "estado_tarefa": "Concluído"
}
```

- ID: Identificador, serve para saber em que tarefa efetuar as operações;

- Descrição: Descreve a tarefa que precisa ser efetuada;

- Estado: Estado de conclusão, pendente ou concluída;

As tarefas são salvas na lista interna `lista_tarefas` dentro do código, e armazenada no arquivo `lista_tarefas.json`, armazenadas através de manipulação de dados via json local para a persistência de dados.

## O Que Foi Implementado
- Menu principal;
- Criação de tarefas;
- Visualização de tarefas;
- Edição de tarefas via ID;
  - Menu de edição;
    - Editar estado de tarefas;
    - Editar descrição de tarefas.
- Exclusão de tarefas via ID;
- Armazenamento via JSON;
- Persistência de dados automática;
  - Função para salvar alterações.

 **Estrutura do Projeto**:
 ```
 to-do-list/
├── main.py
├── salvar.py
├── lista_tarefas.json
└── README.md
```

## Decisões Técnicas
- Python porque foi a linguagem escolhida para o projeto;

- Via terminal porque o objetivo era focar na lógica;

- O uso de dicionários para as tarefas por ser similar a um JSON;

- O uso de listas para armazenar e facilitar o acesso à várias tarefas;

- JSON porque a persistência fica mais simples;

- A separação da função `salvar()` para evitar repetir de mais e permitir salvar automático;

- O uso de menus para facilitar concluir a aplicação e ver as metas alcançadas;

- A escolha das operações para seguir em formato de CRUD, permitindo uma manipulação melhor.

## Dificuldades Encontradas
- Como solucionar a dor pondo ela em formato de código;

- Decidir o que entrava no MVP;

- Decidir quais operações deveriam entrar no menu;

- Como manipular os IDs nas operações;

- Como salvar os dados via JSON;

- Como estruturar a "telas" dos menus e suas operações informando ID.

Em geral foram dificuldades relacionadas a como transformar ideia em código e como organizar isso, e sobre como manipular estruturar de dados, armazenamento via JSON, que são temas que eu não domino bem.

## Problemas Observado Atuais
- README simples;

- Tratamento de erros de entrada de dados inválidas;

- Falta uma documentação completa e eficiente.

Em geral os outros "erros" são simplesmente código simples que usa "gambiarras" para funcionar, legibilidade, código repetitivo, e a UI que está muito repetitiva, simples e difícil de ler.

## Aprendizados
- Armazenar dados fora do meu programa e após ele encerrar, e a acessar esses dados;

- Revisei como desmembrar problemas em tarefas para resolver com o computador;

- Estou desenvolvendo o hábito de não pesquisar soluções prontas, ler a documentação, "quebrar a cabeça" até o limite que consigo;

- Manipular JSON e construir modelo de dados;

- Entendi melhor como funciona o ciclo do desenvolvimento de um software;

- Entendi porque documentar código é importante;

- Entendi porque funções pessoasi são essenciais no dia a dia;

- Entendi porque legibilidade conta;

- Entendi porque é necessário ir implementando uma funcionalidade por vez;

- Entendi porque ter uma documentação de como o programa deve se comportar é importante;

- Entendi porque entender a dor do cliente é importante para desenvolver o software;

- Entendi porque estudar lógica de programação e focar em uma linguagem por vez é importante.

Sinto que estou mais preparado para desenvolver outros projetos, e mais rápido gastando menos energia desnecessária, e preparado para aprender novos assuntos por conta própria, entendi que a IA é importante para planejar e somente codar aquilo que eu sei resolver sozinho, mas muito útil, igualmente a falar o uso do github e do git, que preciso entender mais, preciso desenvolver meu inglês melhor e aprender a construir minhas documentações e registros, via markdown por exemplo.

## Avaliação pessoal

### O que foi fácil?
Planejar e ir testando aos poucos.

### O que exigiu mais consulta?
O uso de JSON e manipulação de estruturas de dados do Python.

### O que foi difícil, mas interessante?
Salvar dados fora do programa e usar ele depois dentro do mesmo programa, curti muito a desmembrar o problema, adorei planejar e fazer o entendimento do problema para saber o que eu precisava implementar.

### O que foi apenas cansativo?
Refatorar código por uma única alteração num trecho que quebrava todo o resto e ler código repetido.

### Em que momento senti vontade de continuar?
Quando estava construindo e testando para pensar em outras soluções para resolve rum bug.

### Que tipo de tarefa gostei mais?
Testar as operações, gostei muito de ir atrás da resposta pela documentação e em último caso pesquisando somente por vídeos extremamente necessários para entender o que eu deveria fazer, gostei de entender o problema e planejar o comportamento, definir escopo etc.

### O que ainda não sei avaliar?
Se tenho experiência suficiente usando estruturas de dados do Python, usando JSON e o módulo `json`, até que ponto eu preciso ir com meu inglês para passar em entrevistas e etc.

| Aspecto | Nota | Observação |
|---|---:|---|
| Criar funcionalidades | 4 | Gostei de ver o programa respondendo, mas ainda tenho dificuldade para definir elas |
| Organizar o código | 3 | Entendi a importância, até foi legal, mas ainda tenho dúvidas e é massante |
| Persistência | 3 | Curti muito entender como salvar o dados fora do programa, mas sinto que estou muito no raso |
| Corrigir erros | 4 | Gostei de descobrir a causa dos problemas, mas sinto que me baguncei onde testar nos arquivos e a corrigir tudo |

## Relação com o Sprint Inicial

O projeto permitiu praticar lógica, estruturas de dados, entrada de usuário,
estado de uma tarefa e persistência básica.

Ele não avaliou ainda desenvolvimento web, APIs, autenticação ou segurança
aplicada. Essas áreas serão exploradas no sprint por meio do EnvCheck e das
atividades previstas para os ciclos seguintes.

## Próximos Passos
- O projeto foi fechado pelo prazo, mas posso voltar nele depois;

- Definir bem dificuldades e assuntos que preciso estudar com profundidade;

- Iniciar o Sprint de 30 dias.
