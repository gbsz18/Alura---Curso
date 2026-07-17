# 🏆 Alura Album - Copa do Mundo Tech

O **Alura Album** é uma aplicação web interativa desenvolvida durante a Imersão Alura. O projeto simula a experiência física de colecionar figurinhas no formato digital, com uma temática voltada a grandes nomes, pioneiros e celebridades da tecnologia, divididos em categorias como Inteligência Artificial, Python, Banco de Dados, Sistemas Operacionais e personalidades da comunidade dev brasileira.

---

## 🎯 Objetivo do Projeto

O objetivo principal é criar uma experiência nostálgica e imersiva de folhear um álbum de figurinhas. A aplicação consome dados dinamicamente de uma API (backend) para carregar as imagens das figurinhas e preencher os slots correspondentes do álbum. Conta também com animações realistas de virada de página (folheamento) e efeitos sonoros realistas gerados por síntese de áudio em tempo real.

---

## 🛠️ Tecnologias Utilizadas

* **HTML5**: Estruturação semântica do álbum, dividida em capa, páginas internas por categoria, slots numerados de figurinhas e contracapa.
* **CSS3 (Vanilla)**: Design responsivo e refinado, aplicando uma temática espacial e retro-futurista (tons escuros e detalhes em laranja/vermelho tecnológico), além de sombras realistas de dobra de página e efeitos dinâmicos de hover e cursor.
* **JavaScript (Vanilla)**: Lógica de integração assíncrona com a API do backend, controle de eventos de teclado, gestos personalizados de arraste (drag) e síntese de áudio.
* **Biblioteca [St.PageFlip](https://github.com/Nodonisko/StPageFlip)**: Biblioteca utilizada para gerenciar o efeito físico 3D e interativo de folhear as páginas do álbum.
* **Web Audio API**: Utilizada para sintetizar o efeito sonoro de papel sendo folheado em tempo real via código (usando ruído branco, filtros passa-faixa/passa-baixa e envelopes de volume), eliminando a necessidade de carregar arquivos de áudio externos.

---

## 📂 Estrutura e Funcionalidade dos Arquivos

O frontend do projeto é composto por três arquivos principais integrados:

### 1. [index.html](index.html)
Define o esqueleto estrutural e o conteúdo estático do álbum:
* **Área de Visualização (Viewport)**: Define a área que abriga o livro e os controles de navegação (botões laterais e botão de silenciar o áudio).
* **Estrutura de Páginas**: Contém a Capa (Página 0), as Páginas Internas (Páginas 1 a 6) organizadas por categoria tecnológica e a Contracapa (Página 7) com código de barras decorativo.
* **Slots de Figurinhas**: Cada página de categoria declara slots com identificadores numéricos (ex: `#01`, `#02`) que servem como espaço reservado para carregar as imagens dinamicamente.
* **Importações**: Carrega as fontes do Google Fonts (*Inter* e *Outfit*), a folha de estilos local (`style.css`), a biblioteca externa `St.PageFlip` (via CDN) e o script principal (`app.js`).

### 2. [style.css](style.css)
Responsável por toda a identidade visual e experiência estética premium da aplicação:
* **Sistema de Design (Design Tokens)**: Define variáveis customizadas de cores no `:root` com tons espaciais/tecnológicos (como *blue universe*, *deep blue* e *tech orange*).
* **Layout 3D e Sombra**: Estiliza o viewport do livro e as dobras das páginas de forma a simular a profundidade física de um livro aberto.
* **Estilização de Elementos**: Define o design visual dos slots de figurinhas, destacando slots especiais com bordas diferenciadas e estilizando badges por tecnologia (IA, Python, DB, OS, etc.).
* **Transições e Animações**: Configura micro-interações, efeitos de glitch de texto na capa e a animação de surgimento das figurinhas (`sticker-aparecer`) ao serem carregadas.

### 3. [app.js](app.js)
Comporta toda a inteligência e interatividade da aplicação:
* **Integração com a API**: Faz uma requisição assíncrona (`fetch`) para obter a lista de figurinhas ativas do backend (por padrão em `http://localhost:8000/figurinhas`). Se a figurinha correspondente for encontrada, insere dinamicamente a tag `<img>` no slot adequado.
* **Inicialização da Biblioteca PageFlip**: Configura os parâmetros do livro, incluindo dimensões (largura, altura), responsividade (`stretch`), tempo de transição rápida (800ms) e sombras.
* **Gestos de Arraste Customizados**: Implementa listeners de eventos de mouse e toque (`mousedown`/`touchstart`, `mousemove`/`touchmove` e `mouseup`/`touchend`) para criar uma transição de arraste fluida e snappier, calculando a direção e o canto da dobra.
* **Síntese de Som (Web Audio API)**: Cria em tempo real uma fonte de ruído branco modulada por um envelope de volume e varreduras de frequências para simular o som característico de papel rasurando ou sendo folheado ao virar as páginas.
* **Controles de Interface**: Adiciona suporte a navegação por botões na tela, setas do teclado (`ArrowLeft` e `ArrowRight`) e gerencia o estado de áudio mutado/desmutado.

---

## 🚀 Como Executar o Frontend

1. **Inicie o Backend**: Certifique-se de que o backend da aplicação (geralmente uma API FastAPI) esteja rodando na porta `8000`:
   ```bash
   cd backend/dia-3
   uvicorn main:app --reload
   ```
2. **Execute o Frontend**:
   * Abra o arquivo [index.html](index.html) diretamente no seu navegador, ou:
   * Use uma extensão de servidor local no seu editor (como o *Live Server* no VS Code), ou:
   * Execute um servidor HTTP local simples com Python na raiz do frontend:
     ```bash
     python -m http.server 3000
     ```
     E acesse `http://localhost:3000` no seu navegador.
3. Complete o álbum e divirta-se folheando as categorias!
