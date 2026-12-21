# AI Infrastructure Suite

<p align="center">
  <a href="README.md">English</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <strong>Español</strong> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.ar.md">العربية</a>
</p>

**El instalador unificado y la capa de compatibilidad para una infraestructura de IA portable, gobernada, medible y neutral respecto al proveedor.**

> Este documento es un resumen traducido del [README](README.md) en inglés; en caso de diferencia, prevalece la versión en inglés. Última sincronización: 2026-12-21. Se agradecen mejoras de hablantes nativos.

Beta · Apache-2.0 · Python 3.11 a 3.13 · Última versión: [![ai-infrastructure-suite](https://img.shields.io/pypi/v/ai-infrastructure-suite.svg?label=ai-infrastructure-suite)](https://pypi.org/project/ai-infrastructure-suite/)

## Resumen

`ai-infrastructure-suite` es un metapaquete ligero del ecosistema Linux of AI: un solo comando instala siete componentes independientes, y una pequeña capa de diagnóstico te dice qué está instalado, si las versiones encajan y qué falta por resolver. **No contiene la lógica de negocio de ninguno de los siete proyectos**: los instala, los describe y los diagnostica, y cada componente sigue pudiendo instalarse y usarse por separado. También incluye el informe de salida de proveedor (`ai-suite exit-report`).

Este proyecto forma parte del ecosistema [Linux of AI](https://github.com/sekacorn/Linux-of-Ai) y se puede usar por separado. Linux of AI es un proyecto independiente y no está afiliado, respaldado ni patrocinado por la Linux Foundation.

## Funciones

- Un único punto de instalación con extras por capas (`benchmarking`, `local`, `governance`, `observability`, `full`), para que la instalación por defecto siga siendo ligera
- Rangos de versiones calibrados con lo que de verdad está publicado
- `ai-suite doctor`: clasifica cada componente como `ok`, `missing`, `incompatible`, `import_error`, `optional`, `not_checked` o `unknown`
- Informe de compatibilidad por capas: instalación, importación, CLI, contratos sin conexión y ejecución en vivo se informan por separado, nunca como una única marca verde
- Informe de salida de proveedor: puntúa en 12 vectores lo difícil que sería abandonar un proveedor (0 = más portable, 100 = más dependiente o sin evidencia), y cada fila indica qué comprobaciones volvió a ejecutar el escáner y qué sigue siendo solo declarado (attested)
- La suite solo diagnostica: nunca ejecuta un modelo; las restauraciones se verifican contra perfiles simulados deterministas sin conexión, nunca son restauraciones reales en un proveedor; la calidad del re-embedding se mide por **concordancia de vecindarios** (neighborhood agreement), no por calidad de búsqueda

## Instalación

```bash
pip install ai-infrastructure-suite
pip install "ai-infrastructure-suite[full]"
```

## Inicio rápido

```bash
ai-suite info
ai-suite doctor
ai-suite compatibility
ai-suite exit-report MANIFEST --json
```

## Limitaciones

- Este paquete no prueba ni afirma la integración en vivo entre los siete componentes (`live_runtime` siempre es `not_checked`).
- Instalado no significa que funcione; la capa de CLI solo lee metadatos y no ejecuta nada.
- Las comprobaciones de importación ejecutan el código de importación de paquetes de terceros; usa `--no-imports` si eso no es aceptable.
- No hay verificación de integridad más allá de la de pip (ni firmas ni hashes fijados), y la suite no audita la seguridad de los componentes.
- `ai-suite` diagnostica, no repara. El informe de salida no es asesoramiento legal.

## Seguridad

No se ha publicado ningún aviso de seguridad.

Para informar de una vulnerabilidad, usa **Report a vulnerability** en la pestaña Security (informe privado de vulnerabilidades de GitHub), no un issue público. Consulta [SECURITY.md](SECURITY.md).

## Documentación completa (en inglés)

Los comandos, la configuración, la API y la lista completa de limitaciones están en el [README](README.md) en inglés.

## Licencia

Distribuido bajo la [Apache License 2.0](LICENSE).
