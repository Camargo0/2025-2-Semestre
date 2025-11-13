const API_URL = 'http://localhost:5000/api';

// Função para aplicar máscara de CPF
function aplicarMascaraCPF(input) {
    let valor = input.value.replace(/\D/g, ''); // Remove tudo que não é dígito
    
    if (valor.length <= 11) {
        // Aplica a máscara: 000.000.000-00
        valor = valor.replace(/(\d{3})(\d)/, '$1.$2');
        valor = valor.replace(/(\d{3})(\d)/, '$1.$2');
        valor = valor.replace(/(\d{3})(\d{1,2})$/, '$1-$2');
    }
    
    input.value = valor;
}

// Função para remover máscara do CPF (retorna apenas números)
function removerMascaraCPF(cpf) {
    return cpf.replace(/\D/g, '');
}

// Função para formatar CPF (adiciona máscara)
function formatarCPF(cpf) {
    if (!cpf) return '';
    const apenasNumeros = cpf.replace(/\D/g, '');
    if (apenasNumeros.length !== 11) return cpf;
    return apenasNumeros.replace(/(\d{3})(\d{3})(\d{3})(\d{2})/, '$1.$2.$3-$4');
}

// Função para alternar entre abas
function showTab(tabName, buttonElement) {
    // Esconde todas as abas
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    
    // Remove active de todos os botões
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    
    // Mostra a aba selecionada
    document.getElementById(tabName).classList.add('active');
    
    // Ativa o botão correspondente
    if (buttonElement) {
        buttonElement.classList.add('active');
    }
    
    // Carrega dados se necessário
    if (tabName === 'consulta') {
        carregarAtletas();
    } else if (tabName === 'teste') {
        carregarAtletasSelect();
    }
}

// Carrega atletas para o select
async function carregarAtletasSelect() {
    try {
        const response = await fetch(`${API_URL}/atletas`);
        const result = await response.json();
        
        if (result.success) {
            const select = document.getElementById('atleta_id');
            select.innerHTML = '<option value="">Selecione um atleta</option>';
            
            result.data.forEach(atleta => {
                const option = document.createElement('option');
                option.value = atleta.id;
                option.textContent = `${atleta.nome} - CPF: ${formatarCPF(atleta.cpf)}`;
                select.appendChild(option);
            });
        }
    } catch (error) {
        console.error('Erro ao carregar atletas:', error);
    }
}

