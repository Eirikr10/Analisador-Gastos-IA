// Aguarda o HTML carregar completamente antes de executar os scripts
document.addEventListener('DOMContentLoaded', () => {
    
    // --- LÓGICA DO MODO NOTURNO ---
    const toggleBtn = document.getElementById('themeToggle');
    // Consulta o 'localStorage' do navegador para lembrar se o usuário já havia escolhido o modo escuro antes
    const currentTheme = localStorage.getItem('theme');

    // Se a preferência salva for 'dark', aplica o atributo ao body imediatamente
    if (currentTheme === 'dark') {
        document.body.setAttribute('data-theme', 'dark');
        toggleBtn.textContent = '☀️';
    }

    // Intercepta o clique no botão de alternância de tema
    toggleBtn.addEventListener('click', () => {
        let theme = document.body.getAttribute('data-theme');
        if (theme === 'dark') {
            document.body.removeAttribute('data-theme');
            localStorage.setItem('theme', 'light');
            toggleBtn.textContent = '🌙';
        } else {
            document.body.setAttribute('data-theme', 'dark');
            localStorage.setItem('theme', 'dark');
            toggleBtn.textContent = '☀️';
        }
    });

    // --- LÓGICA DE DRAG AND DROP ---
    const dropArea = document.getElementById('dropArea');
    const fileInput = document.getElementById('fileInput');
    const fileNameDisplay = document.getElementById('fileName');

    // Mapeia os eventos padrão do navegador que precisam ter seu comportamento nativo bloqueado
    const preventDefaults = (e) => {
        e.preventDefault();
        e.stopPropagation();
    };

    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropArea.addEventListener(eventName, preventDefaults, false);
        document.body.addEventListener(eventName, preventDefaults, false);
    });

    // Adiciona classes CSS para dar feedback visual quando o arquivo entra ou sai da área
    ['dragenter', 'dragover'].forEach(eventName => {
        dropArea.addEventListener(eventName, () => dropArea.classList.add('dragover'), false);
    });

    ['dragleave', 'drop'].forEach(eventName => {
        dropArea.addEventListener(eventName, () => dropArea.classList.remove('dragover'), false);
    });

    // Captura o objeto do arquivo quando ele é efetivamente solto na área
    dropArea.addEventListener('drop', (e) => {
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            fileInput.files = files;
            fileNameDisplay.textContent = 'Arquivo pronto: ' + files[0].name;
        }
    }, false);

    // Mantém a funcionalidade do clique tradicional no botão
    fileInput.addEventListener('change', function() {
        if (this.files.length > 0) {
            fileNameDisplay.textContent = 'Arquivo pronto: ' + this.files[0].name;
        }
    });

    // Intercepta o evento de submissão do formulário para injetar o estado de carregamento
    const uploadForm = document.getElementById('uploadForm');
    // Busca o botão pelo ID ou pela classe (garantia caso o ID esteja ausente no HTML)
    const submitBtn = document.getElementById('submitBtn') || document.querySelector('.btn-upload');
    const loadingScreen = document.getElementById('loadingScreen');

    submitBtn.addEventListener('click', function(e) {
        const jsError = document.getElementById('jsError');
        
        // Lógica de validação: verifica o estado do input antes de permitir o envio da requisição
        if (fileInput.files.length === 0) {
            // Cancela o evento de clique, impedindo o recarregamento da página
            e.preventDefault();
            // Altera o CSS via DOM para exibir o alerta customizado
            if (jsError) jsError.style.display = 'block';
            return;
        }

        // Lógica de reset: oculta o alerta caso o usuário tenha corrigido o erro
        if (jsError) jsError.style.display = 'none';

        // Execução assíncrona: garante que a thread do navegador renderize o loading antes de travar no envio
        setTimeout(() => {
            submitBtn.style.display = 'none';
            if (loadingScreen) {
                loadingScreen.style.display = 'block';
            }
        }, 50);
    });
});