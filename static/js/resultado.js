document.addEventListener('DOMContentLoaded', () => {
    // 1. Extração segura de dados do DOM gerados pelo Django
    const labels = JSON.parse(document.getElementById('labelsData').textContent);
    const valores = JSON.parse(document.getElementById('valoresData').textContent);

    // 2. Configuração inicial do Modo Noturno
    const toggleBtn = document.getElementById('themeToggle');
    let currentTheme = localStorage.getItem('theme');
    let chartInstance = null; // Variável global para armazenar o gráfico

    if (currentTheme === 'dark') {
        document.body.setAttribute('data-theme', 'dark');
        toggleBtn.textContent = '☀️';
    }

    // 3. Função isolada para renderizar ou atualizar o gráfico
    function renderizarGrafico() {
        const isDark = document.body.getAttribute('data-theme') === 'dark';
        const textColor = isDark ? '#e0e0e0' : '#666';

        // Se já existe um gráfico renderizado, destrói a instância anterior para evitar sobreposição
        if (chartInstance) {
            chartInstance.destroy();
        }

        const ctx = document.getElementById('meuGrafico').getContext('2d');
        chartInstance = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: labels,
                datasets: [{
                    data: valores,
                    backgroundColor: ['#FF6384', '#36A2EB', '#FFCE56', '#4BC0C0', '#9966FF', '#FF9F40', '#E7E9ED', '#8A2BE2'],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            color: textColor // Aplica a cor de contraste correta
                        }
                    }
                }
            }
        });
    }

    // Primeira renderização na carga da página
    renderizarGrafico();

    // 4. Interceptação do botão de tema com atualização em tempo real do Chart.js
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
        // Recalcula as cores e desenha o gráfico novamente após a mudança de tema
        renderizarGrafico();
    });
});