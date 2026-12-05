"""Conjunto de treino (português) para os classificadores."""

DEFAULT_HOURS = {"backend": 6, "frontend": 5, "banco": 4, "devops": 3, "docs": 2}

_PRIORITY = {
    "alta": [
        "sistema fora do ar em producao urgente",
        "corrigir falha critica de seguranca imediatamente",
        "bug grave impede o login dos usuarios",
        "erro bloqueante no pagamento precisa de correcao hoje",
        "vazamento de dados precisa ser corrigido agora",
        "servidor caiu e clientes sem acesso",
        "prazo da entrega e amanha resolver pendencia final",
        "falha critica no banco de dados perda de dados",
        "hotfix urgente para erro em producao",
        "aplicacao travando para todos os usuarios",
        "corrigir erro que bloqueia a entrega final",
        "incidente de seguranca invasao detectada",
        "deploy quebrou o sistema reverter imediatamente",
        "cliente reclamou sistema indisponivel prioridade maxima",
        "bug critico bloqueia a apresentacao do projeto",
    ],
    "media": [
        "implementar nova funcionalidade de relatorios",
        "criar endpoint para listar tarefas",
        "melhorar o desempenho da consulta principal",
        "adicionar validacao nos formularios",
        "refatorar o modulo de autenticacao",
        "criar tela de cadastro de membros",
        "integrar sistema com servico externo",
        "escrever testes automatizados para a api",
        "ajustar layout da pagina inicial",
        "adicionar filtro por status na listagem",
        "configurar pipeline de integracao continua",
        "implementar paginacao nos resultados",
        "criar rotina de backup semanal",
        "atualizar dependencias do projeto",
        "implementar exportacao de dados em csv",
    ],
    "baixa": [
        "ajustar cor do botao secundario quando possivel",
        "corrigir erro de digitacao no rodape",
        "melhoria opcional no texto da tela de ajuda",
        "renomear variaveis para ficar mais legivel",
        "organizar arquivos antigos da pasta de documentos",
        "adicionar icone decorativo no menu",
        "limpar comentarios antigos do codigo",
        "avaliar nova biblioteca no futuro sem pressa",
        "alterar espacamento entre os cards de forma opcional",
        "atualizar foto de perfil da equipe na pagina sobre",
        "pequena melhoria estetica no cabecalho",
        "revisar ortografia da documentacao quando houver tempo",
        "sugestao de animacao suave no botao",
        "remover arquivo de teste nao utilizado",
        "trocar fonte do titulo se sobrar tempo",
    ],
}

_CATEGORY = {
    "backend": [
        "criar endpoint da api para cadastrar usuarios",
        "implementar regra de negocio no servidor",
        "corrigir erro na rota de autenticacao jwt",
        "criar servico de envio de email",
        "implementar validacao de dados na api rest",
        "integrar api externa de pagamento",
        "refatorar controller e camada de servico",
        "adicionar middleware de logs na aplicacao flask",
        "implementar fila de processamento assincrono",
        "criar endpoint de relatorios em json",
    ],
    "frontend": [
        "criar tela de login responsiva",
        "ajustar layout da pagina inicial com css",
        "implementar componente de tabela com filtros",
        "corrigir botao que nao responde ao clique",
        "melhorar a interface do formulario de cadastro",
        "adicionar grafico no dashboard",
        "implementar menu lateral e navegacao",
        "criar modal de confirmacao no navegador",
        "ajustar cores e fontes do tema escuro",
        "implementar busca com javascript na pagina",
    ],
    "banco": [
        "modelar tabelas do banco de dados",
        "criar migracao para adicionar coluna na tabela",
        "otimizar consulta sql lenta com indice",
        "corrigir relacionamento entre tabelas",
        "criar script de carga inicial de dados",
        "configurar backup do banco de dados",
        "criar view para o relatorio mensal no banco",
        "normalizar esquema e chaves estrangeiras",
        "ajustar procedure de consulta de estoque",
        "restaurar dados do banco a partir de dump",
    ],
    "devops": [
        "configurar pipeline de deploy no github actions",
        "criar dockerfile e docker compose do projeto",
        "configurar servidor e certificado https",
        "monitorar uso de memoria e cpu dos containers",
        "automatizar build e testes na integracao continua",
        "publicar aplicacao em ambiente de producao",
        "configurar variaveis de ambiente e segredos",
        "criar script de implantacao automatica",
        "ajustar proxy reverso nginx",
        "configurar logs centralizados da infraestrutura",
    ],
    "docs": [
        "escrever manual do usuario do sistema",
        "atualizar o readme com instrucoes de instalacao",
        "documentar a arquitetura do projeto",
        "criar guia de instalacao e execucao",
        "revisar a documentacao tecnica final",
        "escrever manual tecnico com diagramas",
        "documentar os endpoints da api",
        "preparar roteiro do video de apresentacao",
        "redigir relatorio final da disciplina",
        "descrever o modelo do banco de dados na documentacao",
    ],
}

