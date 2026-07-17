import http.server
import socketserver
import webbrowser
import threading
import time
import sys

PORT = 3000
Handler = http.server.SimpleHTTPRequestHandler

def open_browser():
    # Aguarda o servidor iniciar antes de abrir o navegador
    time.sleep(1.5)
    url = f"http://localhost:{PORT}"
    print(f"\n[INFO] Abrindo o navegador automaticamente em: {url}")
    webbrowser.open(url)

def run_server():
    # Configura o servidor para permitir reutilização de porta rápida
    socketserver.TCPServer.allow_reuse_address = True
    
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print("====================================================")
        print(f"  Servidor local rodando na porta: {PORT}")
        print(f"  Acesse: http://localhost:{PORT}")
        print("  Pressione Ctrl+C para encerrar o servidor.")
        print("====================================================")
        
        # Inicia a thread para abrir o navegador
        threading.Thread(target=open_browser, daemon=True).start()
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n[INFO] Servidor finalizado pelo usuário. Até mais!")
            sys.exit(0)

if __name__ == "__main__":
    run_server()
