# scraping-jusbrasil

# 🔎 Busca de Processos por Nome (Web Scraping)

Esse é um projeto simples que eu fiz pra explorar web scraping na prática — mas que acabou ficando bem mais interessante do que eu esperava.

O script lida com navegação paginada e limitações como bloqueios da CloudFlare por requisições repetidas.

A ideia é direta: você digita um nome no terminal e o script vai até um site governamental de consulta de processos, percorre as páginas de resultado e te devolve um resumo com quantas vezes cada variação daquele nome aparece.

Por exemplo, buscando por **“João”**, ele retorna algo como:

* João Silva → X ocorrências
* João Pereira → Y ocorrências

## ⚙️ O que rola por trás

Sem mágica, só trabalho bem feito:

* navegação automática entre páginas (não fica preso na primeira)
* coleta de dados direto do HTML
* organização dos resultados em algo legível

Foi um dos primeiros projetos onde eu realmente senti que estava “conversando” com um site de verdade, não só consumindo API.

## ▶️ Como rodar

```bash
python main.py
```

Depois é só digitar o nome quando pedir.

## 💡 Extras que explorei

Além do scraping em si, aproveitei pra brincar com automação no próprio Windows usando o **Agendador de Tarefas**. Configurei o script pra rodar automaticamente em determinados horários — mais como experimento mesmo, mas serviu pra entender bem como funciona esse tipo de rotina no sistema.

## 💡 Por que esse projeto importa

Ele é simples, mas mostra algumas coisas que eu valorizo no meu código:

* consigo lidar com estrutura real de site (não controlada)
* sei extrair e transformar dados úteis
* penso no fluxo completo, não só na coleta

E um detalhe que acho importante: esse script já tem um tempo e continua funcionando sem ajuste — o que, pra scraping, não é tão comum assim.

Também tratei esse projeto como uma **prova de conceito técnica**, evitando expor ou reutilizar dados reais. O foco aqui é a coleta, navegação e análise — não o uso dos dados em si.

---

Se quiser evoluir, dá pra exportar os dados ou até transformar isso em uma API. Mas deixei assim de propósito: direto ao ponto.
