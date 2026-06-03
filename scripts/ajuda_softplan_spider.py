import scrapy
import json
from pathlib import Path

class ArtigosSpider(scrapy.Spider):
    name = 'artigos'
    categoria_id = '33050611840279' # CQM
    start_urls = [
        (
            'https://ajuda.derdf.softplan.com.br/api/v2/help_center/pt-br/'
            f'categories/{categoria_id}/articles.json?per_page=100'
        )
    ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.artigos = []

    def start_requests(self):
        for url in self.start_urls:
            self.logger.info('Iniciando coleta via API Zendesk: %s', url)
            yield scrapy.Request(
                url=url,
                callback=self.parse,
                headers={
                    'Accept': 'application/json',
                    'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
                },
            )

    def parse(self, response):
        """
        Extrai artigos da API pública do Zendesk e pagina quando necessário.
        """
        data = json.loads(response.text)
        artigos_api = data.get('articles', [])
        self.logger.info('Pagina da API processada: %s | artigos encontrados: %d', response.url, len(artigos_api))

        for artigo_api in artigos_api:
            titulo = (artigo_api.get('title') or '').strip()
            url = artigo_api.get('html_url') or artigo_api.get('url') or ''
            corpo_html = artigo_api.get('body') or ''

            # Converte HTML em texto puro para consolidar no Markdown.
            partes_texto = scrapy.Selector(text=corpo_html).css('::text').getall()
            texto_completo = ' '.join([texto.strip() for texto in partes_texto if texto.strip()])

            artigo = {
                'url': url,
                'titulo': titulo,
                'texto': texto_completo
            }

            self.artigos.append(artigo)
            self.logger.info(
                'Artigo extraido: titulo="%s" | caracteres=%d | total acumulado=%d',
                titulo or 'Sem titulo',
                len(texto_completo),
                len(self.artigos)
            )

            yield artigo

        proxima_pagina = data.get('next_page')
        if proxima_pagina:
            self.logger.info('Avancando para proxima pagina da API: %s', proxima_pagina)
            yield scrapy.Request(
                url=proxima_pagina,
                callback=self.parse,
                headers={
                    'Accept': 'application/json',
                    'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
                },
            )

    def closed(self, reason):
        """
        Salva todos os textos coletados em um único arquivo Markdown quando o spider finalizar.
        """
        self.logger.info('Spider finalizado. Motivo: %s', reason)

        if not self.artigos:
            self.logger.warning('Nenhum artigo coletado. Arquivo Markdown nao sera criado.')
            return

        raiz_projeto = Path(__file__).resolve().parents[1]
        arquivo_saida = raiz_projeto / 'docs' / 'artigos_cqm.md'
        arquivo_saida.parent.mkdir(parents=True, exist_ok=True)

        linhas = ['# Artigos CQM', '']
        linhas.append(f'Total de artigos coletados: {len(self.artigos)}')
        linhas.append('')

        for indice, artigo in enumerate(self.artigos, start=1):
            titulo = artigo.get('titulo') or 'Sem titulo'
            texto = artigo.get('texto') or ''
            url = artigo.get('url') or ''

            linhas.append(f'## {indice}. {titulo}')
            linhas.append('')
            if url:
                linhas.append(f'Fonte: {url}')
                linhas.append('')
            linhas.append(texto)
            linhas.append('')
            linhas.append('---')
            linhas.append('')

        arquivo_saida.write_text('\n'.join(linhas), encoding='utf-8')
        self.logger.info('Arquivo Markdown consolidado salvo em: %s', arquivo_saida)
