# AI Infrastructure Suite

<p align="center">
  <a href="README.md">English</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <strong>Português (Brasil)</strong> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.ar.md">العربية</a>
</p>

**O instalador unificado e a camada de compatibilidade para uma infraestrutura de IA portável, governada, mensurável e neutra em relação a fornecedores.**

> Este documento é um resumo traduzido do [README](README.md) em inglês; em caso de divergência, vale a versão em inglês. Última sincronização: 2026-12-21. Melhorias de falantes nativos são bem-vindas.

Beta · Apache-2.0 · Python 3.11 a 3.13 · Versão mais recente: [![ai-infrastructure-suite](https://img.shields.io/pypi/v/ai-infrastructure-suite.svg?label=ai-infrastructure-suite)](https://pypi.org/project/ai-infrastructure-suite/)

## Visão geral

`ai-infrastructure-suite` é um metapacote leve do ecossistema Linux of AI: um único comando instala sete componentes independentes, e uma pequena camada de diagnóstico mostra o que está instalado, se as versões combinam e o que ainda precisa de atenção. **Ele não contém a lógica de negócio de nenhum dos sete projetos**: apenas os instala, descreve e diagnostica, e cada componente continua podendo ser instalado e usado de forma independente. Ele também traz o relatório de saída de fornecedor (`ai-suite exit-report`).

Este projeto faz parte do ecossistema [Linux of AI](https://github.com/sekacorn/Linux-of-Ai) e pode ser usado de forma independente. Linux of AI é um projeto independente e não é afiliado, endossado nem patrocinado pela Linux Foundation.

## Recursos

- Um único ponto de instalação com extras em camadas (`benchmarking`, `local`, `governance`, `observability`, `full`), mantendo a instalação padrão leve
- Faixas de versão calibradas pelo que de fato está publicado
- `ai-suite doctor`: classifica cada componente como `ok`, `missing`, `incompatible`, `import_error`, `optional`, `not_checked` ou `unknown`
- Relatório de compatibilidade em camadas: instalação, importação, CLI, contratos offline e execução ao vivo são relatados separadamente, nunca como um único sinal verde
- Relatório de saída de fornecedor: pontua em 12 vetores o quão difícil seria sair de um fornecedor (0 = mais portável, 100 = mais dependente ou sem evidência), e cada linha informa quais verificações o scanner executou novamente e o que continua apenas declarado (attested)
- A suíte apenas diagnostica: nunca executa um modelo; as restaurações são verificadas contra perfis simulados determinísticos e offline, nunca são restaurações reais em um fornecedor; a qualidade do re-embedding é medida por **concordância de vizinhança** (neighborhood agreement), não por qualidade de busca

## Instalação

```bash
pip install ai-infrastructure-suite
pip install "ai-infrastructure-suite[full]"
```

## Início rápido

```bash
ai-suite info
ai-suite doctor
ai-suite compatibility
ai-suite exit-report MANIFEST --json
```

## Limitações

- Este pacote não testa nem afirma a integração ao vivo entre os sete componentes (`live_runtime` é sempre `not_checked`).
- Instalado não significa funcionando; a camada de CLI apenas lê metadados e não executa nada.
- As verificações de importação executam o código de importação de pacotes de terceiros; use `--no-imports` se isso não for aceitável.
- Não há verificação de integridade além da do pip (sem assinaturas nem hashes fixados), e a suíte não audita a segurança dos componentes.
- `ai-suite` diagnostica, não conserta. O relatório de saída não é aconselhamento jurídico.

## Segurança

Nenhum aviso de segurança foi publicado.

Para relatar uma vulnerabilidade, use **Report a vulnerability** na aba Security (relato privado de vulnerabilidades do GitHub), não uma issue pública. Veja [SECURITY.md](SECURITY.md).

## Documentação completa (em inglês)

Os comandos, a configuração, a API e a lista completa de limitações estão no [README](README.md) em inglês.

## Licença

Distribuído sob a [Apache License 2.0](LICENSE).
