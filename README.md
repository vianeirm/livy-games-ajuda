# Ajuda do Livy Games

Site de ajuda dos jogos do [Livy Games](https://livygames.com.br), publicado em [ajuda.livygames.com.br](https://ajuda.livygames.com.br): como jogar cada jogo, as regras, as ajudas para a criança e a área dos adultos. Este repositório tem só a documentação; o código do app não fica aqui.

## Como está organizado

- `fonte/paginas/`: o texto de cada página, em HTML simples, com o título e o resumo nas duas primeiras linhas.
- `fonte/montar.py`: monta o site em `site/` (uma pasta por página, endereços como `/trilha/`) e o `site/guia.html`, com tudo numa página só.
- `fonte/pdf.sh`: gera o `site/livy-games-ajuda.pdf` a partir do guia, com o Chrome em modo headless.
- `site/estilo.css` e `site/img/`: o estilo e as imagens. As capturas de tela são do app num emulador, com um perfil de teste, sem nenhum dado de criança.

## Montar

```sh
python fonte/montar.py
bash fonte/pdf.sh
```

O conteúdo de `site/` vai para a pasta servida pelo Caddy na VPS.
