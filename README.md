# Atualizador V9 PRO

Atualizador web independente para o headset **MCHOSE V9 PRO**. O JavaScript usa
WebHID para transferir o firmware ao headset pelo receptor USB. A interface
verifica o modelo, a versão e a bateria, e pede confirmação antes de gravar.

[Abrir o atualizador](https://atualizador-v9-pro.mvpp.workers.dev/)

## Usar

1. Abra o atualizador no Chrome ou Edge.
2. Conecte o receptor USB e ligue o fone em 2,4 GHz com pelo menos 30% de bateria.
3. Feche o MCHOSE Hub e clique em **Verificar fone**.
4. Selecione o firmware e clique em **Gravar no fone**. Mantenha o receptor
   conectado e aguarde a confirmação.

## Gerar a página localmente

O repositório inclui as quatro imagens que o atualizador usa. Clone o projeto
e execute o build com Python 3.

| Nome do arquivo | Variante |
| --- | --- |
| [`0036.bin`](firmware/0036.bin) | Firmware padrão |
| [`0036-mute-beeps.bin`](firmware/0036-mute-beeps.bin) | Avisos de fábrica com bips de mute |
| [`1015.bin`](firmware/1015.bin) | Firmware oficial em inglês |
| [`1015-mute-beeps.bin`](firmware/1015-mute-beeps.bin) | Mute melhorado com bips + avisos em inglês |

[Catálogo oficial das imagens de fábrica](https://cdn.mchose.com.cn/OTA/PC/prod/otaFile/otaConfig_prod.json)

```sh
python3 build.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Abra `http://localhost:8000` no Chrome ou Edge. O script confere o SHA-256 de cada
imagem antes de gerar `dist/index.html`. Para hospedar o resultado, sirva
`dist/` por HTTPS. O arquivo `_headers` contém os cabeçalhos para Cloudflare.

O código do atualizador usa a [licença MIT](LICENSE).