// Cadastra um novo atleta
async function cadastrarAtleta(event) {
    event.preventDefault();
    
    // Remove a máscara do CPF antes de enviar (envia apenas números)
    const cpfInput = document.getElementById('cpf');
    const cpfSemMascara = removerMascaraCPF(cpfInput.value);
    
    // Valida se o CPF tem 11 dígitos
    if (cpfSemMascara.length !== 11) {
        const mensagem = document.getElementById('mensagemAtleta');
        mensagem.className = 'mensagem error';
        mensagem.textContent = 'CPF deve conter 11 dígitos';
        return;
    }
    
    const data = {
        nome: document.getElementById('nome').value,
        cpf: cpfSemMascara, // Envia apenas números
        data_nascimento: document.getElementById('data_nascimento').value,
        clube: document.getElementById('clube').value,
        federacao: document.getElementById('federacao').value,
        posicao: document.getElementById('posicao').value
    };
    
    try {
        const response = await fetch(`${API_URL}/atletas`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        const mensagem = document.getElementById('mensagemAtleta');
        
        if (result.success) {
            mensagem.className = 'mensagem success';
            mensagem.textContent = 'Atleta cadastrado com sucesso!';
            document.getElementById('formAtleta').reset();
        } else {
            mensagem.className = 'mensagem error';
            mensagem.textContent = `Erro: ${result.error}`;
        }
    } catch (error) {
        const mensagem = document.getElementById('mensagemAtleta');
        mensagem.className = 'mensagem error';
        mensagem.textContent = 'Erro ao cadastrar atleta. Verifique se o servidor está rodando.';
    }
}

// Registra um novo teste
async function registrarTeste(event) {
    event.preventDefault();
    
    const data = {
        atleta_id: parseInt(document.getElementById('atleta_id').value),
        data_teste: document.getElementById('data_teste').value,
        tipo_teste: document.getElementById('tipo_teste').value,
        resultado: document.getElementById('resultado').value,
        laboratorio: document.getElementById('laboratorio').value,
        observacoes: document.getElementById('observacoes').value
    };
    
    try {
        const response = await fetch(`${API_URL}/testes`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        const mensagem = document.getElementById('mensagemTeste');
        
        if (result.success) {
            mensagem.className = 'mensagem success';
            mensagem.textContent = 'Teste registrado com sucesso!';
            document.getElementById('formTeste').reset();
        } else {
            mensagem.className = 'mensagem error';
            mensagem.textContent = `Erro: ${result.error}`;
        }
    } catch (error) {
        const mensagem = document.getElementById('mensagemTeste');
        mensagem.className = 'mensagem error';
        mensagem.textContent = 'Erro ao registrar teste. Verifique se o servidor está rodando.';
    }
}

// Carrega lista de atletas
async function carregarAtletas() {
    try {
        const response = await fetch(`${API_URL}/atletas`);
        const result = await response.json();
        
        const listaDiv = document.getElementById('listaAtletas');
        
        if (result.success && result.data.length > 0) {
            let html = '';
            
            for (const atleta of result.data) {
                // Busca testes do atleta
                const testeResponse = await fetch(`${API_URL}/atletas/${atleta.id}`);
                const testeResult = await testeResponse.json();
                const testes = testeResult.success ? testeResult.data.testes || [] : [];
                
                html += `
                    <div class="atleta-card">
                        <h3>${atleta.nome}</h3>
                        <p><strong>CPF:</strong> ${formatarCPF(atleta.cpf)}</p>
                        <p><strong>Data de Nascimento:</strong> ${atleta.data_nascimento}</p>
                        ${atleta.clube ? `<p><strong>Clube:</strong> ${atleta.clube}</p>` : ''}
                        ${atleta.federacao ? `<p><strong>Federação:</strong> ${atleta.federacao}</p>` : ''}
                        ${atleta.posicao ? `<p><strong>Posição:</strong> ${atleta.posicao}</p>` : ''}
                        
                        <h4 style="margin-top: 15px; color: #1e3c72;">Testes Antidoping (${testes.length})</h4>
                        ${testes.length > 0 ? testes.map(teste => `
                            <div class="teste-item ${teste.resultado.toLowerCase()}">
                                <p><strong>Data:</strong> ${teste.data_teste} | 
                                   <strong>Tipo:</strong> ${teste.tipo_teste} | 
                                   <strong>Resultado:</strong> ${teste.resultado}</p>
                                ${teste.laboratorio ? `<p><strong>Laboratório:</strong> ${teste.laboratorio}</p>` : ''}
                                ${teste.observacoes ? `<p><strong>Observações:</strong> ${teste.observacoes}</p>` : ''}
                            </div>
                        `).join('') : '<p style="color: #999;">Nenhum teste registrado</p>'}
                    </div>
                `;
            }
            
            listaDiv.innerHTML = html;
        } else {
            listaDiv.innerHTML = '<p style="color: #999; text-align: center; padding: 20px;">Nenhum atleta cadastrado ainda.</p>';
        }
    } catch (error) {
        const listaDiv = document.getElementById('listaAtletas');
        listaDiv.innerHTML = '<p style="color: #dc3545; text-align: center; padding: 20px;">Erro ao carregar atletas. Verifique se o servidor está rodando.</p>';
    }
}

// Gera relatório
async function gerarRelatorio() {
    try {
        const response = await fetch(`${API_URL}/relatorios`);
        const result = await response.json();
        
        const relatorioDiv = document.getElementById('relatorioContent');
        const jsonContent = document.getElementById('jsonContent');
        
        // Esconde o JSON e mostra o relatório
        if (jsonContent) {
            jsonContent.style.display = 'none';
        }
        relatorioDiv.style.display = 'block';
        
        if (result.success) {
            const data = result.data;
            
            let html = `
                <div class="stats">
                    <div class="stat-card">
                        <h3>${data.total_atletas}</h3>
                        <p>Total de Atletas</p>
                    </div>
                    <div class="stat-card">
                        <h3>${data.total_testes}</h3>
                        <p>Total de Testes</p>
                    </div>
                </div>
                
                <h3>Testes por Resultado</h3>
                <table>
                    <thead>
                        <tr>
                            <th>Resultado</th>
                            <th>Quantidade</th>
                        </tr>
                    </thead>
                    <tbody>
            `;
            
            for (const [resultado, quantidade] of Object.entries(data.testes_por_resultado)) {
                html += `
                    <tr>
                        <td>${resultado}</td>
                        <td>${quantidade}</td>
                    </tr>
                `;
            }
            
            html += `
                    </tbody>
                </table>
            `;
            
            relatorioDiv.innerHTML = html;
        } else {
            relatorioDiv.innerHTML = '<p style="color: #dc3545;">Erro ao gerar relatório.</p>';
        }
    } catch (error) {
        const relatorioDiv = document.getElementById('relatorioContent');
        relatorioDiv.innerHTML = '<p style="color: #dc3545;">Erro ao gerar relatório. Verifique se o servidor está rodando.</p>';
    }
}

// Exporta backup em JSON
async function exportarBackup() {
    try {
        const response = await fetch(`${API_URL}/backup/exportar`);
        const result = await response.json();
        
        if (result.success) {
            const dados = JSON.stringify(result.data, null, 2);
            const blob = new Blob([dados], { type: 'application/json' });
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `backup_antidoping_${new Date().toISOString().split('T')[0]}.json`;
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);
            URL.revokeObjectURL(url);
            
            alert('Backup exportado com sucesso!');
        } else {
            alert('Erro ao exportar backup: ' + result.error);
        }
    } catch (error) {
        alert('Erro ao exportar backup. Verifique se o servidor está rodando.');
    }
}

// Visualiza dados em JSON
async function visualizarJSON() {
    try {
        const response = await fetch(`${API_URL}/backup/visualizar`);
        const result = await response.json();
        
        const jsonContent = document.getElementById('jsonContent');
        const jsonDisplay = document.getElementById('jsonDisplay');
        const relatorioContent = document.getElementById('relatorioContent');
        
        if (result.success) {
            jsonDisplay.textContent = JSON.stringify(result.data, null, 2);
            jsonContent.style.display = 'block';
            relatorioContent.style.display = 'none';
        } else {
            alert('Erro ao carregar dados: ' + result.error);
        }
    } catch (error) {
        alert('Erro ao visualizar JSON. Verifique se o servidor está rodando.');
    }
}

// Carrega atletas ao iniciar se estiver na aba de consulta
document.addEventListener('DOMContentLoaded', function() {
    carregarAtletasSelect();
    
    // Adiciona máscara de CPF ao campo
    const cpfInput = document.getElementById('cpf');
    if (cpfInput) {
        cpfInput.addEventListener('input', function() {
            aplicarMascaraCPF(this);
        });
        
        // Limita o tamanho máximo do campo
        cpfInput.setAttribute('maxlength', '14'); // 11 dígitos + 3 caracteres (pontos e hífen)
    }
});