_CATEGORY["backend"] += [
    "implementar autenticacao e autorizacao na api", "criar rota post para salvar pedido no servidor",
    "tratar excecoes e codigos http nos endpoints", "implementar cache de respostas da api",
    "criar servico que calcula regras de negocio", "adicionar rate limit nas rotas da api",
    "implementar upload de arquivos no servidor", "criar tarefa em segundo plano com celery",
]
_CATEGORY["frontend"] += [
    "criar pagina de perfil com html e css", "implementar formulario com validacao no navegador",
    "ajustar responsividade da interface no celular", "criar componente react de cartao",
    "melhorar a experiencia do usuario na tela inicial", "adicionar animacao e icones na interface",
    "corrigir layout quebrado no navegador", "implementar tela de dashboard com graficos",
]
_CATEGORY["banco"] += [
    "criar tabela de clientes com chave primaria", "escrever consulta sql com join entre tabelas",
    "adicionar indice na coluna para acelerar select", "criar migracao de esquema do banco",
    "modelar diagrama entidade relacionamento", "popular banco com dados de teste",
    "corrigir consulta que retorna registros duplicados", "configurar sqlite e postgres para o projeto",
]
_CATEGORY["devops"] += [
    "criar imagem docker e subir container", "configurar github actions para rodar testes",
    "implantar o sistema no servidor em nuvem", "criar pipeline de build e deploy",
    "configurar docker compose com servicos", "automatizar publicacao da aplicacao",
    "monitorar logs e disponibilidade do servico", "configurar variaveis de ambiente do deploy",
]
_CATEGORY["docs"] += [
    "escrever o readme do repositorio", "elaborar manual do usuario com prints",
    "documentar instalacao e execucao do sistema", "redigir documentacao da arquitetura",
    "gravar e roteirizar video de demonstracao", "preparar documento final de entrega em pdf",
    "descrever as tecnologias usadas na documentacao", "atualizar manual tecnico com novas funcionalidades",
]

_PRIORITY["alta"] += ["bug grave no login dos usuarios", "erro grave impede o acesso ao sistema",
    "problema critico precisa ser resolvido hoje", "sistema caiu e usuarios sem acesso urgente"]
_PRIORITY["media"] += ["modelar tabelas do banco de dados", "escrever manual do usuario do sistema",
    "documentar a arquitetura do projeto", "implementar grafico no dashboard", "criar tela de login responsiva",
    "configurar docker compose do projeto", "otimizar consulta sql com indice"]
_PRIORITY["baixa"] += ["corrigir erro de digitacao no rodape", "ajustar erro de ortografia no texto da pagina",
    "pequeno ajuste visual sem urgencia", "corrigir texto do rodape da pagina"]
_CATEGORY["frontend"] += ["corrigir erro de digitacao no rodape da pagina", "ajustar texto do cabecalho da interface",
    "corrigir erro de digitacao no texto da tela"]
_CATEGORY["backend"] += ["corrigir bug grave no login da api", "bug no login impede autenticacao do usuario",
    "corrigir erro de autenticacao no servidor"]

PRIORITY_DATA = [(t, k) for k, v in _PRIORITY.items() for t in v]
CATEGORY_DATA = [(t, k) for k, v in _CATEGORY.items() for t in v]
