---
name: inventario-aluna
description: Gera o inventário do que foi construído para uma aluna da Quinta Essência, lendo o portal (sistemas e acervo), antes de uma CIA. Use quando pedir "inventário da [aluna]", "prepara a CIA da [aluna]", "o que já foi construído pra [aluna]", "o que está parado da [aluna]", ou antes de qualquer CIA de inventário.
---

# Inventário da aluna

Monta, em 2 minutos, o retrato do que a casa construiu pra uma aluna e do que está em uso. Serve pra CIA de inventário, pra CIA mensal e como matéria-prima do estudo de caso e do dossiê.

## Regras

01 / **Só leitura no portal.** Nenhum INSERT, UPDATE ou DELETE. O portal não se mexe por esta skill.
02 / **O arquivo vai pra `planos/privado/inventarios/`.** Essa pasta não sobe pro GitHub. Nunca salvar inventário fora dela.
03 / Perfis de exemplo (Fernanda Santana, Josiane Prado, Madalena Rocha, Rosângela Carina) não são alunas. Ignorar.
04 / Venda só conta se estiver em `vendas` e não for registro de exemplo. Na dúvida, escrever "não confirmada".
05 / Tom da casa: direto, sem travessão, "estrategista", "funcionários digitais", as 4 engrenagens.

## Passo a passo

### 1. Achar a aluna

Projeto Supabase `ljdiairdxcgxdxtenktr`.

```sql
select id, nome, nicho, pais, data_inicio, gargalo, horas_semana, ativa
from perfis where nome ilike '%NOME%' and papel::text ilike '%alun%';
```

Se vier mais de uma, perguntar qual.

### 2. Puxar sistemas e acervo

```sql
-- sistemas (28 no total)
select s.engrenagem, s.nome, coalesce(x.status,'falta') status
from sistemas s left join aluna_sistemas x on x.sistema_id=s.id and x.aluna_id='ID'
order by s.engrenagem, s.ordem;

-- acervo
select engrenagem, situacao, tipo, titulo, url, entregue_em::date
from acervo where aluna_id='ID' order by engrenagem, situacao;

-- vendas reais
select count(*), sum(valor) from vendas where aluna_id='ID';
```

Se a tabela `vendas` tiver outro nome de coluna de valor, olhar as colunas antes.

### 3. Escrever o inventário

Arquivo `planos/privado/inventarios/NOME.md`, nesta ordem:

01 / Cabeçalho: negócio, país, início, gargalo registrado.
02 / **Leitura** em 3 a 5 frases: o que tem, o que está parado, o que falta, e o que isso pede da próxima sessão. Comparar com o gargalo declarado.
03 / **Em números**: sistemas existe / em construção / falta (sobre 28), entregas no ar / pronto e parado / arquivado.
04 / **Estrutura por engrenagem**: tabela Produto, Marketing, Comercial, Gestão.
05 / **Sistemas iniciados**, com coluna "Usa?" vazia.
06 / **O que foi entregue**, com coluna "Usa?" vazia. PAPs e resumos de CIA arquivados podem ser agrupados numa linha.
07 / **O que levar pra sessão**: 3 itens, no formato 01 /.
08 / **Ponto de partida** pra preencher: faturamento de 3 meses, clientes ativos, contatos, horas por semana, preço da oferta principal. Colunas "Na entrada" e "Hoje".

### 4. Gerar o HTML

```bash
cd planos && python3 _gerar_html.py privado/inventarios/NOME.md "Inventário do que foi construído" "Quinta Essência / uso interno / DD.MM.AAAA"
```

Mandar o HTML e o MD pra Michelle.

### 5. Depois da CIA

Quando a Michelle mandar as notas da sessão:

01 / Preencher a coluna "Usa?" e o ponto de partida no mesmo arquivo.
02 / Se ela autorizou, escrever o estudo de caso em `planos/privado/casos/NOME.md`: antes, o que foi construído, o que está em uso, o que mudou, a frase dela. Nenhum número que ela não tenha confirmado.
03 / Sugerir 1 episódio da série Construindo Empresas por Dentro com esse caso. A pauta vai pra Kelly; roteiro e legenda são dela.

## Referências

- Roteiro da sessão: `quinta-essencia/reposicionamento/roteiro-cia-de-inventario.md`
- Série: `quinta-essencia/reposicionamento/serie-construindo-por-dentro.md`
