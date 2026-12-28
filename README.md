# Cubo OLAP de vendas (SSAS multidimensional)

![SQL Server](https://img.shields.io/badge/SQL%20Server-2019%2B-CC2927?logo=microsoftsqlserver&logoColor=white)
![SSAS](https://img.shields.io/badge/OLAP-SSAS%20multidimensional-5C2D91)
![MDX](https://img.shields.io/badge/Consultas-MDX-7C3AED)

Cubo de vendas no **SQL Server Analysis Services**, construído em três etapas: conexão com o Data Warehouse, dimensões e hierarquias, e desempenho e segurança. Os dados são de exemplo.

Desenvolvido na graduação em Engenharia de Dados da faculdade **Infnet**.

![Vendas por país](docs/vendas_pais.png)

| US$ 29,36 milhões | 4 | 2 | 7 |
|:---:|:---:|:---:|:---:|
| em vendas no cubo | dimensões | partições | agregações |

## Problema de negócio

Somar milhares de vendas por país, produto e mês a cada consulta é lento, e cada analista pode chegar a um número diferente. Um cubo OLAP já guarda os dados organizados para análise e centraliza os cálculos, para que todos vejam o mesmo resultado no Excel, no Power BI ou no SSMS.

## Arquitetura

```mermaid
flowchart LR
    A[(DW_XYZ<br/>SQL Server)] --> B[1. Conexão<br/>e visão de dados]
    B --> C[2. Dimensões,<br/>hierarquias e cubo]
    C --> D[3. Partições,<br/>agregações e acesso]
    D --> E[Consultas MDX,<br/>Excel ou Power BI]
```

| Etapa | Pasta | O que foi feito |
|:---:|---|---|
| 1 | `etapa1-datasource-dsv/` | Fonte de dados e visão lógica das tabelas |
| 2 | `etapa2-dimensoes-hierarquias-cubo/` | Quatro dimensões, hierarquia de tempo e primeiro cubo |
| 3 | `etapa3-particoes-agregacoes-roles-mdx/` | Versão final, com partições, agregações, acesso e cálculos |

## Modelo

Tabela fato de vendas e quatro dimensões: produto, cliente, região e tempo. A dimensão **tempo é usada duas vezes**, para a data do pedido e para a data de entrega, sem duplicar a tabela.

![Estrutura do cubo](docs/modelo_estrela.png)

A hierarquia **Ano → Semestre → Mês → Data** permite ir do total do ano até o dia com um clique.

## Decisões técnicas

**Partições.** A fato foi dividida em vendas até 2008 e a partir de 2009. Assim, é possível processar só o período que muda.

![As duas partições do cubo](docs/particoes.png)

**Agregações.** São somas calculadas com antecedência para acelerar as consultas. Elas foram criadas só na partição mais recente, com meta de 30% de ganho estimado pela ferramenta.

![Agregações associadas à partição mais recente](docs/agregacoes.png)

**Acesso.** O papel `Usuarios` tem leitura do cubo e pode abrir as linhas que formam um total (drillthrough).

**Cálculo de participação.** `ROOT` sempre usa o total geral como base, qualquer que seja o filtro:

```mdx
CREATE MEMBER CURRENTCUBE.[Measures].[% Venda]
 AS [Measures].[Valor Total Venda] /
    ( [Measures].[Valor Total Venda],
      ROOT([Dim Regiao Venda]), ROOT([Dim Produto]), ROOT([Dim Cliente]),
      ROOT([Dim Tempo]), ROOT([Dim Tempo ID Entrega]) ),
 FORMAT_STRING = "Percent";
```

## Resultados das consultas

![Consulta MDX com a participação de cada país](docs/consulta_mdx.png)

O conjunto `[Bikes and Accessories]` compara as duas categorias por ano:

![Bicicletas e acessórios em 2007 e 2008](docs/categorias_ano.png)

- **Estados Unidos** (32,0%) e **Austrália** (30,9%) somam quase dois terços das vendas.
- Em sete meses, os **acessórios** de 2008 já superavam o ano inteiro de 2007 em 38,6%.

## Limitações

- As vendas da base vão até julho de 2008. A partição a partir de 2009, com as agregações, está pronta para dados futuros, mas ainda não tem linhas. O ganho de 30% é uma estimativa da ferramenta e não foi medido.
- O papel `Usuarios` inclui o grupo `Everyone`, adequado só para estudo. Em produção, seria um grupo específico.

## Estrutura do repositório

| Pasta | Conteúdo |
|---|---|
| `etapa1-*`, `etapa2-*`, `etapa3-*` | Projetos do Analysis Services de cada etapa |
| `etapa3-*/mdx/` | Consultas e cálculos em MDX |
| `database/` | Backup compactado do Data Warehouse e script de restauração |
| `docs/` | Imagens deste README e o script que gera os gráficos |

## Como executar

**Pré-requisitos:** SQL Server 2019 ou superior, Analysis Services em modo multidimensional e Visual Studio com a extensão do Analysis Services.

1. Extraia `database/DW_XYZ.zip` em `C:\Backup` e execute `database/01_restaurar_dw_xyz.sql`.
2. Dê à conta de serviço do Analysis Services leitura (`db_datareader`) no banco `DW_XYZ`.
3. Abra `etapa3-particoes-agregacoes-roles-mdx/SSAS_DW_XYZ_Etapa3.sln`, confira o servidor de destino e faça o deploy.
4. Execute no SSMS as consultas da pasta `mdx/`, dentro da etapa 3.

## Outros projetos

- [Data Warehouse e BI de vendas de ponta a ponta (SSIS, SSAS e SSRS)](https://github.com/moraescodecase/ETL_AdventureWorks_DW)
- [ETL de vendas com histórico de alterações (SSIS e SQL Server)](https://github.com/moraescodecase/ssis-etl-dw-vendas-stage-snapshot)
- [Relatório paginado de pedidos de venda (SSRS)](https://github.com/moraescodecase/ssrs-relatorio-pedidos-venda-adventureworks)

## Autor

João Paulo Moraes, [@moraescodecase](https://github.com/moraescodecase)
