import argparse
import sys

def carregar_log(caminho_arquivo):
    """
    Carrega as linhas de um arquivo de log.
    Retorna uma lista de strings, onde cada string é uma linha do log.
    """
    try:
        with open(caminho_arquivo, 'r') as f:
            lista_logs = f.read().splitlines()
            return lista_logs
    except FileNotFoundError:
        print(f"[-] Arquivo '{caminho_arquivo}' não encontrado.")
        sys.exit(1)

def salvar_log(linhas_anonimizadas, caminho_arquivo):
    """Salva uma lista de linhas em um novo arquivo de log."""
    with open(caminho_arquivo, 'w') as f:
        for linha in linhas_anonimizadas:
            linha = linha + '\n'
            f.write(linha)
    print(f"[+] Arquivo '{caminho_arquivo}' salvo com sucesso!")

def anonimizar_log(linhas_originais):
    """
    Função principal. Recebe uma lista de linhas do log e retorna uma nova lista com os IPs anonimizados.
    """
    ip_counter = 1 # contador de emails anônimos, o primeiro será o 1
    ip_map = {} # mapeia ip -> IP_ANONIMO_X(1,2,3,..)
    novas_linhas = []

    for linha in linhas_originais:
        ip = linha.split(' ')[0] # peguei o IP
        if ip not in ip_map:
            ip_map[ip] = f"IP_ANÔNIMO_{ip_counter}"
            ip_counter += 1
        linha_anonimizada = linha.replace(ip, ip_map[ip], 1)
        novas_linhas.append(linha_anonimizada)

    return novas_linhas

def main():
    """Função do fluxo principal da aplicação."""
    parser = argparse.ArgumentParser(description="LogScrub - Ferramenta para anonimizar IPs em arquivos de log.")

    parser.add_argument('-i', '--input', dest='input_file', required=True, help='Arquivo de log de entrada.')
    parser.add_argument('-o', '--output', dest='output_file', required=True, help="Arquivo de log de saída.")

    args = parser.parse_args()

    linhas_de_log = carregar_log(args.input_file)

    linhas_anonimizadas = anonimizar_log(linhas_de_log)

    salvar_log(linhas_anonimizadas, args.output_file)

    print("\n[+] Processo de anonimização concluído com sucesso!")
    print(f"{len(linhas_de_log)} linhas processadas.")

if __name__ == '__main__':
    main()