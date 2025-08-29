# LogScrub - Anonimizador de Logs

`LogScrub` é uma ferramenta de linha de comando (CLI) em Python projetada para anonimizar endereços IP em arquivos de log.

O principal objetivo é permitir que analistas de segurança e desenvolvedores compartilhem arquivos de log para análise ou depuração sem expor informações sensíveis, como os IPs de usuários reais. A ferramenta garante que cada IP único seja substituído de forma consistente por um identificador anônimo sequencial (ex: `IP_ANONIMO_1`, `IP_ANONIMO_2`).

Este projeto foi um exercício prático para aprofundar o conhecimento em manipulação de arquivos, strings e o uso de dicionários para gerenciamento de estado em Python.

## Funcionalidades

* Lê um arquivo de log de entrada linha por linha.
* Identifica os endereços IP únicos (assumindo que são a primeira palavra de cada linha).
* Substitui cada IP único por um identificador anônimo consistente (o mesmo IP sempre recebe o mesmo identificador).
* Salva o log processado em um novo arquivo de saída.

## Requisitos

* Python 3.10+
* Nenhuma biblioteca externa é necessária.

## Instalação e Preparação

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/cyberdev-th/LogScrub.git](https://github.com/cyberdev-th/LogScrub.git)
    ```

2.  **Navegue até a pasta do projeto:**
    ```bash
    cd LogScrub
    ```

3.  **Crie e ative um ambiente virtual:**
    ```bash
    # Cria o ambiente
    python -m venv venv

    # Ativa o ambiente (Windows)
    .\venv\Scripts\activate

    # Ativa o ambiente (Linux/macOS)
    source venv/bin/activate
    ```

## Como Usar

Primeiro, crie um arquivo de log de exemplo, como `acessos.log`:
```
177.65.23.1 - - [29/Aug/2025:12:00:00] "GET /index.html"
201.88.1.99 - - [29/Aug/2025:12:01:00] "GET /login.php"
177.65.23.1 - - [29/Aug/2025:12:02:00] "POST /login.php"
```

Execute a ferramenta passando o arquivo de entrada e o nome desejado para o arquivo de saída:

```bash
python logscrub.py --input acessos.log --output acessos_anonimizados.log
```

O programa criará o arquivo `acessos_anonimizados.log` com o seguinte conteúdo:
```
IP_ANONIMO_1 - - [29/Aug/2025:12:00:00] "GET /index.html"
IP_ANONIMO_2 - - [29/Aug/2025:12:01:00] "GET /login.php"
IP_ANONIMO_1 - - [29/Aug/2025:12:02:00] "POST /login.php"
```

Caso haja problemas de encoding no seu arquivo de saída, reabra o mesmo com outro encoding.